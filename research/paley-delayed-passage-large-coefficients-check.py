"""Replay the joint witness sum for large entries of nested Jacobi Gram matrices."""

import argparse
import json
from math import isqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
GRAM = runpy.run_path(str(HERE / "paley-delayed-passage-gram-check.py"))
ORBIT, full = GRAM["ORBIT"], GRAM["full"]
select_outputs, find_visits = GRAM["select_outputs"], GRAM["find_visits"]
square_field_sign = GRAM["square_field_sign"]


def check_witness_sum(n, k, entry, cumulative_size, positions, maxima, witness, signs, threshold, limit):
    x, y = np.nonzero(maxima > threshold)
    count = len(x)
    if not count:
        return dict(witnesses=0, witness_residual=0.0, degree_residual=0.0, max_fourth_norm=0.0)
    limit = min(limit, count, max(1, 1_200_000//n))
    chosen = np.argpartition(maxima[x, y], count-limit)[-limit:]
    x, y = x[chosen], y[chosen]
    ordered = np.argsort(-witness[x, y], kind="stable")
    x, y = x[ordered], y[ordered]
    clocks, epsilon = witness[x, y], signs[x, y]
    actual_output = np.flatnonzero(entry < len(cumulative_size))
    rows = np.arange(n)
    atoms = (n*epsilon[:, None] * k[(rows-positions[x, None]) % n]
             * k[(rows-positions[y, None]) % n])
    prefixes = np.concatenate([np.zeros((1, n)), np.cumsum(atoms, axis=0)])
    active_count = np.searchsorted(-clocks, -entry[actual_output], side="right")
    observed = prefixes[active_count, actual_output].sum()/n
    from_entries = maxima[x, y].sum()-np.dot(epsilon, cumulative_size[clocks])/n**2
    residual = abs(observed-from_entries)
    assert residual < 1e-8
    assert from_entries >= limit*threshold-limit*cumulative_size[-1]/n**2-1e-9

    envelope = np.max(abs(prefixes), axis=0)
    l4 = np.mean(envelope**4)**0.25
    fraction = len(actual_output)/n
    holder = fraction**0.75*l4
    degree_residual = max(0, observed-holder)
    assert degree_residual < 1e-9
    dyadic = 0.0
    padded = 1 << (limit-1).bit_length()
    for width in (1 << j for j in range(padded.bit_length())):
        starts = np.arange(0, padded, width)
        starts = starts[starts < limit]
        ends = np.minimum(starts+width, limit)
        blocks = prefixes[ends]-prefixes[starts]
        dyadic += np.sum(np.mean(blocks**4, axis=1))**0.25
    assert l4 <= dyadic+1e-9
    return dict(
        witnesses=limit, witness_residual=residual, degree_residual=degree_residual,
        max_fourth_norm=l4, dyadic_bound=dyadic, holder_bound=holder,
    )


def replay(n, sign, order, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, maximum, receiver, _, _, gain, decline = select_outputs(
        n, sign, scale, a, b, apply_half, args,
    )
    level = args.contact_fraction*maximum
    initial, final, last, first, _, _ = find_visits(n, floor, apply_half, a, r, level)
    grid = np.array([*range(a, r, args.grid_stride), r])
    length = len(grid)-1
    last = np.where(last >= a, last, a)
    first = np.where(first <= r, first-1, r)
    growth = (gain > 0) & (final-initial > level)
    falling = (decline > 0) & (initial-final > level)
    entry_steps = [
        full(np.where(growth, np.searchsorted(grid, last, side="left"), length)),
        full(np.where(falling, length+1-np.searchsorted(grid, first, side="right"), length)),
    ]
    probe = full(receiver)
    if n <= args.panel:
        positions = np.arange(n)
    else:
        background = np.arange(args.panel)*n//args.panel
        support = np.flatnonzero(probe)
        if len(support):
            ranked = support[np.argsort(-probe[support], kind="stable")]
            favored = ranked[:args.panel//4]
            rest = background[~np.isin(background, favored)]
            positions = np.sort(np.r_[favored, rest[:args.panel-len(favored)]])
        else:
            positions = background
    k = fft.irfft(sign, n=n)
    d = len(positions)
    average_model = np.eye(d)-1/n
    block_reports = []
    for label, entry in zip(("growth", "decline"), entry_steps):
        union = np.flatnonzero(entry < length)
        size = len(union)
        rho = size/n
        threshold = args.coefficient_factor*rho
        matrix = np.zeros((d, d))
        maxima = np.zeros_like(matrix)
        witnesses = np.zeros((d, d), dtype=int)
        signs = np.ones_like(matrix)
        count = 0
        cumulative_size = []
        for clock in range(length):
            added = union[entry[union] == clock]
            if len(added):
                cohort = k[(added[:, None]-positions) % n]
                matrix += cohort.T @ cohort-(len(added)/n)*average_model
                count += len(added)
            magnitude = abs(matrix)
            np.fill_diagonal(magnitude, 0)
            better = magnitude > maxima
            maxima = np.maximum(maxima, magnitude)
            witnesses[better] = clock
            signs[better] = np.sign(matrix[better])
            cumulative_size.append(count)
        assert count == size
        assert np.max(abs(matrix-matrix.T)) < 1e-12
        high = maxima > threshold
        number = int(np.count_nonzero(high))
        degrees = np.count_nonzero(high, axis=1)
        replay_stats = check_witness_sum(
            n, k, entry, np.array(cumulative_size), positions, maxima, witnesses, signs,
            threshold, args.witness_pairs,
        )
        block_reports.append(dict(
            sign=label, union_size=size, panel_size=d, full_count=d == n,
            threshold=threshold, off_diagonal_pairs=number,
            max_row_degree=int(np.max(degrees)), peak_entry=float(np.max(maxima)),
            arithmetic_floor=rho**0.75*order**(-1/8), **replay_stats,
        ))
    return dict(T=scale, grid_blocks=length, signs=block_reports)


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
    parser.add_argument("--contact-fraction", type=float, default=0.2)
    parser.add_argument("--grid-stride", type=int, default=7)
    parser.add_argument("--coefficient-factor", type=float, default=0.04)
    parser.add_argument("--panel", type=int, default=512)
    parser.add_argument("--witness-pairs", type=int, default=256)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.comparability <= 1 or not 0 < args.contact_fraction < 1 or args.level < 0:
        parser.error("use fractions for comparability and contact and a nonnegative receiver level")
    if min(args.eta, args.credit_cap, args.relative_credit, args.band_factor, args.block,
           args.grid_stride, args.coefficient_factor, args.panel, args.witness_pairs) <= 0:
        parser.error("use positive grid and cutoff parameters")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, p, args))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            order = root**2
            result = replay(n, orientation*sign[:n//2+1], order, args)
            print(json.dumps(dict(order=order, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
