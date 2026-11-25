"""Certify the fixed-t, two-parameter and free codegree completion LPs.

HiGHS only proposes trial coefficients and weights. Integer positional row
identities and Arb DFT enclosures certify both sides for the original data.
Replay: .venv/bin/python -B research/paley-201-codegree-check.py
"""
from fractions import Fraction
from math import lcm
from pathlib import Path
from runpy import run_path

import numpy as np
from flint import acb, ctx
from scipy.optimize import linprog


FIELD = run_path(str(Path(__file__).with_name("paley-194-nsuniv-field.py")))
ORDERS = [(5, 2), (7, 2), (5, 3), (41, 1), (97, 1), (401, 1), (1009, 1), (9413, 1)]
SCALE = 10**12


def exact_rows(p, degree):
    q = p**degree
    n = (q - 1) // 2
    d = (q - 5) // 4
    sign, _ = FIELD["sign_a"](p, degree)
    edge = (sign == 1).astype(np.int64)
    nonedge = (sign == -1).astype(np.int64)
    assert sum(edge) == d and sum(nonedge) == n // 2
    assert all(sign[i] == sign[-i] for i in range(n)) and sign[0] == 0
    # Integral multiplication, folded to cyclic convolution; n times the residual.
    conv = np.convolve(edge, edge)
    conv[:n-1] += conv[n:]
    centered = n * conv[:n] - d*d
    assert centered[0] == d*(n-d)
    centered[0] = 0
    return q, edge*centered, nonedge*centered, nonedge


def unrestricted_columns(nonedge, n):
    rows = []
    for i in range(1, n//2+1):
        if nonedge[i]:
            col = np.zeros(n, dtype=np.int64)
            col[i] = col[-i] = n
            rows.append(col)
    return rows


def round_even_position_weights(weights, n):
    # linprog carries one total mass per pair of inverse frequencies.
    half = weights.copy()
    half[1:-1] /= 2
    pos = np.fft.irfft(half, n=n)*n
    quant = [Fraction(round(float(x)*SCALE), SCALE) for x in pos[:n//2+1]]
    quant[0] = Fraction(1)
    return [quant[min(i, n-i)] for i in range(n)]


def project_out(row, axis):
    """Exact positional projection. All axes used successively are orthogonal."""
    size = sum(x*x for x in axis)
    if size:
        coef = sum(w*x for w, x in zip(row, axis)) / size
        for i, x in enumerate(axis):
            row[i] -= coef*x


def dual_bound(base, nonedge, off, kind, weights, normal):
    n = len(base)
    row = round_even_position_weights(weights, n)
    mask = list(map(int, nonedge))
    if kind == "free":
        for i, keep_out in enumerate(mask):
            if keep_out:
                row[i] = Fraction(0)
    else:
        project_out(row, mask)
        if kind == "two":
            count = sum(mask)
            total = sum(map(int, off))
            centered = [count*int(x)-m*total for x, m in zip(off, mask)]
            project_out(row, centered)
    denom = lcm(SCALE, *(v.denominator for v in row))
    ints = [int(v*denom) for v in row]
    assert ints[0] == denom and all(ints[i] == ints[-i] for i in range(n))
    assert sum(w*m for w, m in zip(ints, mask)) == 0
    if kind == "two":
        assert sum(w*int(x) for w, x in zip(ints, off)) == 0
    if kind == "free":
        assert all(w == 0 for w, m in zip(ints, mask) if m)
    spec = acb.dft(ints)
    floor = min(int(z.real.lower().floor().unique_fmpz()) for z in spec)
    # Add diag and divide by the new diagonal. Entrywise integrality preserves
    # the exact annihilators, and the PSD circulant now has diagonal 1.
    repair = max(0, -floor)
    assert base[0] == 0
    return Fraction(sum(w*int(x) for w, x in zip(ints, base)),
                    (denom+repair)*normal)


def certify(q, edge, off, nonedge, kind):
    n = len(edge)
    normal = n*q
    base = edge+off if kind == "one" else edge
    if kind == "free":
        cols = unrestricted_columns(nonedge, n)
    elif kind == "two":
        cols = [off, n*nonedge]
    else:
        cols = [n*nonedge]
    spec = np.fft.rfft(np.array(cols), axis=1).real.T/normal
    A = np.column_stack([spec, -np.ones(n//2+1)])
    lp = linprog([0]*len(cols)+[1], A_ub=A, b_ub=-np.fft.rfft(base).real/normal,
                 bounds=(None, None), method="highs",
                 options={"dual_feasibility_tolerance": 1e-10,
                          "primal_feasibility_tolerance": 1e-10})
    assert lp.success, lp.message
    # Coefficients are now exact integers over SCALE. Multiply with Python
    # integers, so large n*codegree*SCALE cannot overflow.
    candidate = [SCALE*int(x) for x in base]
    for col, val in zip(cols, lp.x[:-1]):
        num = round(float(val)*SCALE)
        candidate = [c+num*int(x) for c, x in zip(candidate, col)]
    assert candidate[0] == 0 and all(candidate[i] == candidate[-i] for i in range(n))
    hi = max(int(z.real.upper().ceil().unique_fmpz()) for z in acb.dft(candidate))
    upper = Fraction(hi, normal*SCALE)
    lower = dual_bound(base, nonedge, off, kind, -lp.ineqlin.marginals, normal)
    assert lower <= upper and upper-lower < Fraction(1, 10**8), (q, kind, lower, upper)
    # Verify the printed six-place midpoint with an outward radius of 10^-6.
    center = round((upper+lower)*500000)
    radius = Fraction(1, 10**6)
    assert center*radius-radius <= lower <= upper <= center*radius+radius
    return f"{center//10**6}.{center%10**6:06d}", (lower, upper)


def main():
    ctx.prec = 128
    print("q  t=0  t=1  two  free  (all normalized by q; radius 0.000001)")
    for p, degree in ORDERS:
        q, edge, off, nonedge = exact_rows(p, degree)
        results = {}
        for kind in ["zero", "one", "two"] + (["free"] if q <= 401 else []):
            results[kind] = certify(q, edge, off, nonedge, kind)
        if q == 401:
            assert results["free"][1][1] < Fraction(1,8) < results["two"][1][0]
        print(q, *(r[0] for r in results.values()), flush=True)


if __name__ == "__main__":
    main()
