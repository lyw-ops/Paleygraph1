"""Replay the short-block overlap, joint height cuts, and fixed receiver inverse."""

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


def block_loss(starts, ends, state, measure):
    length = len(starts)
    total = 0.0
    for offset in range(1-length, length):
        first, last = max(0, -offset), min(length-1, length-1-offset)
        low = state[starts[first]]-state[ends[first+offset]]
        high = state[starts[last]+1]-state[ends[last+offset]+1]
        total += np.dot(measure, low**2-high**2)
    return total


def compare(u, H, direction, length, receiver, data, floor, sign, apply_k, threshold):
    state, positive, negative, velocity_plus = data
    n = 2*(len(floor)-1)
    measure = np.full(len(floor), 2.0)
    measure[[0, -1]] = 1
    t = np.sort(u+direction*np.arange(length))
    blocks = (t, t+H)
    column = fft.irfft(sign, n=n)
    f = np.where(negative[u+H] > negative[u], receiver, 0)
    f[0] = 0
    score = f*(negative[u+H]-negative[u])
    G = np.argsort(-score, kind="stable")[:max(1, int(0.08*sqrt(n)))]
    G = G[f[G] > 0]
    assert len(G) > 0
    K = column[(G[:, None]-G) % n]
    adjusted = np.linalg.solve(np.eye(len(G))+K, f[G])
    assert np.linalg.norm(adjusted, ord=1) <= (4/3)*f[G].sum()+1e-11

    u_means = np.stack([positive[block].mean(axis=0) for block in blocks])
    v_means = np.stack([negative[block].mean(axis=0) for block in blocks])
    bad_mean = u_means > threshold
    bad_mean[:, 0] = False
    mean_budget = mean_excess = 0.0
    for i in range(2):
        bad = bad_mean[i]
        for j in range(2):
            product = np.dot(measure[bad]*u_means[i, bad], v_means[j, bad])
            bound = block_loss(blocks[i], blocks[j], state, measure)/(2*length**2)
            bound += 2*np.dot(measure[bad], floor[bad])
            mean_excess = max(mean_excess, product-bound)
            mean_budget += bound

    vmax = np.maximum(negative[t], negative[t+H])
    bad_instant = np.stack((positive[t] > threshold, positive[t+H] > threshold))
    bad_instant[:, :, 0] = False
    q = 2*(positive[t]*negative[t+H]+positive[t+H]*negative[t]-2*floor)
    instant_budget = 0.0
    for bad in bad_instant:
        instant_budget += np.sum((q*bad) @ measure)/(2*length)
        instant_budget += 3*np.sum(bad @ (floor*measure))/length

    dropped = bad_mean.any(axis=0)|bad_instant.any(axis=0)
    removed = ((negative[t]+negative[t+H])*dropped) @ measure
    assert max(mean_excess, threshold*removed.mean()-mean_budget-instant_budget) < 1e-10
    keep = ~dropped
    keep[:, 0] = False
    keep[:, G] = True
    difference = negative[t+H]-negative[t]
    assert np.all(abs(difference) <= vmax+1e-12)
    raw_scores, pruned_scores = [], []
    identity_error = 0.0
    for i, s in enumerate(t):
        row = difference[i]
        exterior = apply_k(row)[G]-K @ row[G]
        direct = f[G] @ row[G]
        residue = 2*(velocity_plus[s+H]-velocity_plus[s])[G]+row @ measure/n
        identity_error = max(identity_error, abs(direct+adjusted @ exterior-adjusted @ residue))
        kept = keep[i]*row
        pruned = apply_k(kept)[G]-K @ kept[G]
        deleted = exterior-pruned-column[G]*row[0]
        assert abs(adjusted @ deleted) <= np.max(abs(column))*np.linalg.norm(adjusted, ord=1)*removed[i]+1e-11
        raw_scores.append(float(-adjusted @ exterior))
        pruned_scores.append(float(-adjusted @ pruned))
    assert identity_error < 1e-11
    return dict(pair=[u, u+H], block_length=length, identity_error=identity_error,
                mean_budget_excess=mean_excess, removed_mass=float(removed.mean()),
                raw_average=float(np.mean(raw_scores)), pruned_average=float(np.mean(pruned_scores)),
                min_pruned=min(pruned_scores))


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r = isqrt(T), 4*T-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r+1, apply_k, args)
    actual = [(row[1], row[2], row[3], row[5]) for row in states(n, floor, apply_k, r+1)]
    data = tuple(np.stack(column) for column in zip(*actual))
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    length = max(2, int(args.width_factor*sqrt(T)))
    reports = []
    for u, direction in ((a+1, 1), (r-H-1, -1)):
        room = (r-H-u+1) if direction == 1 else (u-a+1)
        reports.append(compare(u, H, direction, min(room, length), receiver, data,
                               floor, sign, apply_k, args.height_factor/T))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--width-factor", type=float, default=0.8)
    parser.add_argument("--height-factor", type=float, default=0.08)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.width_factor, args.height_factor) <= 0:
        parser.error("use positive width and height factors")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
