"""Enclose the fixed-mean Euclidean defect below actual theta endpoints."""

import argparse
from decimal import Decimal
from fractions import Fraction
import json
from math import sqrt
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np


RESEARCH = Path(__file__).resolve().parent
CAPS = runpy.run_path(str(RESEARCH / "paley-uncapping-cap-loss.py"))
ANCHOR = runpy.run_path(str(RESEARCH / "anchored-repair-20.py"))
SCALE = 10**14


def cube_ceiling(n):
    t = int(n ** (1 / 3))
    while t**3 < n:
        t += 1
    return t


def rational_ball(value):
    return arb(value.numerator) / value.denominator


def decimal_bounds(lower, upper):
    scale = 10**10
    down = int((lower * scale).lower().floor().unique_fmpz())
    up = int((upper * scale).upper().ceil().unique_fmpz())
    return str(Decimal(down) / scale), str(Decimal(up) / scale)


def propose(sign, side, mean, steps):
    n = len(sign)
    _, pinned, _, diagonal, column, _ = ANCHOR["anchored_tools"](sign, side)
    seed = mean + (sqrt(n) - mean) * column / diagonal
    previous = trial = best = seed
    momentum, best_value = 1.0, float("inf")
    for step in range(steps + 1):
        neg = np.maximum(-trial, 0.0)
        neg[0] = 0.0
        value = float(neg @ neg)
        if value < best_value:
            best, best_value = trial, value
        if step == steps:
            break
        updated = trial + pinned(neg)
        next_momentum = (1 + sqrt(1 + 4 * momentum**2)) / 2
        trial = updated + ((momentum - 1) / next_momentum) * (updated - previous)
        previous, momentum = updated, next_momentum

    neg = np.maximum(-best, 0.0)
    neg[0] = 0.0
    contact = neg - pinned(neg)
    contact[0] -= float(column @ neg) / diagonal
    return best - seed, contact


def rounded_transform(vector, mask):
    n = len(mask)
    coeff = np.fft.rfft(vector).real
    integers = [round(SCALE * float(coeff[min(i, n - i)])) if use else 0
                for i, use in enumerate(mask)]
    return [x.real / SCALE for x in acb.dft(integers, inverse=True)]


def enclose(sign, side, mean, correction, contact, square_root=None):
    n = len(sign)
    root_n = arb(n).sqrt()
    opposite = sign == -side
    diagonal = arb(int(np.count_nonzero(opposite))) / n
    column = [x.real for x in acb.dft([int(use) for use in opposite], inverse=True)]
    direction = rounded_transform(correction, opposite)
    gain = (root_n - mean - direction[0]) / diagonal
    upper = sum((-(mean + gain * c + w)).max(arb(0))**2
                for c, w in zip(column[1:], direction[1:])) / root_n

    row = rounded_transform(contact, sign == side)
    shift = max([arb(0)] + [(-x).upper() for x in row])
    # Adding a constant repairs positivity and preserves Fourier support.
    row = [x + shift for x in row]
    margin = (root_n * row[0] - mean * sum(row)).max(arb(0))
    bulk = sum(x*x for x in row[1:])
    lower = margin**2 / (root_n * bulk) if bulk > 0 else arb(0)
    if square_root is not None and side == 1:
        count = (square_root + 1) // 2
        exact_subfield = (root_n - mean * count).max(arb(0))**2 / (root_n * (count - 1))
        lower = lower.lower().max(exact_subfield.lower())
    lo, hi = lower.lower().max(arb(0)), upper.upper()
    if lo > hi:
        raise ValueError("inconsistent defect bounds")
    return lo, hi


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--offsets", type=Fraction, nargs="+", default=[Fraction(1, 4), Fraction(1, 2)])
    parser.add_argument("--steps", type=int, default=2048)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply a prime or a square root")
    if args.steps < 0 or min(args.offsets) <= 0:
        parser.error("use positive offsets and a nonnegative iteration count")
    if any(h < 5 for h in args.square_roots):
        parser.error("the profile requires square roots at least 5")
    ctx.prec = 192
    witnesses = json.loads((RESEARCH / "paley-uncapping-cap-loss-witnesses.json").read_text())
    cases = []
    for p in args.primes:
        saved = [row for row in witnesses if row["p"] == p]
        if not saved:
            parser.error(f"no certified theta witnesses for the prime {p}")
        witness = max(saved, key=lambda row: row["cap"])
        theta, _, _ = CAPS["check"](witness)
        sign = CAPS["paley_sign"](p)
        size = arb(len(sign)).sqrt()
        endpoints = {
            side: (rational_ball(theta[side][0]) / size).union(size / rational_ball(theta[-side][0]))
            for side in (1, -1)
        }
        cases.append((p, None, sign, endpoints))
    for h in args.square_roots:
        sign = ANCHOR["R17"]["square_field_sign"](h)
        size = arb(len(sign)).sqrt()
        cases.append((h*h, h, sign, {1: (h - 1) / size, -1: ((h + 1) // 2) / size}))

    for order, square_root, sign, endpoints in cases:
        for side, endpoint in endpoints.items():
            for d in args.offsets:
                mean = endpoint - rational_ball(d) / arb(cube_ceiling(len(sign))).sqrt()
                correction, contact = propose(sign, side, float(mean.mid()), args.steps)
                lo, hi = enclose(sign, side, mean, correction, contact, square_root)
                lower, upper = decimal_bounds(lo, hi)
                print(json.dumps(dict(order=order, square_root=square_root, side=side,
                                      d=str(d), lower=lower, upper=upper)), flush=True)


if __name__ == "__main__":
    main()
