"""Replay the velocity interpolation and the weighted Gram cutoff."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, full = (TEMPORAL[key] for key in ("ORBIT", "states", "full"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]


def take_reflections(half_indices, heights, half_budget, n):
    order = np.argsort(-heights[half_indices], kind="stable")
    picked = half_indices[order[:half_budget]]
    return np.unique(np.r_[picked, (-picked) % n])


def replay(n, multipliers, order, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    apply_half = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, maximum, receiver, _, _, growth, decline = select_outputs(
        n, multipliers, scale, a, b, apply_half, args,
    )
    floor[1:] = 0
    high_credit = credit >= args.split_factor*scale**(1/12)*maximum
    column = fft.irfft(multipliers, n=n)
    flatness = np.max(abs(column))
    budget = max(1, min(args.max_sites, int(0.45/(flatness+1/n))))
    receiver_half_sites = min(args.receiver_pairs, (budget-1)//4)
    receiver_sites = take_reflections(np.flatnonzero(receiver), receiver, receiver_half_sites, n)
    f = np.zeros(n)
    f[receiver_sites] = full(receiver)[receiver_sites]
    marked_and_receiver = np.unique(np.r_[0, receiver_sites])

    def apply_k(row):
        return fft.irfft(multipliers*fft.rfft(row), n=n)

    def minus(row):
        return (row-row.mean()-apply_k(row))/2

    reports = []
    for t, _, positive, negative, velocity, _, _ in states(n, floor, apply_half, b-1):
        if t not in (a+1, a+2, b-2, b-1):
            continue
        root = positive[0]
        nu = -minus(full(velocity))/root
        orbit_residual = np.linalg.norm(nu-minus(full(positive))/root)
        assert orbit_residual < 1e-9
        height = args.height_factor*((t+1)**(-0.25)/root)*n**(-0.25)
        high_half = np.flatnonzero(abs(nu[:len(positive)]) > height)
        high_half = high_half[~np.isin(high_half, marked_and_receiver)]
        extra = take_reflections(high_half, abs(nu), (budget-len(marked_and_receiver))//2, n)
        holes = np.unique(np.r_[marked_and_receiver, extra])
        keep = np.ones(n, dtype=bool)
        keep[holes] = False
        block = (np.eye(len(holes))+column[(holes[:, None]-holes) % n]-1/n)/2
        coeff = np.linalg.solve(block, nu[holes])
        lifted = np.zeros(n)
        lifted[holes] = coeff
        correction = (lifted-lifted.mean()+apply_k(lifted))/2
        source = nu-correction
        projection_error = np.linalg.norm(minus(source)-nu)
        assert max(np.max(abs(source[holes])), abs(source.mean()), projection_error) < 1e-9
        effective_height = max(height, np.max(abs(nu[keep])))
        tail_bound = 0.5*(flatness+1/n)*np.linalg.norm(coeff, ord=1)
        assert np.max(abs(source)) <= effective_height+tail_bound+1e-9

        base = decline if t <= a+2 else growth
        relative = np.divide(negative, maximum, out=np.zeros_like(maximum), where=maximum > 0)
        mask = full((base > 0)*high_credit*np.clip((relative-args.theta)/args.theta, 0, 1))
        density = np.count_nonzero(mask)/n
        cutoff = args.coefficient_factor*sqrt(density)*order**(-0.25)
        mean = mask.mean()
        first = np.dot(f, apply_k(mask*source))
        twice = np.dot(f, apply_k(mask*apply_k(source)))
        expected_score = 2*np.dot(f, apply_k(mask*nu))
        score_residual = abs(first-twice-expected_score)
        assert score_residual < 1e-9
        direct_gram = large = 0.0
        large_count = 0
        for x in receiver_sites:
            gram = apply_k(mask*np.roll(column, x))+mean/n
            gram[x] -= mean
            direct_gram += f[x]*np.dot(gram, source)
            exceptional = abs(gram) > cutoff
            exceptional[x] = False
            large_count += np.count_nonzero(exceptional)
            large += f[x]*np.dot(gram[exceptional], source[exceptional])
        gram_residual = abs(direct_gram-twice)
        assert gram_residual < 1e-9
        reports.append(dict(
            time=t, receiver_sites=len(receiver_sites), input_holes=len(holes),
            density=density, coefficient_cutoff=cutoff, large_pairs=int(large_count),
            large_term=large, full_signed=twice-first, retained_signed=twice-first-large,
            velocity_cutoff=effective_height, source_height=np.max(abs(source)),
            orbit_residual=orbit_residual, projection_residual=projection_error,
            gram_residual=gram_residual, score_residual=score_residual,
        ))
    return dict(T=scale, times=reports)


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
    parser.add_argument("--theta", type=float, default=0.15)
    parser.add_argument("--height-factor", type=float, default=0.05)
    parser.add_argument("--coefficient-factor", type=float, default=0.04)
    parser.add_argument("--max-sites", type=int, default=64)
    parser.add_argument("--receiver-pairs", type=int, default=6)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.theta, args.split_factor, args.height_factor, args.coefficient_factor,
           args.max_sites, args.receiver_pairs) <= 0:
        parser.error("use positive height, coefficient, and site cutoffs")
    for p in args.primes:
        n, multipliers = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, multipliers, p, args))), flush=True)
    for root in args.square_roots:
        multipliers = square_field_sign(root)
        n = len(multipliers)
        for orientation in (1, -1):
            result = replay(n, orientation*multipliers[:n//2+1], root**2, args)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
