"""Certify a gap threshold on instantaneous supports at the two horizons."""

import argparse
import json
from math import isqrt
from pathlib import Path
import runpy

from flint import acb, arb, ctx
from scipy.linalg import LinAlgError


CERT = runpy.run_path(str(Path(__file__).with_name("paley-delayed-common-support-gap-certificate.py")))
ORBIT = CERT["ORBIT"]


def support_masks(z, threshold, sigma):
    inner, outer = [0], [0]
    for i, value in enumerate(z[1:], 1):
        margin = sigma * value - threshold
        if margin >= 0:
            inner.append(i)
        if not margin < 0:
            outer.append(i)
    return inner, outer


def advance(z, offsets, full_sign):
    phi = [(value * value + offset).sqrt() for value, offset in zip(z, offsets)]
    positions = acb.dft(CERT["expand"](phi))
    image = acb.dft([s * value for s, value in zip(full_sign, positions)], inverse=True)
    updated = [(value + transformed.real) / 2 for value, transformed in zip(z, image)]
    assert all(value.is_finite() for value in updated)
    return updated


def replay(label, n, signs, ratio, gap_denominator):
    T = round(n ** (1 / 3))
    T += T**3 < n
    b = 4 * T
    horizons = sorted(r for r in {b, isqrt(b)} if r >= 4)
    thresholds = {r: arb(1) / (gap_denominator * r) for r in horizons}
    full_sign = CERT["expand"](list(map(int, signs)))
    column = [value.real for value in acb.dft(full_sign, inverse=True)]
    threshold = arb(ratio - 1) / arb(ratio * T * n).sqrt()
    offsets = [arb(4)] + [arb(4) / (T * n)] * (len(signs) - 1)
    z = [arb(0)] * len(signs)
    cache = {}
    counts = {r: {"certified_both": 0, "zero_witness_times": 0, "unresolved_times": 0,
                  "ambiguous_sites": 0, "zero_witness_orders": set()} for r in horizons}

    for t in range(b):
        active = [r for r in horizons if r // 4 <= t < r]
        if active:
            sides = {sigma: support_masks(z, threshold, sigma) for sigma in (1, -1)}
            zero_orders = [CERT["subgroup_witness"](n, signs, sides[sigma][0], sigma) for sigma in sides]
            for r in active:
                counts[r]["ambiguous_sites"] += sum(len(outer) - len(inner) for inner, outer in sides.values())
                if any(zero_orders):
                    counts[r]["zero_witness_times"] += 1
                    counts[r]["zero_witness_orders"].update(order for order in zero_orders if order)
                    continue
                certified = True
                for sigma, (_, outer) in sides.items():
                    key = (r, sigma, tuple(outer))
                    if key not in cache:
                        cache[key] = False
                        if len(outer) < len(z):
                            with ctx.workprec(128):
                                leakage, gram = CERT["matrices"](n, column, outer, sigma)
                                matrix = leakage - gram * thresholds[r]
                                try:
                                    CERT["certify_pd"](matrix, CERT["midpoint"](matrix))
                                    cache[key] = True
                                except (AssertionError, LinAlgError):
                                    pass
                    certified &= cache[key]
                counts[r]["certified_both" if certified else "unresolved_times"] += 1
        if t + 1 < b:
            z = advance(z, offsets, full_sign)

    for r in horizons:
        values = counts[r]
        values["zero_witness_orders"] = sorted(values["zero_witness_orders"])
        print(json.dumps(dict(field=label, T=T, horizon=r, ratio=ratio, threshold=f"1/{gap_denominator * r}",
                              times=r - r // 4, **values)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[97, 401, 997])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[19, 31])
    parser.add_argument("--ratio", type=int, default=8)
    parser.add_argument("--gap-denominator", type=int, default=100)
    parser.add_argument("--precision", type=int, default=768)
    args = parser.parse_args()
    if args.ratio <= 1 or args.gap_denominator <= 0 or args.precision < 64:
        parser.error("expected ratio greater than one, positive gap denominator and at least 64 bits")
    ctx.prec = args.precision
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, signs = ORBIT["field"](p)
        replay(str(p), n, signs, args.ratio, args.gap_denominator)
    for r in args.square_roots:
        signs = CERT["square_field_sign"](r)
        n = signs.size
        replay(f"{r}^2", n, signs[: n // 2 + 1], args.ratio, args.gap_denominator)


if __name__ == "__main__":
    main()
