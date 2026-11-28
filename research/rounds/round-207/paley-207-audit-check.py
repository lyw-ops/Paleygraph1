"""Independent R207 audit. Run with the Paley venv's python -B.

No project imports or saved rows. Integer bitset counts and full cubic sums build
and cross-check the rows. Certified cosine sums and small interval systems bound
the LP in frequency coordinates. HiGHS proposes coefficients and support only.
"""

from fractions import Fraction
from math import isqrt

import numpy as np
from flint import arb, arb_mat, ctx, fmpq, fq_default_ctx
from scipy.optimize import linprog


ORDERS = [(5, 2), (7, 2), (5, 3), (41, 1), (97, 1), (401, 1),
          (1009, 1), (9413, 1)]
COS_SCALE = 10**32


def primes_dividing(n):
    factors = []
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            factors.append(p)
            while n % p == 0:
                n //= p
    return factors + ([n] if n > 1 else [])


def field_data(p, degree):
    q = p**degree
    divisors = primes_dividing(q - 1)
    if degree == 1:
        gen = next(g for g in range(2, p)
                   if all(pow(g, (p-1)//d, p) != 1 for d in divisors))
        powers = [pow(gen, j, p) for j in range(q-1)]
        chi = [pow(x, (p-1)//2, p) for x in range(p)]
        chi = np.array([-1 if a == p-1 else a for a in chi], dtype=np.int64)
        # chi(u-x) is a contiguous length-q slice of this periodic array.
        twice = np.tile(chi, 2)
        def shifted(x):
            return twice[q-x:2*q-x]
        return powers, chi, shifted

    field = fq_default_ctx(p, degree, "v")
    elements = [field([(i//p**j) % p for j in range(degree)]) for i in range(q)]
    def encode(a):
        return sum(int(t)*p**j for j, t in enumerate(a.to_list()))
    gen = next(a for a in elements[2:] if all(a**((q-1)//d) != 1 for d in divisors))
    powers = [encode(gen**j) for j in range(q-1)]
    euler = [a**((q-1)//2) for a in elements]
    assert all(x == 0 or x == 1 or x == -field.one() for x in euler)
    chi = np.array([0 if x == 0 else 1 if x == 1 else -1 for x in euler])
    def shifted(x):
        return np.array([chi[encode(a-elements[x])] for a in elements])
    return powers, chi, shifted


def build(p, degree):
    q = p**degree
    n = (q-1)//2
    powers, chi, shifted = field_data(p, degree)
    assert len(set(powers)) == q-1
    first = chi*shifted(1)
    # chi(-1)=1, so shifted(1) at x gives chi(1-x) as well.
    sign = shifted(1)
    tau = [int(first @ shifted(x)) for x in range(q)]
    assert tau[1] == -1
    sigma = [int(sign[x]) for x in powers[::2]]
    edges = [int(s == 1) for s in sigma]
    bits = sum(e << j for j, e in enumerate(edges))
    full_bits = (1 << n)-1
    counts = [(bits & (((bits << j) & full_bits) | (bits >> (n-j)))).bit_count()
              for j in range(n)]
    d = sum(edges)
    assert d == (q-5)//4 and counts[0] == d
    # n times the exact C, E, F. No Fourier calculation supplies a codegree.
    centered = [0] + [n*v-d*d for v in counts[1:]]
    base = [a*c for a, c in zip(edges, centered)]
    mask = [int(s == -1) for s in sigma]
    levels = sorted({v for v, m in zip(counts, mask) if m})
    location = (d*d+n//2)//n
    linear = [m*(v-location) for m, v in zip(mask, counts)]
    quadratic = [v*v for v in linear]
    for j, x in enumerate(powers):
        inv = powers[-j % (q-1)]
        assert tau[inv] == chi[x]*tau[x]
        assert sign[inv] == chi[x]*sign[x]
        sym = -1 if x == 1 else q-tau[x]**2
        signed = int(sign[x])*sym
        m = int(j % 2 == 0 and sign[x] == -1)
        assert (1+chi[x])*(signed-sym)-2*int(x == 1) == 4*m*(tau[x]**2-q)
        if j % 2 == 0 and x != 1:
            c = centered[j//2]
            assert 8*(c+1) == n*(tau[x]+(2 if m else -6))
            if m:
                assert 64*c*c == n*n*(tau[x]**2-q)+32*(n-4)*c+n*n*q-4*(n-4)**2
    # Inverse-transform versions of (2), including its separate zero-mode term.
    for j, x in enumerate(powers[::2]):
        delta = int(j == 0)
        qg = -3 if delta else tau[x]-2
        assert 16*mask[j]*centered[j] == n*(qg*(1-sigma[j])+3*delta)+(8*n-16)*mask[j]
        assert 8*(centered[j]-n*mask[j]) == n*qg+(7*n+8)*delta-2*(q+3)
    assert sum(centered)-n*sum(mask) == -n*d+d*d-n*n//2
    # Exact Gaussian-integer evaluations at the two bad lifts and the two
    # quartic lifts. The four residue sums encode powers of i without rounding.
    def quartic(row, exponent):
        buckets = [0]*4
        for j, v in enumerate(row):
            buckets[(j*exponent) % 4] += int(v)
        return buckets[0]-buckets[2], buckets[1]-buckets[3]
    jacobi = [sign[x] for x in powers]
    p_trace = [-1 if x == 1 else q-tau[x]**2 for x in powers]
    d_trace = [v*s for v, s in zip(p_trace, jacobi)]
    n_trace = [s*tau[x] for x, s in zip(powers, jacobi)]
    masked = [int(j % 2 == 0 and jacobi[j] == -1)*(tau[x]**2-q)
              for j, x in enumerate(powers)]
    assert quartic(jacobi, 0) == quartic(jacobi, 2) == (-1, 0)
    for row in (n_trace, p_trace):
        assert quartic(row, 1) == quartic(row, 3)
    for h in range(4):
        a, b = quartic(d_trace, h)
        assert quartic(d_trace, h+2) == (a, -b)
        first_p, second_p = quartic(p_trace, h), quartic(p_trace, h+2)
        re, im = quartic(masked, h)
        assert 4*re == 2*a-first_p[0]-second_p[0]-2
        assert 4*im == -first_p[1]-second_p[1]
    if degree == 2:
        r = p
        subfield = [j for j, x in enumerate(powers[::2]) if 0 < x < p]
        assert len(subfield) == r-1 and sum(mask[j] for j in subfield) == 0
        expected = Fraction(q+7, 8)+Fraction(1, n)-Fraction(q+1, r+1)
        assert Fraction(sum(base[j] for j in subfield), n) == expected
    # Integer B, B*(codegree-location), B*(codegree-location)^2 span the
    # same directions as B, F, S, including at the two-level degeneracy.
    return n, base, [mask, linear, quadratic][:min(3, len(levels))], len(levels)


def cosine_spectra(n, rows):
    # Each scaled cosine is within one integer unit of its representative.
    cosines = []
    for j in range(n):
        x = COS_SCALE*arb.cos_pi_fmpq(fmpq(2*j, n))
        nearest = int((x.mid()+arb(1)/2).floor().unique_fmpz())
        assert abs(x-nearest) < 1
        cosines.append(nearest)
    spectra = []
    for row in rows:
        assert row[0] == 0 and all(row[j] == row[-j] for j in range(n))
        folded = [v*(1 if j in (0, n//2) else 2) for j, v in enumerate(row[:n//2+1])]
        radius = sum(map(abs, folded))
        nonzero = [(j, v) for j, v in enumerate(folded) if v]
        spec = []
        for k in range(n//2+1):
            center = sum(v*cosines[j*k % n] for j, v in nonzero)
            spec.append(arb(center, radius)/COS_SCALE)
        spectra.append(spec)
    return spectra


def bracket(n, q, spectra):
    # First row is nE, all direction rows have freely variable scale.
    base = [v/(n*q) for v in spectra[0]]
    cols = [[v/q for v in col] for col in spectra[1:]]
    slopes = np.array([[float(v) for v in col] for col in cols]).T
    target = np.array([float(v) for v in base])
    lp = linprog([0]*len(cols)+[1], A_ub=np.column_stack((slopes, -np.ones(len(base)))),
                 b_ub=-target, bounds=(None, None), method="highs",
                 options={"primal_feasibility_tolerance": 1e-10,
                          "dual_feasibility_tolerance": 1e-10})
    assert lp.success
    coefs = [arb(fmpq(*float(v).as_integer_ratio())) for v in lp.x[:-1]]
    values = [v+sum(t*c[k] for t, c in zip(coefs, cols)) for k, v in enumerate(base)]
    hi = max(v.upper() for v in values)
    support = [k for k, m in enumerate(lp.ineqlin.marginals) if m < -1e-10]
    assert len(support) == len(cols)+1, (q, support)
    matrix = arb_mat([[1]*len(support)] + [[col[k] for k in support] for col in cols])
    weights = matrix.solve(arb_mat([[1]]+[[0]]*len(cols)))
    assert all(weights[i, 0] > 0 for i in range(len(support)))
    lo = sum(weights[i, 0]*base[k] for i, k in enumerate(support)).lower()
    assert hi-lo < arb(1)/10**10
    scale = 10**8
    bounds = (int((scale*lo).floor().unique_fmpz()), int((scale*hi).ceil().unique_fmpz()))
    return bounds, support, [weights[i, 0] for i in range(len(support))]


def tie49(n, rows, spectra, support):
    assert n == 24 and support == [6, 8, 9, 12]
    # Each period gives twice the cosine in the basis (1, sqrt(2)).
    exact = {}
    for k, rational, radical in [(6, [2, 0, -2, 0], [0]), (8, [2, -1, -1], [0]),
                                 (9, [2, 0, 0, 0, -2, 0, 0, 0], [0, -1, 0, 1, 0, 1, 0, -1]),
                                 (12, [2, -2], [0])]:
        def eval_period(row, period):
            return Fraction(sum(v*period[i % len(period)] for i, v in enumerate(row)), 2)
        exact[k] = [(eval_period(row, rational), eval_period(row, radical)) for row in rows]
    assert exact == {6: [(69, 0), (-4, 0), (0, 0), (0, 0)],
                     8: [(25, 0), (0, 0), (-6, 0), (2, 0)],
                     9: [(73, 50), (0, 2), (0, 2), (0, 2)],
                     12: [(69, 0), (-4, 0), (0, 0), (-8, 0)]}
    base, b, u, _ = spectra
    active = [k for k in support if k != 12]
    system = arb_mat([[b[k], u[k], -1] for k in active])
    solution = system.solve(arb_mat([[-base[k]] for k in active]))
    t, s, value = [solution[i, 0] for i in range(3)]
    gaps = [value-(base[k]+t*b[k]+s*u[k]) for k in range(n//2+1) if k not in support]
    assert min(v.lower() for v in gaps) > 0
    return value/(49*n), min(v.lower() for v in gaps)/(49*n)


def main():
    ctx.prec = 192
    for p, degree in [(5, 1), (3, 2), (3, 4)]:
        build(p, degree)
    for p, degree in ORDERS:
        q = p**degree
        n, base, cols, levels = build(p, degree)
        spectra = cosine_spectra(n, [base, *cols])
        old, _, _ = bracket(n, q, spectra[:3])
        new, support, weights = bracket(n, q, spectra)
        if q not in (25, 49):
            assert new[1] < old[0]
        print(q, levels, old, new, "support", support, flush=True)
        if q == 49:
            value, gap = tie49(n, [base, *cols], spectra, support)
            print("common value", value.str(20), "strict slack", gap.str(12),
                  "weights", [w.str(12) for w in weights], flush=True)


if __name__ == "__main__":
    main()
