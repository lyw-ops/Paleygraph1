"""Replay the shifted loss, joint mask, and persistent receiver recurrence."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


NEARBY = runpy.run_path(str(Path(__file__).with_name(
    "paley-delayed-passage-receiver-nearby-time-modes-check.py"
)))
ORBIT, states, select_outputs, full = (NEARBY[name] for name in ("ORBIT", "states", "select_outputs", "full"))


def check_sources(times, H, P, a, r, threshold, floor, state, positive, negative, multiplicity):
    def norm_squared(row):
        return np.dot(multiplicity, row**2)

    low, high = times[0], times[-1]+1
    base = norm_squared(state[low+H]-state[low])-norm_squared(state[high+H]-state[high])
    prefix = np.vstack((np.zeros(negative.shape[1]), np.cumsum(negative, axis=0)))
    mask = np.ones((len(times), negative.shape[1]), dtype=bool)
    mask[:, 0] = False
    max_excess = max_lag_excess = 0.0
    removal = 0.0
    for source_shift in (0, H):
        for reference_shift in (0, H):
            source, reference = times+source_shift, times+reference_shift
            left = np.maximum(reference-P, a+1)
            right = np.minimum(reference+P, r)
            counts = right-left+1
            mean = (prefix[right+1]-prefix[left])/counts[:, None]
            bad = mean > threshold
            bad[:, 0] = False
            mask &= ~bad & (negative[reference] <= threshold)
            spent = threshold*np.sum((positive[source]*bad) @ multiplicity)
            floor_charge = 2*np.sum(bad @ (floor*multiplicity))
            linear_budget = floor_charge
            for offset in range(-P, P+1):
                valid = (reference+offset >= a+1) & (reference+offset <= r)
                target = reference[valid]+offset
                if not len(target):
                    continue
                origin = source[valid]
                t0, t1 = times[valid][[0, -1]]
                before = norm_squared(state[origin[0]]-state[target[0]])
                after = norm_squared(state[origin[-1]+1]-state[target[-1]+1])
                drop = before-after
                if source_shift != reference_shift:
                    correction = abs(before-norm_squared(state[t0+H]-state[t0]))
                    correction += abs(after-norm_squared(state[t1+H+1]-state[t1+1]))
                    max_lag_excess = max(max_lag_excess, drop-base-correction)
                q = 2*(positive[origin]*negative[target]+positive[target]*negative[origin]-2*floor)
                assert np.min(q) >= -1e-11
                max_lag_excess = max(max_lag_excess, np.sum(q @ multiplicity)-drop)
                linear_budget += drop/(2*(P+1))
            max_excess = max(max_excess, spent-linear_budget)
            removal += spent/threshold
    first, last = mask*positive[times], mask*positive[times+H]
    shared = np.minimum(first, last)
    signed = np.where(mask, positive[times+H]-positive[times], 0)
    split_error = np.max(abs(signed-((last-shared)-(first-shared))))
    assert max(max_excess, max_lag_excess, split_error) < 1e-10
    return dict(removed_mean_mass=removal, retained_entries=int(np.count_nonzero(signed)), lag_excess=max_lag_excess,
                mean_budget_excess=max_excess, source_split_error=split_error)


def check_receiver(times, H, M, theta, f, state, positive, negative, velocity, sign, apply_k):
    n = 2*(len(f)-1)
    support = np.flatnonzero(f)
    heights = f[support]
    bulk = negative[:, support]
    offsets = np.arange(-M, M+1)
    early = bulk[times[:, None]+offsets]
    late = bulk[times[:, None]+H+offsets]
    changes = np.max(abs(early-early[:, M, None, :]), axis=1)
    changes += np.max(abs(late-late[:, M, None, :]), axis=1)
    keep = changes <= theta*heights/2
    past, future = early[:, M, :], late[:, M, :]
    common = keep & (np.minimum(past, future) > theta*heights)
    high = np.maximum(past, future)
    low = np.minimum(past, future)
    turnover = keep & (high > theta*heights) & (low < 2*theta*heights) & (high > low)
    assert np.all(np.minimum(early.min(axis=1), late.min(axis=1))[common]
                  >= np.broadcast_to(theta*heights/2, common.shape)[common])
    low_windows = np.where(past[:, None] <= future[:, None], early, late)
    assert np.all(low_windows.max(axis=1)[turnover] <= np.broadcast_to(3*theta*heights, turnover.shape)[turnover])
    multiplicity = np.where(support == n//2, 1.0, 2.0)
    speed = velocity[times[0]-M:times[-1]+H+M]
    energy = 2*np.sum(speed**2)
    assert np.sum(changes**2 @ multiplicity) <= 32*M**2*energy+1e-11

    i = int(np.argmax(common.sum(axis=1)))
    chosen = support[common[i]][:max(1, int(0.08*sqrt(n)))]
    t = times[i]
    column = fft.irfft(sign, n=n)
    K = column[(chosen[:, None]-chosen) % n]
    A = (np.eye(len(chosen))-K)/2
    contraction = np.linalg.norm(A, ord=2) if len(chosen) else 0.0
    assert contraction < 0.8
    true_old = full(state[t-M+H]-state[t-M])[chosen]
    exact, filtered = true_old.copy(), np.zeros_like(true_old)
    correction = 0.0
    forces, local = [], []
    for s in range(t-M, t):
        d_u = positive[s+H]-positive[s]
        d_phi = d_u+negative[s+H]-negative[s]
        exterior = full(apply_k(d_phi))[chosen]-K @ full(d_phi)[chosen]
        source = K @ full(d_u)[chosen]
        forces.append(exterior/2)
        local.append(source)
        correction = max(correction, np.linalg.norm(source))
        exact = A @ exact+exterior/2+source
        filtered = A @ filtered+exterior/2
    actual = full(state[t+H]-state[t])[chosen]
    exact_error = np.linalg.norm(actual-exact)
    memory_error = np.linalg.norm(actual-filtered)
    bound = contraction**M*np.linalg.norm(true_old)+correction/(1-contraction)
    assert exact_error < 1e-11 and memory_error <= bound+1e-11

    old_difference = full(state[t-M+1+H]-state[t-M+1])[chosen]-true_old
    derivative = np.zeros_like(old_difference)
    derivative_correction = 0.0
    for j in range(1, M):
        derivative = A @ derivative+forces[j]-forces[j-1]
        derivative_correction = max(derivative_correction, np.linalg.norm(local[j]-local[j-1]))
    previous = full(state[t-1+H]-state[t-1])[chosen]
    derivative_error = np.linalg.norm(actual-previous-derivative)
    derivative_bound = contraction**(M-1)*np.linalg.norm(old_difference)
    derivative_bound += derivative_correction/(1-contraction)
    assert derivative_error <= derivative_bound+1e-11
    return dict(persistent_sites=len(chosen), turnover_pairs=int(turnover.sum()),
                recurrence_error=exact_error, memory_error=memory_error, memory_bound=bound,
                derivative_error=derivative_error, derivative_bound=derivative_bound)


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    r = b-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, b, apply_k, args)
    actual = [row[1:5] for row in states(n, floor, apply_k, b)]
    state, positive, negative, velocity = (np.stack(column) for column in zip(*actual))
    multiplicity = np.full(len(receiver), 2.0)
    multiplicity[[0, -1]] = 1
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    reports = []
    for u, direction in ((a+1, 1), (r-H-1, -1)):
        f = np.where(negative[u+H] > negative[u], receiver, 0)
        f[0] = 0
        assert np.count_nonzero(f)
        raw = u+direction*np.arange(2*H)
        times = np.sort(raw[(raw >= max(a+1, args.receiver_radius))
                            & (raw+H <= min(r, b-args.receiver_radius))])
        assert len(times)
        sources = check_sources(times, H, args.source_radius, a, r, args.height_factor/sqrt(T),
                                floor, state, positive, negative, multiplicity)
        receiver_data = check_receiver(times, H, args.receiver_radius, args.theta, f,
                                       state, positive, negative, velocity, sign, apply_k)
        reports.append(dict(pair=[u, u+H], **sources, **receiver_data))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--source-radius", type=int, default=2)
    parser.add_argument("--receiver-radius", type=int, default=1)
    parser.add_argument("--theta", type=float, default=0.25)
    parser.add_argument("--height-factor", type=float, default=0.005)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.source_radius, args.receiver_radius, args.theta, args.height_factor) <= 0:
        parser.error("use positive radii and cutoffs")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
