"""Exact finite controls and lower Riemann sums for the R217 paired hinge."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, isqrt


def min_abs(lo, hi):
    return max(0, lo, -hi)


def integral_lower_bounds(n):
    # x ranges over [a/n, (a+1)/n]. Each semicircle cell mass is >=
    # 7*floor(sqrt(4*n^2-max(a^2,(a+1)^2))) / (44*n^2), since pi < 22/7.
    cells = []
    for a in range(-2*n, 2*n):
        lo = min_abs(a, a+1)**2
        hi = max(a*a, (a+1)**2)
        cells.append((a, lo, hi, isqrt(4*n*n-hi)))
    prime = even = odd = 0
    for a, alo, ahi, wa in cells:
        for b, blo, bhi, wb in cells:
            w = wa*wb
            s = min_abs(a+b, a+b+2)
            plus = min_abs(4*n*n-ahi-bhi, 4*n*n-alo-blo)
            minus = min_abs(alo-bhi, ahi-blo)
            prime += w*max(0, 2*s*s-11*n*n)
            even += w*max(0, 2*plus*plus-11*n**4)
            odd += w*max(0, 2*minus*minus-11*n**4)
    mass = Fraction(49, (44*n*n)**2)
    return (mass*prime/(2*n*n), mass*even/(2*n**4), mass*odd/(2*n**4))


def character_and_trace(p):
    squares = {x*x % p for x in range(1, p)}
    chi = [0 if x == 0 else 1 if x in squares else -1 for x in range(p)]
    trace = [sum(chi[v]*chi[v-1]*chi[(v-t) % p] for v in range(p)) for t in range(p)]
    return chi, trace


def finite_case(r, extension, full=False):
    chi, base = character_and_trace(r)
    q = r*r if extension else r
    # Only smooth subfield parameters are used upstairs.
    traces = [2*r-v*v for v in base] if extension else base
    if extension:
        h = (r-1)//2 if full else (isqrt(2*q-1)-1)//4
        pool = sorted(range(2, (r+1)//2), key=lambda x: (-abs(traces[x]+traces[-x]), x))
        X = [1, *pool[:h-1]]
    else:
        X = [1, 8, 52 if r == 113 else 17]
    h = len(X)

    def char(z):
        z %= r
        return int(z != 0) if extension else chi[z]

    D = {s*x % r for s in (1, -1) for x in X}
    assert len(D) == 2*h and all(char(x) == 1 for x in D)
    assert all(char(x-y) == 1 for x, y in permutations(D, 2))
    assert (2*h*(2*h+1) <= (q-1)//2) == (not full)
    assert 16*h*h >= q
    counts = Counter()
    for x, y in permutations(X, 2):
        t = x*pow(y, -1, r) % r
        counts[min(t, r-t)] += 1
    assert sum(counts.values()) == h*(h-1)
    mask = [t for t in range(2, r-1) if all(char(v) == 1 for v in (t, 1-t, 1+t))]
    assert all(t in mask for t in counts)
    result = [Fraction(), Fraction()]
    for t in mask:
        matched = sum(x*pow(t, -1, r) % r in D for x in X)
        assert matched == counts[min(t, r-t)]
        squared = diagonal = cross = 0
        for x in X:
            terms = []
            for y in X:
                if y != x:
                    a, b = char(x-t*y), char(x+t*y)
                    terms.append(a+b+a*b)
            total = sum(terms)
            if x*pow(t, -1, r) % r in D:
                assert total == 3*h-5
            squared += total**2
            diagonal += sum(v*v for v in terms)
            # Independent cross-term expansion at prime orders.
            if not extension:
                cross += sum(a*b for a, b in permutations(terms, 2))
        if not extension:
            assert squared == diagonal+cross
        assert squared >= matched*(3*h-5)**2
        proxy = Fraction(squared, (3*h-5)**2)
        for i, sign in enumerate((1, -1)):
            u = Fraction((traces[t]+sign*traces[-t])**2, q)
            w = max(0, u-Fraction(11, 2))
            poly = Fraction(16, 3267)*u**3
            assert w <= poly
            actual = w*max(0, matched-20)
            assert actual <= poly*(proxy-min(20, proxy))
            result[i] += Fraction(actual, 2*q)
    print(q, 'full' if full else 'window', h, 'J+', result[0], 'J-', result[1])
    return result


if __name__ == '__main__':
    for r in (113, 137):
        assert finite_case(r, False) == [0, 0]
    expected_numerators = {
        (103, False): (7625360, 158103),
        (103, True): (41130490, 891126),
        (109, False): (8424884, 518763),
        (109, True): (45612785, 2519706),
    }
    for (r, full), nums in expected_numerators.items():
        assert finite_case(r, True, full) == [Fraction(v, r**4) for v in nums]
    cat = [comb(2*j, j)//(j+1) for j in range(7)]
    moments = [sum((-1)**i*comb(j, i)*cat[i]*cat[j-i] for i in range(j+1))
               for j in (2, 4, 6)]
    assert moments == [2, 12, 100]
    assert Fraction(16*70, 3267*48) == Fraction(70, 9801) < Fraction(3, 400)
    lower = integral_lower_bounds(128)
    floors = tuple(v*1000000//1 for v in lower)
    assert floors == (222421, 2324644, 327617)
    print('Lower integral bounds, floored per million:', *floors)
    assert min(lower[1:])/8 > Fraction(5, 16)-5*lower[0]/4
    print('All exact checks passed.')
