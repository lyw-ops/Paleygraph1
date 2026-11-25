"""R202 independent enumeration by pivot entries, interval cosine sums and minor bounds."""
from fractions import Fraction
from itertools import combinations
from math import comb

import numpy as np
from flint import arb, ctx, fmpq
from scipy.optimize import linprog


def field_units(p, modulus):
    """Find a generator by exact multiplication in F_p[u]/(modulus).

    The coefficient tuple lists the low coefficients of a monic polynomial.
    The full-length cycle and nonzero coverage certify this presentation.
    """
    degree = len(modulus)
    q = p**degree
    digits = [tuple((a // p**j) % p for j in range(degree)) for a in range(q)]

    def multiply(left, right):
        if degree == 1:
            return left * right % p
        coeffs = [0] * (2*degree-1)
        for i, x in enumerate(digits[left]):
            for j, y in enumerate(digits[right]):
                coeffs[i+j] += x*y
        for i in range(2*degree-2, degree-1, -1):
            for j, c in enumerate(modulus):
                coeffs[i-degree+j] -= coeffs[i]*c
        return sum((c % p)*p**i for i, c in enumerate(coeffs[:degree]))

    for g in range(2, q):
        powers = [1]
        x = g
        while x != 1 and x not in powers and x != 0:
            powers.append(x)
            x = multiply(x, g)
        if x == 1 and len(powers) == q-1:
            assert set(powers) == set(range(1, q))
            return powers, digits
    raise ArithmeticError("No primitive element")


def check_formulas(p, digits, Q, edges, counts):
    """Test R6 (4) and R201 (1),(2) as identities of exact positional rows."""
    q, n, d = len(digits), len(Q), len(edges)
    squares = set(Q)
    def chi(x):
        return 0 if x == 0 else (1 if x in squares else -1)
    def subtract(u,v):
        if q == p:
            return (u-v) % p
        return sum(((a-b) % p)*p**i for i,(a,b) in enumerate(zip(digits[u],digits[v])))
    sign = [chi(subtract(1,x)) for x in Q]
    assert sign[0] == 0 and sum(sign) == -1
    cubic_factor = [chi(u)*chi(subtract(u,1)) for u in range(q)]
    h = Fraction(d*n-d*d,n)
    constant_residual = []
    for j, x in enumerate(Q):
        conv = sum(v*sign[(j-i) % n] for i, v in enumerate(sign))
        if j:
            t = sum(v*chi(subtract(u,x)) for u,v in enumerate(cubic_factor))
            assert 2*conv == t-2
        g = Fraction(2*conv,q) - int(j == 0)
        edge = int(j in edges)
        nonedge = int(j != 0 and not edge)
        C = counts[j] - Fraction(d*d,n) - h*int(j == 0)
        diagonal = Fraction(3,q)*int(j == 0)
        assert C*edge == Fraction(q,16)*((1+sign[j])*g+diagonal) - (Fraction(1,2)+Fraction(1,n))*edge
        assert C*nonedge == Fraction(q,16)*((1-sign[j])*g+diagonal) + (Fraction(1,2)-Fraction(1,n))*nonedge
        H = C-nonedge
        constant_residual.append(H-Fraction(q,8)*g-(Fraction(7,8)+Fraction(1,n))*int(j == 0))
    assert len(set(constant_residual)) == 1


def data(p, modulus):
    powers, digits = field_units(p, modulus)
    q = len(powers)+1
    n = (q-1)//2
    Q = powers[::2]
    squares = set(Q)
    def one_minus(x):
        return sum(((int(i == 0)-v) % p)*p**i for i, v in enumerate(digits[x]))
    edges = {j for j, x in enumerate(Q) if one_minus(x) in squares}
    assert len(edges) == n//2-1 and 0 not in edges and edges == {-j % n for j in edges}
    # Neighbours of the vertices 1 and g^{2j} are translates in logarithmic indices.
    counts = [len(edges.intersection((i+j) % n for i in edges)) for j in range(n)]
    assert all(counts[j] == counts[-j] for j in range(n))
    check_formulas(p, digits, Q, edges, counts)
    sites = [j for j in range(1, n//2+1) if j not in edges]
    modes = range(n//2+1)
    cos = [arb.cos_pi_fmpq(fmpq(2*j, n)) for j in range(n)]
    orbit = {j: [cos[(k*j) % n] * (1 if 2*j == n else 2) for k in modes]
             for j in range(1, n//2+1)}
    def transform(row):
        return [sum((v*orbit[j][k] for j, v in row.items()), arb(0)) for k in modes]
    E = transform({j: n*counts[j]-len(edges)**2 for j in range(1,n//2+1) if j in edges})
    E = [e/(n*q) for e in E]
    mask = transform({j: 1 for j in sites})
    offcounts = transform({j: counts[j] for j in sites})
    if len(modulus) == 2:
        subgroup = range(0, n, n//(p-1))
        assert all(j in edges for j in subgroup if j)
        evaluation = sum(Fraction(n*counts[j]-len(edges)**2, n) for j in subgroup if j)
        reference = Fraction(q+7,8) + Fraction(1,n) - Fraction(q+1,p+1)
        assert evaluation == reference
        print("square clique evaluation", q, evaluation, flush=True)
    if q == 125:
        assert n//2 in sites and len(orbit[n//2]) == len(modes)
        assert all(v == (-1)**k for k, v in enumerate(orbit[n//2]))
    return q, E, mask, offcounts, sites, counts, orbit


def location_columns(selected, mask, offcounts, sites, counts, orbit):
    # Nonedge entries off the selected set are affine in the integer codegree.
    # Parameters are actual row entries at selected and extremal codegree sites.
    columns = [orbit[j] for j in selected]
    remaining = set(sites).difference(selected)
    if remaining:
        lo = min(counts[j] for j in remaining)
        hi = max(counts[j] for j in remaining)
        m = [v - sum(col[k] for col in columns) for k, v in enumerate(mask)]
        if lo == hi:
            columns.append(m)
        else:
            v = [w - sum(counts[j]*orbit[j][k] for j in selected)
                 for k, w in enumerate(offcounts)]
            high = [(b-lo*a)/(hi-lo) for a, b in zip(m,v)]
            columns.extend([[a-b for a,b in zip(m,high)], high])
    return columns


def enclosure(E, columns):
    scale = 10**14
    slopes = np.array([[float(x) for x in col] for col in columns]).T
    result = linprog([0.]*len(columns)+[1.], A_ub=np.column_stack((slopes,-np.ones(len(E)))),
                     b_ub=[-float(e) for e in E], bounds=(None,None), method="highs",
                     options={"dual_feasibility_tolerance":1e-10,"primal_feasibility_tolerance":1e-10})
    assert result.success
    # No property of the LP oracle is used below, except for its suggestions.
    entries = [arb(round(float(v)*scale))/scale for v in result.x[:-1]]
    upper = max((e + sum(x*c[k] for x,c in zip(entries,columns))).upper() for k,e in enumerate(E))
    weights = [max(0,round(-float(v)*scale)) for v in result.ineqlin.marginals]
    total = sum(weights)
    assert total > 0
    nonzero = [(k, w) for k,w in enumerate(weights) if w]
    def mean(col):
        return sum((w*col[k] for k,w in nonzero),arb(0))/total
    # M I - R/q is PSD with diagonal M at its largest eigenvalue M.
    # Two-by-two principal minors bound every free pivot entry in [-M,M].
    # Thus M >= mean(E)-M sum_i |mean(column_i)| for any genuine probability.
    lower = (mean(E)/(1+sum(abs(mean(col)) for col in columns))).lower()
    assert lower <= upper and upper-lower < arb(1)/10**9
    return lower, upper


EXPECTED = {
    25: [(10999999,11000001)]*3,
    49: [(7973918,7973919),(6699752,6699753),(6207482,6207483)],
    125:[(6666394,6666395),(6614179,6614180),(6614179,6614180)],
    41: [(9813427,9813428),(8169948,8169949),(7307946,7307947)],
    97: [(12500977,12500978),(10132430,10132431),(9596464,9596465)],
    401:[(12572276,12572277),(12145464,12145465)],
    1009:[(12578591,12578592),(12388963,12388964)]
}


def main():
    ctx.prec = 160
    for p, modulus in [(5,(2,0)),(7,(1,0)),(5,(1,1,0)),
                        (41,(0,)),(97,(0,)),(401,(0,)),(1009,(0,))]:
        q, E, mask, offcounts, sites, counts, orbit = data(p, modulus)
        for s, (published_lo, published_hi) in enumerate(EXPECTED[q]):
            certificates = []
            for selected in combinations(sites,s):
                cols = location_columns(selected,mask,offcounts,sites,counts,orbit)
                certificates.append(enclosure(E,cols))
            assert len(certificates) == comb(len(sites),s)
            lo, hi = (min(v) for v in zip(*certificates))
            assert lo*10**8 >= published_lo and hi*10**8 <= published_hi
            if q in {97,401,1009}:
                assert (lo > arb(1)/8) if s == 0 else (hi < arb(1)/8)
            low_tick = int((lo*10**12).lower().floor().unique_fmpz())
            high_tick = int((hi*10**12).upper().ceil().unique_fmpz())
            print(q,s,len(certificates),f"[{low_tick},{high_tick}] / 10^12",flush=True)
        if q == 401:
            free = location_columns(sites,mask,offcounts,sites,counts,orbit)
            lo, hi = enclosure(E,free)
            assert lo*10**9 >= 72567905 and hi*10**9 <= 72567906
            print("free",q,f"[{int((lo*10**12).lower().floor().unique_fmpz())},"
                          f"{int((hi*10**12).upper().ceil().unique_fmpz())}] / 10^12",flush=True)


if __name__ == "__main__":
    main()
