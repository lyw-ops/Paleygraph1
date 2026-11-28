"""Replay the two-row selection with the nearby-negative transport penalty."""

import argparse
from collections import deque
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]
geometric_power = TEMPORAL["geometric_power"]


def replay(n, multipliers, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    length = r-a
    apply_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, maximum, _, _, _, growth, decline = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    high = credit >= args.split_factor*scale**(1/12)*maximum
    probes = [base*high for base in (growth, decline)]
    probe_minus = [(probe-total(probe)/n-apply_k(probe))/2 for probe in probes]
    entry_bound = np.max(abs(fft.irfft(multipliers, n=n)))
    transport_penalties = [entry_bound*total(probe) for probe in probes]
    zero_floor = np.zeros_like(floor)
    zero_floor[0] = floor[0]

    width = max(2, min(ceil(2*sqrt(scale)), (2*length-1)//4))
    folded = geometric_power(2*length, width)[:length+1]**2
    folded[1:-1] *= 2
    h = min(ceil(args.distance_factor*sqrt(scale)), (length+1)//2)
    profile = np.zeros(length+1)
    profile[:h] = folded[:h]/folded[:h].sum()
    profile[h:2*h] -= 1/h
    cumulative = np.clip(np.cumsum(profile)[:-1], 0, 1)
    cumulative[2*h-1:] = 0
    weights = np.stack([cumulative[::-1], cumulative])
    cut = np.random.default_rng(0).integers(0, 2, size=len(floor)).astype(bool)
    reference_start = (5*scale+1)//2
    reference_end = min(7*scale//2, r)
    threshold = args.height_factor*(b-a)/sqrt(n)
    lag = min(args.lag, length//2)
    frames = deque(maxlen=2*lag+1)
    local_root = np.zeros(2)
    local_net = np.zeros(2)
    reference_net = np.zeros(2)
    reference_root = 0.0
    local_best = np.full(2, -np.inf)
    reference_best = np.full(2, np.inf)
    local_rows = [None, None]
    reference_rows = [None, None]

    def source_at(t):
        nonlocal reference_root
        _, positive, _ = next(frame for frame in frames if frame[0] == t)
        high_negative = np.maximum.reduce([frame[2] for frame in frames]) > threshold
        high_negative[0] = False
        removed = positive*high_negative
        removed_mass = total(removed)
        root = positive[0]
        in_reference = reference_start <= t <= reference_end
        if in_reference:
            reference_root += root
        for i, polarity in enumerate((1, -1)):
            now = polarity*dot(probe_minus[i], positive)
            penalty = transport_penalties[i]*removed_mass
            weight = weights[i, t-a-1]
            if weight > 0:
                local_root[i] += weight*root
                local_net[i] += weight*(now-penalty)
                candidate = (now-penalty)/root
                if candidate > local_best[i]:
                    local_best[i] = candidate
                    local_rows[i] = t, positive, removed
            if in_reference:
                reference_net[i] += now+penalty
                candidate = (now+penalty)/root
                if candidate < reference_best[i]:
                    reference_best[i] = candidate
                    reference_rows[i] = t, positive, removed

    for t, _, positive, negative, _, _, _ in states(n, zero_floor, apply_k, r):
        if t <= a:
            continue
        frames.append((t, positive, negative))
        if t-lag > a:
            source_at(t-lag)
    for t in range(max(a+1, r-lag+1), r+1):
        source_at(t)
    assert reference_root > 0

    def exterior(probe, row):
        return dot(probe*cut, apply_k(row*~cut))+dot(probe*~cut, apply_k(row*cut))

    reports = []
    for i, polarity in enumerate((1, -1)):
        time_local, local, removed_local = local_rows[i]
        time_reference, reference, removed_reference = reference_rows[i]
        lhs = local_root[i]*(local_best[i]-reference_best[i])
        weighted_lower = local_net[i]-(local_root[i]/reference_root)*reference_net[i]
        assert lhs >= weighted_lower-1e-9
        alpha = local_root[i]/local[0]
        beta = local_root[i]/reference[0]
        raw = alpha*local-beta*reference
        assert abs(raw[0]) < 1e-10
        mean = (total(raw)-raw[0])/(n-1)
        centered = raw.copy()
        centered[0] = 0
        centered[1:] -= mean
        assert abs(total(centered)) < 1e-9
        probe = probes[i]
        score = polarity*(0.5*dot(probe, centered)-exterior(probe, centered))
        correction = polarity*dot(probe_minus[i], centered-raw)
        cut_error = score-polarity*dot(probe_minus[i], centered)
        pruned = centered-(alpha*removed_local-beta*removed_reference)
        pruned_score = polarity*(0.5*dot(probe, centered)-exterior(probe, pruned))
        assert pruned_score >= lhs+correction+cut_error-1e-9
        reports.append(dict(
            sign="growth" if polarity == 1 else "decline",
            localized_time=time_local, reference_time=time_reference, marked_mass=local_root[i],
            normalized_gap=local_best[i]-reference_best[i], weighted_lower=weighted_lower,
            penalized_pair=lhs, local_removed_mass=total(removed_local),
            reference_removed_mass=total(removed_reference), full_score=score,
            pruned_score=pruned_score, centering_correction=correction, cut_error=cut_error,
        ))
    return dict(T=scale, near_width=h, threshold=threshold, lag=lag, signs=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--split-factor", type=float, default=0.15)
    parser.add_argument("--distance-factor", type=float, default=2.0)
    parser.add_argument("--height-factor", type=float, default=0.15)
    parser.add_argument("--lag", type=int, default=3)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.distance_factor, args.split_factor, args.height_factor) <= 0 or args.lag < 0:
        parser.error("use positive cutoffs and a nonnegative lag")
    for p in args.primes:
        n, multipliers = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, multipliers, args))), flush=True)
    for root in args.square_roots:
        multipliers = square_field_sign(root)
        n = len(multipliers)
        for orientation in (1, -1):
            result = replay(n, orientation*multipliers[:n//2+1], args)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
