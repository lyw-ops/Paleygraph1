"""Enclose overlapping-window masks, pooled gaps, and excess on added sites."""

import argparse
import json
from math import isqrt
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np


HEIGHT = runpy.run_path(str(Path(__file__).with_name("paley-delayed-absolute-height-observation-check.py")))
CERT, ORBIT, INSTANT = HEIGHT["CERT"], HEIGHT["ORBIT"], HEIGHT["INSTANT"]


def window_rows(n, sign, T, lag):
    a, b = isqrt(T), 4 * T
    windows = [(a, b), (a, b - lag), (a + lag, b)]
    offsets = [arb(4)] + [arb(4) / (T * n)] * (n // 2)
    z = [arb(0)] * len(offsets)
    sums = [[[arb(0)] * len(z) for _ in range(2)] for _ in windows]
    for t in range(b):
        if t >= a:
            phi = [(value * value + offset).sqrt() for value, offset in zip(z, offsets)]
            for (start, end), totals in zip(windows, sums):
                if start <= t < end:
                    for j, sigma in enumerate((1, -1)):
                        totals[j] = [old + (amplitude + sigma * value) / 2
                                     for old, amplitude, value in zip(totals[j], phi, z)]
        if t + 1 < b:
            z = INSTANT["advance"](z, offsets, sign)
    return [[[value / (end - start) for value in row] for row in totals]
            for (start, end), totals in zip(windows, sums)]


def upper_rational(value, scale=10**9):
    return int((scale * value).upper().ceil().unique_fmpz())


def variance(row, sites, counts):
    total = sum(counts[i] for i in sites)
    if not total:
        return arb(0)
    mean = sum(counts[i] * row[i] for i in sites) / total
    return sum(counts[i] * (row[i] - mean)**2 for i in sites)


def check_new_observation(row, original, added, pooled, counts):
    if not original:
        return
    count0 = sum(counts[i] for i in original)
    mean0 = sum(counts[i] * row[i] for i in original) / count0
    err = variance(row, pooled, counts) - variance(row, original, counts)
    deltas = [(counts[i], row[i] - mean0) for i in added]
    debit = sum((count * value for count, value in deltas), arb(0))**2 / sum(counts[i] for i in pooled)
    assert err.overlaps(sum(count * value**2 for count, value in deltas) - debit)


def replay(label, n, sign, kappa, lag_mode, denominator):
    T = round(n ** (1 / 3))
    T += T**3 < n
    lag = T if lag_mode == "T" else isqrt(T)
    full_sign = CERT["expand"](list(map(int, sign)))
    rows = window_rows(n, full_sign, T, lag)
    column = [value.real for value in acb.dft(full_sign, inverse=True)]
    height = (arb(kappa) / (T * n)).sqrt()
    gap = arb(1) / (denominator * T)
    sites = set(range(len(sign)))
    counts = [1 if i in (0, n // 2) else 2 for i in range(len(sign))]
    for j, sigma in enumerate((1, -1)):
        complements = []
        for window in rows:
            inner, outer = HEIGHT["masks"](window[j], height)
            assert inner == outer, "support membership unresolved at the selected precision"
            complements.append(sites - set(outer))
        original, front, back = complements
        pooled = original | front | back
        added = pooled - original
        support = sorted(sites - pooled)
        row = rows[0][j]
        check_new_observation(row, original, added, pooled, counts)
        overshoot = sum((counts[i] * (row[i] - height)**2 for i in added), arb(0))
        signed_dimension = int(np.count_nonzero(sign == sigma))
        rank_bounds = [max(0, signed_dimension - max(0, len(c) - 1)) for c in complements]
        witness = CERT["subgroup_witness"](n, sign, support, sigma)
        certified = not witness and HEIGHT["certifies_gap"](n, column, support, sigma, gap)
        print(json.dumps(dict(field=label, T=T, lag=lag, kappa=kappa, sign=sigma,
                              individual_nullity_lower=rank_bounds, new_even_sites=len(added),
                              pooled_certified_lower=f"1/{denominator * T}" if certified else None,
                              pooled_subgroup_witness_order=witness,
                              T_overshoot_upper_numerator=upper_rational(T * overshoot),
                              overshoot_scale=10**9)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[1597, 8209])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[19, 31])
    parser.add_argument("--kappa", type=int, default=1)
    parser.add_argument("--lag", choices=["T", "sqrt"], default="T")
    parser.add_argument("--denominator", type=int, default=100000)
    parser.add_argument("--precision", type=int, default=1536)
    args = parser.parse_args()
    if args.kappa <= 0 or args.denominator <= 0 or args.precision < 64:
        parser.error("expected positive height and gap denominator and at least 64 bits")
    ctx.prec = args.precision
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.kappa, args.lag, args.denominator)
    for root in args.square_roots:
        sign = CERT["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[: n // 2 + 1], args.kappa, args.lag, args.denominator)


if __name__ == "__main__":
    main()
