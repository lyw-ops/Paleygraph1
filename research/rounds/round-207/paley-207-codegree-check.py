"""R207: certify three-column costs and finite trace identities from exact rows.

Run from the repository root: .venv/bin/python -B research/paley-207-codegree-check.py
R201 supplies exact codegree rows, even dual rounding and the baseline checker.
R194 supplies the finite-field power table. No optimization output is trusted.
"""
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

import numpy as np
from flint import acb, arb_mat, ctx
from scipy.optimize import linprog

R201 = run_path(str(Path(__file__).with_name("paley-201-codegree-check.py")))
SCALE = 10**12


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def orthogonal_axes(columns):
    axes = []
    for column in columns:
        axis = list(column)
        for earlier in axes:
            norm = dot(earlier, earlier)
            prod = dot(earlier, axis)
            axis = [norm*x - prod*y for x, y in zip(axis, earlier)]
        common = gcd(*axis)
        if common:
            axes.append([x//common for x in axis])
    return axes


def check_field_trace(p, power, base, off, mask):
    """Direct cubic sums on the full field, independent of codegree convolution."""
    q = p**power
    n = len(base)
    _, exp, logs = R201["FIELD"]["construction_a"](p, power)
    codes = np.arange(q, dtype=np.int64)
    places = np.array([p**i for i in range(power)])
    digits = (codes[:, None]//places) % p
    chi = np.zeros(q, dtype=np.int64)
    chi[1:] = 1-2*(logs[1:] % 2)

    def sub(a, b):
        return ((digits[a]-digits[b]) % p) @ places

    first = chi*chi[sub(codes, 1)]
    tau = np.array([first @ chi[sub(codes, x)] for x in codes])
    sign = chi[sub(1, codes)]
    assert tau[1]**2 == 1
    # P is -Sym²Leg in perverse normalization times q^(3/2). Its nodal
    # stalk is -1, not the smooth-fiber value q-tau(1)^2.
    sym = q-tau*tau
    sym[1] = -1
    twist = sym*sign
    for e, x in enumerate(exp):
        xi = exp[(-e) % (q-1)]
        assert sym[xi] == sym[x]
        assert twist[xi] == chi[x]*twist[x]
        unmasked = (1+chi[x])*(twist[x]-sym[x]) - 2*(x == 1)
        pos = int((e % 2 == 0) and sign[x] == -1)
        assert unmasked == 4*pos*(tau[x]**2-q)
        if e % 2 == 0 and e:
            j = e//2
            # On edges C = tau/8 -3/4 -1/n; on nonedges C = tau/8+1/4-1/n.
            offset = 2 if mask[j] else -6
            assert 8*(int(base[j])+int(off[j])+1) == n*(int(tau[x])+offset)


def certify_three(q, base, off, mask):
    n = len(mask)
    multiplier = 64*isqrt(q)
    base = [multiplier*int(x) for x in base]
    off = list(map(int, off))
    mask = list(map(int, mask))
    trace_column = []
    for f, m in zip(off, mask):
        if m:
            quotient, rem = divmod(8*(f+1), n)
            assert rem == 0
            tau = quotient-2
            trace_column.append(n*(tau*tau-q))
        else:
            trace_column.append(0)
    columns = [[multiplier*n*m for m in mask], [multiplier*f for f in off], trace_column]
    # This integer row space divided by multiplier*n spans exactly E+span(B,F,S).
    normal = multiplier*n*q
    transforms = [np.fft.rfft(col).real/normal for col in columns]
    target = np.fft.rfft(base).real/normal
    inequalities = np.column_stack([*transforms, -np.ones_like(target)])
    lp = linprog([0, 0, 0, 1], A_ub=inequalities, b_ub=-target,
                 bounds=(None, None), method="highs",
                 options={"primal_feasibility_tolerance": 1e-10,
                          "dual_feasibility_tolerance": 1e-10})
    assert lp.success, lp.message
    primal = [SCALE*x for x in base]
    for val, col in zip(lp.x[:-1], columns):
        num = round(float(val)*SCALE)
        primal = [x+num*y for x, y in zip(primal, col)]
    assert primal[0] == 0 and all(x == primal[-i] for i, x in enumerate(primal))
    top = max(int(z.real.upper().ceil().unique_fmpz()) for z in acb.dft(primal))
    upper = Fraction(top, SCALE*normal)

    axes = orthogonal_axes(columns)
    levels = len({v for v, m in zip(off, mask) if m})
    assert len(axes) == min(3, levels)
    dual = R201["round_even_position_weights"](-lp.ineqlin.marginals, n)
    for axis in axes:
        R201["project_out"](dual, axis)
    den = lcm(*(v.denominator for v in dual))
    ints = [int(v*den) for v in dual]
    assert ints[0] == den and all(x == ints[-i] for i, x in enumerate(ints))
    assert all(dot(ints, col) == 0 for col in columns)
    floor = min(int(z.real.lower().floor().unique_fmpz()) for z in acb.dft(ints))
    # Repaired circulant has a certified PSD spectrum; divide by its diagonal.
    lower = Fraction(dot(ints, base), normal*(den+max(0, -floor)))
    assert 0 <= upper-lower < Fraction(1, 10**8)
    return levels, (lower, upper)


def box(interval):
    lo, hi = interval
    return (lo.numerator*10**8//lo.denominator, -(-hi.numerator*10**8//hi.denominator))


def exact_49_tie(base, off, mask):
    """A common optimal primal, plus a feasible dual on its four active modes."""
    n = len(base)
    assert n == 24
    columns = [list(map(int, row)) for row in (base, off, n*mask, off*off)]
    for row in columns[:3]:
        at_six = sum(v*(1, 0, -1, 0)[i % 4] for i, v in enumerate(row))
        at_twelve = sum(v*(-1)**i for i, v in enumerate(row))
        assert at_six == at_twelve
    e, f, b, s = [[z.real for z in acb.dft(row)] for row in columns]
    triple = [6, 8, 9]
    support = [*triple, 12]
    candidates = arb_mat([[f[k], b[k], -1] for k in triple]).solve(
        arb_mat([[-e[k]] for k in triple]))
    t, beta, high = [candidates[i, 0] for i in range(3)]
    assert all(high > e[k]+t*f[k]+beta*b[k] for k in range(n//2+1) if k not in support)
    matrix = arb_mat([[1]*4, *[[col[k] for k in support] for col in (f, b, s)]])
    weights = matrix.solve(arb_mat([[1], [0], [0], [0]]))
    assert all(weights[i, 0] > 0 for i in range(4))


def main():
    ctx.prec = 192
    print("q / nonedge levels / R201 box / R207 box / strict separation (units 1e-8)")
    for p, power in R201["ORDERS"]:
        q, base, off, mask = R201["exact_rows"](p, power)
        if q <= 401:
            check_field_trace(p, power, base, off, mask)
        _, previous = R201["certify"](q, base, off, mask, "two")
        if q == 49:
            exact_49_tie(base, off, mask)
        levels, current = certify_three(q, base, off, mask)
        if levels <= 2:
            assert max(previous[0], current[0]) <= min(previous[1], current[1])
        print(q, levels, box(previous), box(current), current[1] < previous[0], flush=True)


if __name__ == "__main__":
    main()
