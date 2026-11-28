"""Replay both sides of one spatial cut at every charged time."""

import argparse
import json
from math import ceil, gcd, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, full, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "full", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]
geometric_power = TEMPORAL["geometric_power"]


def replay(n, multipliers, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, r = isqrt(scale), 4*scale-1
    length = r-a
    apply_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, maximum, _, _, _, growth, decline = select_outputs(
        n, multipliers, scale, a, r+1, apply_k, args,
    )
    high_credit = credit >= args.split_factor*scale**(1/12)*maximum
    probes = [growth*high_credit, decline*high_credit]
    projected = [(w-total(w)/n-apply_k(w))/2 for w in probes]
    subgroup_size = gcd(n, args.subgroup_size)
    cosets = n//subgroup_size
    index = np.arange(len(multipliers))
    residue = index % cosets
    class_ids = np.minimum(residue, (-residue) % cosets)
    rng = np.random.default_rng(args.seed)
    colors = rng.choice((-1, 1), size=cosets//2+1)[class_ids]
    cut = colors == 1
    full_cut = full(cut)
    assert np.array_equal(full_cut, np.roll(full_cut, cosets))
    assert np.array_equal(full_cut, full_cut[(-np.arange(n)) % n])
    class_size = int(np.bincount(full(class_ids)).max())

    width = max(2, min(ceil(2*sqrt(scale)), (2*length-1)//4))
    folded = geometric_power(2*length, width)[:length+1]**2
    folded[1:-1] *= 2
    h = min(ceil(args.distance_factor*sqrt(scale)), (length+1)//2)
    weights = np.zeros(length+1)
    weights[:h] = folded[:h]/folded[:h].sum()
    weights[h:2*h] -= 1/h
    time_weights = np.cumsum(weights)[:-1]
    time_weights[2*h-1:] = 0

    signal = np.zeros((2, length))
    cut_signal = np.zeros_like(signal)
    quadratic = np.zeros_like(signal)
    expectations = np.zeros_like(signal)
    source_energy = 0.0
    column = fft.irfft(multipliers, n=n)
    orbit_diagonals = column[0]+(index != (-index) % n)*column[2*index % n]
    for t, _, positive, _, _, _, _ in states(n, floor, apply_k, r):
        if t <= a:
            continue
        u = positive-(positive[0]/credit[0])*credit
        assert abs(u[0]) < 1e-10
        u[0] = 0
        u[1:] -= total(u)/(n-1)
        assert abs(total(u)) < 1e-8
        source_energy += dot(u, u)
        from_cut = apply_k(u*cut)
        from_outside = apply_k(u*~cut)
        colored = apply_k(colors*u)
        step = t-a-1
        for i, (w, projected_w) in enumerate(zip(probes, projected)):
            signal[i, step] = dot(projected_w, u)
            cut_signal[i, step] = 0.5*dot(w, u)-dot(w*cut, from_outside)-dot(w*~cut, from_cut)
            quadratic[i, step] = dot(colors*w, colored)
            if subgroup_size == 1:
                expectations[i, step] = dot(w, orbit_diagonals*u)

    residual = np.max(abs(cut_signal-signal-0.5*quadratic))
    assert residual < 1e-9
    reports = []
    for i, (polarity, weights) in enumerate(((1, time_weights[::-1]), (-1, time_weights))):
        difference = cut_signal[i]-signal[i]
        cumulative = np.r_[0, np.cumsum(difference)]
        window = min(2*h-1, length)
        largest_fixed_width_error = np.max(abs(cumulative[window:]-cumulative[:-window]))
        reports.append(dict(
            sign="growth" if polarity == 1 else "decline",
            sites=int(total((probes[i] > 0).astype(float))),
            occupied_side_sites=int(total((probes[i]*cut > 0).astype(float))),
            projected=polarity*np.dot(weights, signal[i]),
            both_cuts=polarity*np.dot(weights, cut_signal[i]),
            weighted_error=polarity*np.dot(weights, difference),
            largest_fixed_width_error=largest_fixed_width_error,
            quadratic_l2=np.linalg.norm(quadratic[i]-expectations[i]),
        ))
    return dict(
        T=scale, near_width=h, subgroup_size=subgroup_size, max_class_size=class_size,
        source_energy=source_energy, max_identity_residual=residual, signs=reports,
    )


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
    parser.add_argument("--subgroup-size", type=int, default=1)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.distance_factor, args.split_factor, args.subgroup_size) <= 0 or args.seed < 0:
        parser.error("use positive distance, credit and subgroup cutoffs and a nonnegative seed")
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
