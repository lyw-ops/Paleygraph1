"""Check the exterior negative-source identity on the actual paired probes."""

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
ORBIT, states, select_outputs = (NEARBY[name] for name in ("ORBIT", "states", "select_outputs"))


def cut_negative_rows(t, H, radius, threshold, a, r, positive, negative, prefix, floor, measure):
    centers = (t+H, t+H-1, t, t-1)
    keep = np.ones(len(floor), dtype=bool)
    keep[0] = False
    budget = 0.0
    for ref in centers:
        start, stop = max(a, ref-radius), min(r, ref+radius)
        mean = (prefix[stop+1]-prefix[start])/(stop-start+1)
        for values, times in ((positive[ref], (ref,)), (mean, range(start, stop+1))):
            bad = values > threshold
            bad[0] = False
            keep &= ~bad
            for source in centers:
                paired = 0.0
                for k in times:
                    q = 2*(positive[k]*negative[source]+positive[source]*negative[k]-2*floor)
                    paired += np.dot(measure[bad], q[bad]/2+2*floor[bad])
                budget += paired/len(times)
    discarded = ~keep
    discarded[0] = False
    removed = np.dot(measure[discarded], negative[list(centers)][:, discarded].sum(axis=0))
    assert threshold*removed <= budget+1e-11
    return keep, removed


def compare(u, H, direction, count, width, receiver, arrays, floor, sign, apply_k, T, a, r, args):
    positive, negative, velocity_plus = arrays
    n = 2*(len(receiver)-1)
    measure = np.full(len(receiver), 2.0)
    measure[[0, -1]] = 1
    column = fft.irfft(sign, n=n)
    f = np.where(negative[u+H] > negative[u], receiver, 0)
    f[0] = 0
    score = f*(negative[u+H]-negative[u])
    support = np.argsort(-score, kind="stable")[:max(1, int(0.08*sqrt(n)))]
    support = support[f[support] > 0]
    assert len(support) > 0
    f = f[support]
    if count < 2*width:
        raise ValueError("the finite start interval must fit a dyadic comparison")
    count = width << ((count//width).bit_length()-1)
    starts = u+direction*np.arange(count)
    steps = starts[:-1]+(1+direction)//2
    prefix = np.vstack((np.zeros(len(floor)), np.cumsum(positive, axis=0)))
    errors = []
    rows = np.zeros((len(steps), 3))
    threshold = args.height_factor/sqrt(T)
    removed_mass = 0.0
    active = 0
    for index, t in enumerate(steps):
        s = t+H
        lag = negative[s]-negative[t]
        probe = f*np.clip(abs(lag[support])/(args.theta*f)-1, 0, 1)
        E = support[probe > 0]
        if not len(E):
            continue
        active += 1
        probe = probe[probe > 0]
        K = column[(E[:, None]-E) % n]
        adjusted = np.linalg.solve(np.eye(len(E))+K, probe)
        assert np.linalg.norm(adjusted, ord=1) <= (4/3)*np.linalg.norm(probe, ord=1)+1e-11
        negative_difference = lag-(negative[s-1]-negative[t-1])
        positive_difference = positive[s]-positive[t]
        projected = (positive_difference-positive_difference @ measure/n-apply_k(positive_difference))/2
        plus = velocity_plus[s]-velocity_plus[s-1]-velocity_plus[t]+velocity_plus[t-1]
        constant = negative_difference @ measure/n
        exterior = apply_k(negative_difference)[E]-K @ negative_difference[E]
        exact = -adjusted @ exterior+adjusted @ (2*plus[E]+constant)-probe @ (plus[E]+constant)
        errors.append(abs(probe @ projected[E]-exact))
        keep, removed = cut_negative_rows(t, H, args.source_radius, threshold, a, r,
                                          positive, negative, prefix, floor, measure)
        keep[E] = True
        pruned = keep*negative_difference
        external_pruned = apply_k(pruned)[E]-K @ pruned[E]
        bulk_difference = exterior-external_pruned-column[E]*negative_difference[0]
        transport_bound = np.max(abs(column))*np.linalg.norm(adjusted, ord=1)*removed
        assert abs(adjusted @ bulk_difference) <= transport_bound+1e-11
        removed_mass += removed
        rows[index] = probe @ projected[E], adjusted @ exterior, adjusted @ external_pruned
    assert active
    max_error = max(errors)
    assert max_error < 1e-11

    totals = np.zeros(3)
    while 2*width <= count:
        idx = np.arange(2*width-1)
        weights = np.minimum(idx+1, 2*width-1-idx)/(2*width)
        totals += weights @ rows[:len(idx)]
        width *= 2
    return dict(pair=[u, u+H], active_steps=active, identity_error=max_error,
                removed_mass=removed_mass, projected=-direction*totals[0],
                exterior=direction*totals[1], pruned=direction*totals[2])


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r = isqrt(T), 4*T-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r+1, apply_k, args)
    actual = [(row[2], row[3], row[5]) for row in states(n, floor, apply_k, r)]
    arrays = tuple(np.stack(column) for column in zip(*actual))
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    width = max(1, int(0.4*sqrt(T)))
    reports = []
    for u, direction in ((a+1, 1), (r-H-1, -1)):
        room = (r-H-u+1) if direction == 1 else (u-a+1)
        reports.append(compare(u, H, direction, min(room, 4*H), width, receiver,
                               arrays, floor, sign, apply_k, T, a, r, args))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--source-radius", type=int, default=2)
    parser.add_argument("--theta", type=float, default=0.01)
    parser.add_argument("--height-factor", type=float, default=0.04)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.source_radius, args.theta, args.height_factor) <= 0:
        parser.error("use positive radius and cutoffs")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
