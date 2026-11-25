"""Certified support optimization for the R202 codegree-completion family.

Every placement of the given budget is enumerated. LP output proposes a
dual and a primal for that placement. Rational operations and an outward
Arb DFT certify both before taking the minimum over placements.
"""
from fractions import Fraction
from itertools import combinations
from math import comb, lcm
from pathlib import Path
from runpy import run_path

import numpy as np
from flint import acb, ctx
from scipy.optimize import linprog

R201 = run_path(str(Path(__file__).with_name("paley-201-codegree-check.py")))
SCALE = 10**12


def bracket(q, base, off, nonedge, positions, real_base, proposed_columns):
    n = len(base)
    normal = n*q
    columns = [proposed_columns[key] for key in ("off", "mask", *positions)]
    constraints = np.column_stack([*columns, -np.ones_like(real_base)])
    fit = linprog([0]*len(columns)+[1], A_ub=constraints, b_ub=-real_base,
                  bounds=(None, None), method="highs",
                  options={"primal_feasibility_tolerance": 1e-10,
                           "dual_feasibility_tolerance": 1e-10})
    assert fit.success, fit.message
    coeff = [round(float(v)*SCALE) for v in fit.x[:-1]]
    primal = [SCALE*int(e)+coeff[0]*int(f)+coeff[1]*n*int(m)
              for e, f, m in zip(base, off, nonedge)]
    for position, weight in zip(positions, coeff[2:]):
        for i in {position, (-position) % n}:
            primal[i] += n*weight
    hi = max(int(v.real.upper().ceil().unique_fmpz()) for v in acb.dft(primal))
    upper = Fraction(hi, normal*SCALE)

    # First zero selected positions, then project away the two remaining
    # rational columns on their complement. The centered second axis is
    # orthogonal to the mask, including when the two axes are dependent.
    dual = R201["round_even_position_weights"](-fit.ineqlin.marginals, n)
    mask = list(map(int, nonedge))
    residual = list(map(int, off))
    for position in positions:
        for i in {position, (-position) % n}:
            dual[i] = Fraction(0)
            mask[i] = residual[i] = 0
    R201["project_out"](dual, mask)
    count, total = sum(mask), sum(residual)
    R201["project_out"](dual, [count*f-m*total for f, m in zip(residual, mask)])
    den = lcm(*(v.denominator for v in dual))
    ints = [int(v*den) for v in dual]
    assert ints[0] == den and all(val == ints[-i] for i, val in enumerate(ints))
    assert all(ints[i] == 0 for i in positions)
    assert sum(v*int(m) for v, m in zip(ints, nonedge)) == 0
    assert sum(v*int(f) for v, f in zip(ints, off)) == 0
    floor = min(int(v.real.lower().floor().unique_fmpz()) for v in acb.dft(ints))
    repair = max(-floor, 0)
    lower = Fraction(sum(v*int(e) for v, e in zip(ints, base)), (den+repair)*normal)
    assert 0 <= upper-lower < Fraction(1, 10**7), (q, positions, lower, upper)
    return lower, upper


def main():
    ctx.prec = 128
    for p, power, budgets in [(5, 2, (0, 1, 2)), (7, 2, (0, 1, 2)),
                              (5, 3, (0, 1, 2)), (41, 1, (0, 1, 2)),
                              (97, 1, (0, 1, 2)), (401, 1, (0, 1)),
                              (1009, 1, (0, 1))]:
        q, base, off, nonedge = R201["exact_rows"](p, power)
        n = len(base)
        locations = [i for i in range(1, n//2+1) if nonedge[i]]
        real_base = np.fft.rfft(base).real/(n*q)
        columns = {"off": np.fft.rfft(off).real/(n*q),
                   "mask": np.fft.rfft(nonedge).real/q}
        for i in locations:
            col = np.zeros(n)
            col[i] = col[-i] = 1
            columns[i] = np.fft.rfft(col).real/q
        for budget in budgets:
            # By nesting, every smaller support is contained in one of the
            # size-budget sets. A zero coefficient is always permitted.
            certificates = [bracket(q, base, off, nonedge, support, real_base, columns)
                            for support in combinations(locations, budget)]
            assert len(certificates) == comb(len(locations), budget)
            lo, hi = map(min, zip(*certificates))
            start = lo.numerator*10**8//lo.denominator
            end = -(-hi.numerator*10**8//hi.denominator)
            print(q, budget, len(certificates), f"[{start},{end}] x 10^-8", flush=True)
            if q in (97, 401, 1009):
                assert (lo > Fraction(1, 8)) if budget == 0 else (hi < Fraction(1, 8))


if __name__ == "__main__":
    main()
