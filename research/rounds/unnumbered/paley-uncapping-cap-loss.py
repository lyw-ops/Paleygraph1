"""Propose or verify rounded finite witnesses for an off-root Fourier cap."""

import argparse
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import sys

from flint import acb, arb, ctx
import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from theta import paley_sign


def propose(p, cap, scale):
    sign = paley_sign(p)
    n = len(sign)
    k = np.arange(1, n // 2 + 1)
    multiplicity = np.where(2 * k == n, 1, 2)
    rows = []
    for side in (1, -1):
        support = k[sign[k] == side]
        primal = np.zeros(n)
        primal[0] = 1
        dual = np.full(n, 1 / n)
        if len(support):
            cosine = np.cos((2 * np.pi / n) * (np.outer(k, support) % n))
            result = linprog(
                -np.ones(len(support)),
                A_ub=np.vstack((-cosine, cosine)),
                b_ub=np.r_[np.ones(len(k)), np.full(len(k), cap - 1)],
                bounds=(None, None),
            )
            if not result.success:
                raise RuntimeError(result.message)
            primal[support] = primal[-support] = result.x / multiplicity[support - 1]
            lower, upper = -result.ineqlin.marginals.reshape(2, -1)
            dual = np.fft.irfft(np.r_[1, (lower - upper) / multiplicity], n)
            dual[sign == side] = 0
        rows.append({
            "sign": side,
            "primal": [round(scale * x) for x in primal[: n // 2 + 1]],
            "dual": [round(scale * x) for x in dual[: n // 2 + 1]],
        })
    return {"p": p, "cap": cap, "scale": scale, "rows": rows}


def real_dft(half, n):
    if len(half) != n // 2 + 1 or any(type(x) is not int for x in half):
        raise ValueError("expected an integral even row in half coordinates")
    full = half + half[1:-1][::-1]
    return [x.real for x in acb.dft(full)[: n // 2 + 1]]


def check(instance):
    p, cap, scale = (instance[key] for key in ("p", "cap", "scale"))
    if type(cap) is not int or type(scale) is not int or cap <= 1 or scale <= 0:
        raise ValueError("expected an integer cap above one and positive scale")
    sign = paley_sign(p)
    n = len(sign)
    half_sign = sign[: n // 2 + 1]
    rows = instance["rows"]
    if sorted(row["sign"] for row in rows) != [-1, 1]:
        raise ValueError("expected both signs")

    bounds, dual_lines = {}, {}
    for row in rows:
        side, primal, dual = (row[key] for key in ("sign", "primal", "dual"))
        spec = real_dft(primal, n)
        dual_spec = real_dft(dual, n)
        if primal[0] != scale:
            raise ValueError("primal identity does not match its scale")
        if any(x and s != side for x, s in zip(primal[1:], half_sign[1:])):
            raise ValueError("primal support violates its sign")
        if any(x and s != -side for x, s in zip(dual[1:], half_sign[1:])):
            raise ValueError("dual support violates its sign")
        if not dual_spec[0] > 0:
            raise ValueError("signed dual has no positive Fourier root")

        shift = max(
            0,
            max(int((-x).upper().ceil().unique_fmpz()) for x in spec[1:]),
            max(int(((x - cap * scale) / (cap - 1)).upper().ceil().unique_fmpz())
                for x in spec[1:]),
        )
        certified_lower = (spec[0] + shift) / (scale + shift)
        neg = sum((-x).max(arb(0)) * (1 if 2 * i == n else 2)
                  for i, x in enumerate(dual_spec[1:], 1))
        intercept = n * dual[0] / dual_spec[0]
        slope = neg / dual_spec[0]
        certified_upper = intercept + cap * slope
        digits = 10**13
        lo = Fraction(int((certified_lower * digits).lower().floor().unique_fmpz()), digits)
        hi = Fraction(int((certified_upper * digits).upper().ceil().unique_fmpz()), digits)
        if not 0 < lo <= hi:
            raise ValueError("invalid theta bracket")
        bounds[side] = (lo, hi)
        dual_lines[side] = (intercept, slope)

    plus, minus = bounds[1], bounds[-1]
    gap = (max(Fraction(0), 1 - plus[1] * minus[1] / n),
           min(Fraction(1), 1 - plus[0] * minus[0] / n))
    return bounds, gap, dual_lines


def decimals(interval):
    digits = 10**13
    lo, hi = interval
    return [str(Decimal((lo * digits).__floor__()) / digits),
            str(Decimal((hi * digits).__ceil__()) / digits)]


def summarize(instances):
    checked = {}
    for instance in instances:
        p, cap = instance["p"], instance["cap"]
        if (p, cap) in checked:
            raise ValueError("duplicate prime and cap")
        checked[p, cap] = check(instance)
    results = []
    for (p, cap), (bounds, gap, dual_lines) in sorted(checked.items()):
        n = (p - 1) // 2
        best_lower = {
            side: max(other[side][0] for (q, _), (other, _, _) in checked.items() if q == p)
            for side in (1, -1)
        }
        losses = {
            side: (max(Fraction(0), best_lower[side] - bounds[side][1]),
                   n / best_lower[-side] - bounds[side][0])
            for side in (1, -1)
        }
        # The signed row bounds every capped objective by the same affine line.
        # Intersection with any uncapped lower witness bounds the free cap below.
        thresholds = {}
        for side, (intercept, slope) in dual_lines.items():
            target = best_lower[side]
            needed = arb(target.numerator) / target.denominator - intercept
            if needed > 0 and slope > 0:
                digits = 10**13
                lower = (digits * needed / slope).lower().floor().unique_fmpz()
                thresholds[str(side)] = str(Decimal(int(lower)) / digits)
        results.append({
            "p": p,
            "cap": cap,
            "theta_plus": decimals(bounds[1]),
            "theta_minus": decimals(bounds[-1]),
            "relative_product_loss": decimals(gap),
            "theta_plus_loss": decimals(losses[1]),
            "theta_minus_loss": decimals(losses[-1]),
            "free_cap_lower_bounds_from_dual": thresholds,
        })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", type=Path)
    parser.add_argument("--primes", type=int, nargs="+")
    parser.add_argument("--caps", type=int, nargs="+")
    args = parser.parse_args()
    ctx.prec = 192
    if args.verify is not None and args.primes is None and args.caps is None:
        print(json.dumps(summarize(json.loads(args.verify.read_text())), indent=2))
    elif args.verify is None and args.primes and args.caps:
        print(json.dumps([propose(p, cap, 10**14) for p in args.primes for cap in args.caps]))
    else:
        parser.error("use --verify PATH or --primes ... --caps ...")


if __name__ == "__main__":
    main()
