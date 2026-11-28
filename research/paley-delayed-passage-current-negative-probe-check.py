"""Replay the current negative probe and its exact exterior flux."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]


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
    zero_floor = np.zeros_like(floor)
    zero_floor[0] = floor[0]
    high_credit = credit >= args.split_factor*scale**(1/12)*maximum
    probes = [base*high_credit for base in (growth, decline)]
    positive_contact = np.zeros((2, length+1))
    for t, _, _, negative, _, _, _ in states(n, floor, apply_k, r):
        if t >= a:
            positive_contact[:, t-a] = [dot(w, negative) for w in probes]
    width = min(ceil(args.distance_factor*sqrt(scale)), length)
    late_min = length-width+int(np.argmin(positive_contact[0, length-width:length]))
    early_min = 1+int(np.argmin(positive_contact[1, 1:width+1]))
    intervals = ((late_min, length), (0, early_min))
    theta = args.theta
    taylor_weights = [
        np.divide(probe, maximum, out=np.zeros_like(probe), where=maximum > 0)
        for probe in probes
    ]
    soft_contact = np.zeros((2, length+1))
    motion = np.zeros((2, length))
    projected_flux = np.zeros_like(motion)
    sector_error = np.zeros_like(motion)
    root = np.zeros(length)
    best_ratio = np.full(2, -np.inf)
    best_probes = [None, None]
    best_times = [None, None]
    max_identity_error = max_taylor_excess = 0.0

    for t, _, positive, negative, _, velocity_plus, _ in states(n, zero_floor, apply_k, r):
        if t < a:
            continue
        ratio = np.divide(negative, maximum, out=np.zeros_like(maximum), where=maximum > 0)
        ramp = np.clip(ratio-theta, 0, theta)
        soft = maximum*(ramp**2/(2*theta)+np.maximum(ratio-2*theta, 0))
        j = t-a
        if t > a:
            root[j-1] = positive[0]
            step = negative-previous_negative
            transported = apply_k(positive)+total(positive)/n
            projection_remainder = velocity_plus-previous_plus+total(step)/n
        for i, (polarity, probe) in enumerate(zip((1, -1), probes)):
            soft_contact[i, j] = dot(probe, soft)
            if t == a:
                continue
            current = probe*(ramp/theta)
            assert np.all(current*positive == 0)
            motion[i, j-1] = dot(current, step)
            projected_flux[i, j-1] = -0.5*dot(current, transported)
            sector_error[i, j-1] = dot(current, projection_remainder)
            taylor_error = abs(soft_contact[i, j]-soft_contact[i, j-1]-motion[i, j-1])
            taylor_bound = dot(taylor_weights[i], step**2)/(2*theta)
            max_taylor_excess = max(max_taylor_excess, taylor_error-taylor_bound)
            residual = abs(motion[i, j-1]-projected_flux[i, j-1]-sector_error[i, j-1])
            max_identity_error = max(max_identity_error, residual)
            start, stop = intervals[i]
            if start < j <= stop and polarity*projected_flux[i, j-1]/positive[0] > best_ratio[i]:
                best_ratio[i] = polarity*projected_flux[i, j-1]/positive[0]
                best_probes[i] = current
                best_times[i] = t
        previous_negative = negative
        previous_plus = velocity_plus
    assert max(max_identity_error, max_taylor_excess) < 1e-9

    reference_start = (5*scale+1)//2
    reference_end = min(7*scale//2, r)
    projected_probes = [(w-total(w)/n-apply_k(w))/2 for w in best_probes]
    reference = []
    for t, _, positive, _, _, _, _ in states(n, zero_floor, apply_k, reference_end):
        if t >= reference_start:
            reference.append([dot(w, positive)/positive[0] for w in projected_probes])
    reference = np.array(reference)
    reports = []
    for i, polarity in enumerate((1, -1)):
        start, stop = intervals[i]
        signed_flux = polarity*projected_flux[i, start:stop]
        normalized = signed_flux/root[start:stop]
        finite_threshold = max(signed_flux.sum()/(4*root[start:stop].sum()), 0.0)
        reports.append(dict(
            sign="growth" if polarity == 1 else "decline",
            interval=[a+start, a+stop], sites=int(total((probes[i] > 0).astype(float))),
            soft_change=polarity*(soft_contact[i, stop]-soft_contact[i, start]),
            exterior_flux=signed_flux.sum(),
            signed_sector_remainder=polarity*sector_error[i, start:stop].sum(),
            best_time=best_times[i], best_ratio=best_ratio[i],
            candidate_times=int(np.count_nonzero(normalized > finite_threshold)),
            reference_min=float(np.min(polarity*reference[:, i])),
            reference_times=int(np.count_nonzero(polarity*reference[:, i] <= finite_threshold/2)),
        ))
    return dict(T=scale, identity_residual=max_identity_error, taylor_bound_excess=max_taylor_excess, signs=reports)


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
    parser.add_argument("--theta", type=float, default=0.15)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.distance_factor, args.split_factor, args.theta) <= 0:
        parser.error("use positive time and height cutoffs")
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
