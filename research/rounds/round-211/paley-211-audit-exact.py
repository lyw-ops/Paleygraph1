#!/usr/bin/env python3
"""R211 referee replay. Run with python3 -B research/paley-211-audit-exact.py.

Uses only Python integers and fractions. Input polynomials below represent small
fields in the power basis. Large quadratic extensions use the norm character
directly, without constructing their trace from the base-field trace.
"""

from collections import Counter
from fractions import Fraction
from functools import cache
from math import isqrt, prod


class Field:
    """Integers encode coefficients low degree first, in base p."""

    def __init__(self, p, modulus=()):
        self.p = p
        self.q = p ** max(1, len(modulus))
        if not modulus:
            self.sub = lambda x, y: (x-y) % p
            self.mul = lambda x, y: x*y % p
            return
        d = len(modulus)
        powers = [p**i for i in range(d)]
        digits = [[x//place % p for place in powers] for x in range(self.q)]

        def encode(coeffs):
            return sum(place*(c % p) for place, c in zip(powers, coeffs))

        def multiply(left, right):
            raw = [0]*(2*d-1)
            for i, a in enumerate(left):
                for j, b in enumerate(right):
                    raw[i+j] += a*b
            for j in range(2*d-2, d-1, -1):
                for i, c in enumerate(modulus):
                    raw[j-d+i] -= raw[j]*c
            return encode(raw)

        subs = [[encode(a-b for a, b in zip(x, y)) for y in digits] for x in digits]
        muls = [[multiply(x, y) for y in digits] for x in digits]
        self.sub = lambda x, y: subs[x][y]
        self.mul = lambda x, y: muls[x][y]

    def cyclic_order(self):
        for g in range(1, self.q):
            # R208 gives the 49 completion in this particular coordinate.
            if self.q == 49 and self.sub(self.sub(0, self.mul(g, g)), g) != 3:
                continue
            orbit = [1]
            x = g
            while x != 1 and len(orbit) < self.q:
                orbit.append(x)
                x = self.mul(x, g)
            if len(orbit) == self.q-1:
                assert set(orbit) == set(range(1, self.q))
                return orbit
        raise ArithmeticError("no primitive element")


def point_counts(field):
    """Affine y^2=x(x-1)(x-a) point counts minus q, even at a=0,1."""
    roots = Counter(field.mul(y, y) for y in range(field.q))
    curve = [field.mul(x, field.sub(x, 1)) for x in range(field.q)]
    return [sum(roots[field.mul(b, field.sub(x, a))] for x, b in enumerate(curve))
            - field.q for a in range(field.q)]


def check_masks(q, group, trace, chi, sub):
    """Compare coefficient vectors in Z[X]/(X^(q-1)-1), clearing q^(3/2).

    Evaluation at ANY root of unity is exact. The second lift evaluates at
    -X. Removing the singular point adds a constant polynomial.
    """
    square_sum = edge_sum = 0
    p_row = []
    for i, a in enumerate(group):
        sign = chi(sub(1, a))
        parity = (-1)**(i % 2)
        assert parity == chi(a)
        assert trace[group[-i % len(group)]] == parity*trace[a]
        smooth = trace[a]**2-q if i else 0
        v = smooth if i % 2 == 0 else 0
        edge_v = v if sign == 1 else 0
        raw_p = -smooth if i else -1
        raw_d = sign*raw_p
        assert 2*v == -(1+parity)*raw_p - 2*(i == 0)
        assert 4*edge_v == -(1+parity)*(raw_p+raw_d) - 2*(i == 0)
        assert 4*(v-edge_v) == -(1+parity)*(raw_p-raw_d) - 2*(i == 0)
        p_row.append(raw_p)
        square_sum += v
        edge_sum += edge_v
    for raw in (sum(p_row), sum(p_row[::2])-sum(p_row[1::2])):
        assert raw**2 <= 4*q**3
    return square_sum, edge_sum


def characteristic(matrix):
    """Faddeev–LeVerrier, with divisibility checked at each coefficient."""
    n = len(matrix)
    work = [[int(i == j) for j in range(n)] for i in range(n)]
    coeffs = [1]
    for k in range(1, n+1):
        cols = list(zip(*work))
        work = [[sum(a*b for a, b in zip(row, col)) for col in cols] for row in matrix]
        c, rem = divmod(-sum(work[i][i] for i in range(n)), k)
        assert not rem
        coeffs.append(c)
        for i in range(n):
            work[i][i] += c
    assert not any(any(row) for row in work)
    return tuple(coeffs)


def eval_scaled(poly, u, v=1):
    """v^degree times the value at u/v; v positive."""
    value = poly[0]
    scale = 1
    for c in poly[1:]:
        scale *= v
        value = value*u+c*scale
    return value


def derivatives(poly):
    while len(poly) > 1:
        yield poly
        poly = tuple(c*(len(poly)-1-i) for i, c in enumerate(poly[:-1]))


TICKS = 10**8


@cache
def top_tick(poly, normal):
    # All roots are real. All Taylor coefficients at x are positive iff
    # x exceeds the largest root. The monic leading coefficient is positive.
    chain = tuple(derivatives(poly))

    def above(t):
        return all(eval_scaled(d, t*normal, TICKS) > 0 for d in chain)

    lo, hi = 0, TICKS
    assert not above(lo)  # All these blocks have trace zero.
    while not above(hi):
        hi *= 2
    while hi-lo > 1:
        mid = (lo+hi)//2
        if above(mid):
            hi = mid
        else:
            lo = mid
    return lo


def maximal_cliques(adj):
    """Increasing-label exhaustive search, with global maximality at leaves."""
    def extend(clique, later, common):
        if not later and not common:
            yield clique
        while later:
            bit = later & -later
            v = bit.bit_length()-1
            later ^= bit
            yield from extend(clique+(v,), later & adj[v], common & adj[v])

    full = (1 << len(adj))-1
    yield from extend((), full, full)


@cache
def ramanujan_rows(n):
    """Sum of the characters of exact order d at an exponent, for every d|n."""
    rows = {}
    for d in range(1, n+1):
        if n % d:
            continue
        proper = [row for h, row in rows.items() if d % h == 0]
        rows[d] = tuple(d*(x == 0) - sum(row[x % len(row)] for row in proper)
                        for x in range(d))
    return tuple(rows.values())


def check_weighted_spectrum(ratios, row, k, q, w, energy):
    """Accumulate every frequency exactly by Galois orbit; no roots are rounded."""
    n = len(row)
    v = [0]+[t*t-q for t in row[1:]]
    mass = centered = fourth = 0
    for chars in ramanujan_rows(n):
        d = len(chars)
        # |hat(1_K)|^2 is the transform of the quotient multiplicities.
        weight = sum(count*chars[a % d] for a, count in ratios.items())
        pair = sum(count*sum(raw*chars[(a+s) % d] for s, raw in enumerate(v))
                   for a, count in ratios.items())
        squared = sum(ca*cb*chars[(a+b) % d]
                      for a, ca in ratios.items() for b, cb in ratios.items())
        if d == 1:
            assert (weight, pair, squared) == (k*k, k*k*sum(v), k**4)
        assert weight >= 0 and squared >= 0
        assert max(0, abs(pair)-weight)**2 <= 4*q**3*weight**2
        mass += weight
        centered += pair
        fourth += squared
    assert mass == n*k and fourth == n*energy
    assert centered == n*(w-q*k*(k-1))


def measure(K, row, centered, n, q):
    """Product collisions give energy independently of quotient collisions."""
    k = len(K)
    ratios = Counter((y-x) % n for x in K for y in K)
    products = Counter((y+x) % n for x in K for y in K)
    energy = sum(f*f for f in products.values())
    assert ratios[0] == k and energy == sum(f*f for f in ratios.values())
    profile = Counter(row[(y-x) % n] for x in K for y in K if x != y)
    w = sum(f*t*t for t, f in profile.items())
    assert w == sum(f*row[a]**2 for a, f in ratios.items() if a)
    check_weighted_spectrum(ratios, row, k, q, w, energy)
    block = [[centered[(j-i) % n] for j in K] for i in K]
    assert all(v is not None for r in block for v in r)
    return w, energy, Fraction(sum(map(sum, block)), n*q*k), characteristic(block), profile


# Aggregate results advertised in the study; the search never reads its lists.
# q: maximal count, orbit count, Wmax, tick on W witness, globally best tick
CASES = {
    25: (15, 2, 432, 333333, 8333333),
    37: (60, 4, 472, 4204204, 6576501),
    41: (25, 2, 688, 5000000, 5000000),
    49: (34, 3, 3576, 6207482, 6207482),
    97: (1152, 25, 3376, 7237972, 7237972),
    125: (1364, 22, 3960, 2012903, 3184184),
}


def audit_field(field):
    q = field.q
    n = (q-1)//2
    group = field.cyclic_order()
    vertices = group[::2]
    squares = set(vertices)
    chi = lambda a: 0 if a == 0 else (1 if a in squares else -1)
    trace = point_counts(field)
    assert trace[0] == trace[1] == -1
    assert sum(t*t-q for t in trace[2:]) == -3
    assert all(t*t <= 4*q for t in trace[2:])
    masks = check_masks(q, group, trace, chi, field.sub)
    adj = [sum(1 << j for j, y in enumerate(vertices) if field.sub(x, y) in squares)
           for x in vertices]
    d = (q-5)//4
    assert all(neighbors.bit_count() == d for neighbors in adj)
    row = [trace[a] for a in vertices]
    centered = [None]*n
    centered[0] = 0
    for i, neighbors in enumerate(adj):
        for j in range(n):
            if neighbors & (1 << j):
                diff = (j-i) % n
                entry = n*(neighbors & adj[j]).bit_count()-d*d
                assert 8*entry == n*row[diff]-6*n-8
                assert centered[diff] in (None, entry)
                centered[diff] = entry
    print(f"q={q} raw square/edge={masks}")

    def witness(elements):
        K = tuple(vertices.index(a) for a in elements)
        w, energy, score, poly, profile = measure(K, row, centered, n, q)
        tick = top_tick(poly, n*q)
        print(f"  witness k={len(K)} W={w} E={energy} indicator/q={score} tick={tick}")
        return w, energy, score, poly, tick, profile

    if q == 853:
        w, e, score, _, tick, _ = witness([1, 56, 220, 221, 378, 419])
        assert (w, e, score, tick) == (28088, 106, Fraction(366, 60563), 1347578)
        return

    all_cliques = set(maximal_cliques(adj))
    unseen = all_cliques.copy()
    records = []
    while unseen:
        K = min(unseen)
        orbit = {tuple(sorted((v+i) % n for v in K)) for i in range(n)}
        assert orbit <= unseen
        unseen -= orbit
        records.append(measure(K, row, centered, n, q))
    max_w = max(r[0] for r in records)
    w_tick = max(top_tick(r[3], n*q) for r in records if r[0] == max_w)
    s_tick = max(top_tick(r[3], n*q) for r in records)
    leaders = [r for r in records if top_tick(r[3], n*q) == s_tick]
    aggregate = (len(all_cliques), len(records), max_w, w_tick, s_tick)
    assert aggregate == CASES[q]
    print(f"  labeled/orbits/Wmax/ticks={aggregate}; leader (W,E)={sorted(set((r[0],r[1]) for r in leaders))}")
    upper = {25: 25, 41: 41, 49: 73}.get(q)
    if q == 125:
        # All tied blocks contain this quadratic factor. Certify the other
        # roots lie below the *lower* tick, resolving ties inside the bin.
        factor = (1,-64,-45104)
        assert top_tick(factor, n*q) == s_tick
        for _, _, _, poly, _ in leaders:
            rest = list(poly)
            quotient = []
            for j in range(len(rest)-2):
                c = rest[j]
                quotient.append(c)
                for i, a in enumerate(factor):
                    rest[j+i] -= c*a
            assert not any(rest)
            assert all(eval_scaled(dpoly, s_tick*n*q, TICKS) > 0
                       for dpoly in derivatives(quotient))
    elif upper is None:
        # No bin ambiguity between distinct spectral polynomials at these maxima.
        assert len({r[3] for r in leaders}) == 1
    else:
        assert all(eval_scaled(dpoly, upper) >= 0 for r in records for dpoly in derivatives(r[3]))
        assert all(eval_scaled(r[3], upper) == 0 for r in leaders)
    if q == 37:
        w, e, s, poly, _, profile = witness([1, 10, 26])
        assert (w, e, s, profile) == (216, 27, Fraction(-28, 333), {-6: 6})
        assert eval_scaled(poly, 28) == 0 and all(eval_scaled(d, 28) >= 0 for d in derivatives(poly))
        assert all(r[4] == {-6: 4, 10: 2} for r in leaders)
        assert all(r[4] == {-6: 2, 10: 4} for r in records if r[0] == max_w)
    if q == 41:
        assert witness(vertices[::n//4])[1:3] == (64, Fraction(-43, 820))
    if q == 25:
        for w, _, _, poly, _ in records:
            if w == max_w:
                assert eval_scaled(poly, 1) == 0 and all(eval_scaled(d, 1) >= 0 for d in derivatives(poly))
    if q == 125:
        assert {(r[0],r[1]) for r in leaders} == {(3704,94),(3704,114),(3192,114)}
        assert any(r[1] == 78 and top_tick(r[3],n*q) == w_tick for r in records if r[0] == max_w)
    if field.p != q:
        p = field.p
        base = point_counts(Field(p))
        if q == p**3:
            assert all(trace[a] == base[a]**3-3*p*base[a] for a in range(2,p))
        else:
            assert all(trace[a] == 2*p-base[a]**2 for a in range(2,p))
            _, _, score, poly, _, _ = witness(range(1,p))
            assert score == {25: Fraction(-1,100), 49: Fraction(19,1176)}[q]
            if q == 49:
                roots = (73,19,25,25,-71,-71)
                assert all(eval_scaled(poly, x) == prod(x-z for z in roots) for x in range(7))
                audit_completion(vertices, witness, centered)


def audit_completion(vertices, witness, centered):
    w, _, _, block_poly, _, _ = witness(vertices[::6])
    assert w == 816 and eval_scaled(block_poly,73) == 0
    completion = centered.copy()
    for j, x in {2:-1, 3:-9, 5:-9, 9:23, 10:-1, 11:-9}.items():
        assert completion[j] is None and completion[-j] is None
        completion[j] = completion[-j] = x
    assert None not in completion
    assert all(sum(completion[(j-i) % 24]*(-1)**(j//6) for j in range(0,24,6))
               == 73*(-1)**(i//6) for i in range(0,24,6))
    poly = characteristic([[completion[(j-i) % 24] for j in range(24)] for i in range(24)])
    # Both sides are monic degree 24; exact interpolation tests the factorization.
    for t in range(25):
        assert eval_scaled(poly,73+t) == t**13*(t+216)*(t+192)**2*(t*t+288*t+16128)**4


def square_traces(r):
    """Independent direct sum over s+v sqrt(nu) for every smooth base parameter."""
    residues = {a*a % r for a in range(1,r)}
    nu = next(a for a in range(1,r) if a not in residues)
    mask = (1 << r)-1

    def rotate(bits, a):
        return ((bits << a) & mask) | (bits >> (r-a))

    # At v=0 there are r-3 positive terms and three zeros.
    tau = [0,0]+[r-3]*(r-2)
    for v in range(1,(r+1)//2):
        # Norm(s+v sqrt(nu)) never vanishes for v != 0.
        neg = sum(1 << s for s in range(r) if (s*s-nu*v*v) % r not in residues)
        pair = neg ^ rotate(neg,1)
        for a in range(2,r):
            bad = (pair ^ rotate(neg,a)).bit_count()
            tau[a] += 2*(r-2*bad)  # Equal contributions for v and -v.
    return tau


def audit_square(r):
    q = r*r
    base = point_counts(Field(r))
    tau = square_traces(r)
    for a in range(2,r):
        t = base[a]
        assert tau[a] == 2*r-t*t
        u2 = t*t-r
        u4 = t**4-3*r*t*t+r*r
        assert tau[a]**2 == 2*r*r+u4-r*u2
    k_limit = (isqrt(2*q-1)-1)//2
    assert k_limit*(k_limit+1) <= (q-1)//2 < (k_limit+1)*(k_limit+2)
    for k in (k_limit, r-1):
        counts = [sum(1 <= a*x % r <= k for x in range(1,k+1)) for a in range(1,r)]
        assert counts[0] == k and sum(counts) == k*k
        w = sum(f*t*t for f, t in zip(counts, tau[1:]))
        total = sum(f*t for f, t in zip(counts, tau[1:]))
        e = sum(f*f for f in counts)
        b = Fraction(3,4)+Fraction(2,q-1)
        indicator = (Fraction(total,8*k)-b*(k-1))/q
        assert e*(r-1) >= k**4
        assert (w-2*q*k*(k-1))**2 <= 64*r*q*q*k*k
        assert (total-r*k*(k-1))**2 <= 9*r**3*k*k
        if k == r-1:
            assert indicator == (Fraction(q+7,8)+Fraction(2,q-1)-Fraction(q+1,r+1))/q
        elif r in (5,7,1009,1019):
            expected = {
                5: (216,21,Fraction(-1,150)), 7: (1584,46,Fraction(1,56)),
                1009: (1037138427360,255046668,Fraction(448615417849,5124856861040)),
                1019: (1091447284672,264083630,Fraction(28341644653,323457758388)),
            }
            assert (w,e,indicator) == expected[r]
        print(f"r={r} k={k} W/q^2={Fraction(w,q*q)} E={e} indicator/q={indicator}")


if __name__ == "__main__":
    for case in (Field(37), Field(41), Field(97), Field(5,(-2,0)),
                 Field(7,(1,0)), Field(5,(1,1,0)), Field(853)):
        audit_field(case)
    for root in (5,7,13,19,101,103,1009,1019):
        audit_square(root)
    print("All exact checks passed.")
