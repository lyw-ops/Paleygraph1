"""Independent R212 replay. Requires python-flint. No project imports or float inputs."""

from bisect import bisect_left
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb, isqrt

from flint import fmpz_mat, fmpz_mod_poly_ctx, fq_default_ctx


class FieldData:
    """The sign of every difference, in the paper's numerical field labels."""

    def __init__(self, p, degree=1):
        self.q = q = p**degree
        if degree == 1:
            squares = {x*x % p for x in range(1, p)}
            sign = [0] + [1 if x in squares else -1 for x in range(1, p)]
            self.diff = [[sign[(x-y) % p] for y in range(q)] for x in range(q)]
            self.ratio = lambda y, x: y * pow(x, -1, p) % p
        else:
            if (p, degree) == (5, 3):
                field = fq_default_ctx(modulus=fmpz_mod_poly_ctx(p)([1, 1, 0, 1]))
            else:
                field = fq_default_ctx(p, degree)
            places = [p**i for i in range(degree)]
            elems = [field([a//w % p for w in places]) for a in range(q)]
            self.diff = [[0 if x == y else (1 if (x-y).is_square() else -1)
                          for y in elems] for x in elems]
            self.ratio = lambda y, x: sum(int(c)*w for c, w in
                                           zip((elems[y]/elems[x]).to_list(), places))
        self.squares = [x for x in range(1, q) if self.diff[x][0] == 1]
        self.nonsquares = [x for x in range(1, q) if self.diff[x][0] == -1]
        self.edge_mask = [x for x in self.squares if self.diff[1][x] == 1]
        assert len(self.edge_mask) == (q-5)//4

    def trace(self, a):
        return sum(row[0]*row[1]*row[a] for row in self.diff)


def bins(q, squared):
    """Keys are integer squared traces. Values count ordered distinct pairs."""
    sizes, weights = [0]*4, [0]*4
    tails = tuple(sum(m for s, m in squared.items() if s > j*q) for j in (1, 2, 3))
    for s, m in squared.items():
        assert 0 <= s <= 4*q
        i = bisect_left((q, 2*q, 3*q), s)
        sizes[i] += m
        weights[i] += m*s
    slack = q*(sum(sizes)+sum(tails)) - sum(weights)
    assert slack == sum((i+1)*q*d-w for i, (d, w) in enumerate(zip(sizes, weights)))
    assert sum(i*d for i, d in enumerate(sizes)) == sum(tails) and slack >= 0
    return tails, tuple(weights), slack


def top_tick(block, scale):
    """Sylvester test of strict positive definiteness, at rational grid points."""
    def above(t):
        shift = [[(t*scale if i == j else 0)-10**8*a
                  for j, a in enumerate(row)] for i, row in enumerate(block)]
        for h in range(1, len(block)+1):
            if fmpz_mat([row[:h] for row in shift[:h]]).det() <= 0:
                return False
        return True

    lo, hi = 0, 10**8
    assert not above(lo) and above(hi)
    while hi-lo > 1:
        mid = (hi+lo)//2
        if above(mid):
            hi = mid
        else:
            lo = mid
    return lo


def small_controls(p, degree=1, selections=(), census=None, square_root=False):
    f = FieldData(p, degree)
    q, n = f.q, len(f.squares)
    edge = set(f.edge_mask)
    trace = {a: f.trace(a) for a in edge}
    assert f.trace(1) == -1
    edge_total = sum(t*t > j*q for t in trace.values() for j in (1, 2, 3))
    assert all(t % 4 == 2 and t*t <= 4*q for t in trace.values())

    @cache
    def centered(x, y):
        # Independent block from nonsquare rows. Cross-check common neighbors.
        gram = sum(f.diff[z][x]*f.diff[z][y] for z in f.nonsquares)
        value = int(x == y)*(n*(q+7)+8) - 8*(n+1) - 2*n*gram
        if x == y:
            assert value == 0
        else:
            common = sum(f.diff[z][x] == f.diff[z][y] == 1 for z in f.squares)
            assert value == 8*(n*common-((q-5)//4)**2)
            assert value == n*trace[f.ratio(y, x)]-6*n-8
        return value

    @cache
    def measure(K):
        k = len(K)
        assert len(set(K)) == k and set(K) <= set(f.squares)
        mult = Counter(f.ratio(y, x) for x in K for y in K)
        assert mult[1] == k and set(mult)-{1} <= edge
        assert all(f.diff[x][y] == 1 for x in K for y in K if x != y)
        histogram = Counter()
        for a, count in mult.items():
            if a != 1:
                histogram[trace[a]**2] += count
        tails, weights, slack = bins(q, histogram)
        for cap in (1, 2):
            excess = sum(max(m-cap, 0) for a, m in mult.items() if a != 1)
            assert sum(tails) <= cap*edge_total + 3*excess
        block = [[centered(x, y) for y in K] for x in K]
        assert sum((block[i][j]+6*n+8)**2 for i in range(k) for j in range(k)
                   if i != j) == n*n*sum(weights)
        return (Fraction(sum(tails), k*(k-1)), top_tick(block, 8*n*q), tails,
                weights, sum(m*m for m in mult.values()), histogram[4*q], slack)

    if census is not None:
        # Grow every increasing clique, including those away from 1. Only at
        # scoring time restrict to rooted sets and check the incidence count.
        level = [(x,) for x in f.squares]
        upper = (isqrt(2*q-1)-1)//2
        records = []
        for k in range(2, upper+1):
            level = [K+(x,) for K in level for x in f.squares if x > K[-1]
                     and all(f.diff[x][y] == 1 for y in K)]
            if 400*k*k < 81*q:
                continue
            rooted = [K for K in level if 1 in K]
            assert len(rooted)*n == len(level)*k
            records.extend(measure(K) for K in rooted)
        max_tail = max(row[0] for row in records)
        max_tick = max(row[1] for row in records)
        shared = sum(row[:2] == (max_tail, max_tick) for row in records)
        assert (len(records), max_tail) == census
        if q in (37, 125):
            assert shared == 0
        print(f"q={q} rooted={len(records)} max H/D={max_tail} "
              f"max signed tick={max_tick} simultaneous leaders={shared}")

    if square_root:
        base_sign = [0] + [1 if pow(x, (p-1)//2, p) == 1 else -1 for x in range(1, p)]
        for a in range(2, p):
            downstairs = sum(base_sign[x]*base_sign[(x-1) % p]*base_sign[(x-a) % p]
                             for x in range(p))
            assert f.trace(a) == 2*p-downstairs**2
        # Test every shrunk subfield subset at this size, including nonintervals.
        k = (isqrt(2*q-1)-1)//2
        for K in combinations(range(1, p), k):
            endpoint = measure(K)[5]
            if p % 4 == 1:
                assert endpoint == 0
            else:
                assert endpoint >= max(0, 2*k-p+1)
        full = tuple(range(1, p))
        assert all(sum(f.diff[z][x] for x in full) == 0 for z in f.nonsquares)
        signed_sum = sum(centered(x, y) for x in full for y in full)
        h_star = Fraction(q+7, 8) + Fraction(1, n)
        assert Fraction(signed_sum, 8*n*len(full)) == h_star-Fraction(q+1, p+1)

    for K, expected in selections:
        ratio, tick, tails, weights, energy, endpoint, slack = measure(tuple(sorted(K)))
        assert (tails, sum(weights), energy, tick, endpoint) == expected
        print(f"q={q} K={K} tails={tails} bins={weights} W={sum(weights)} "
              f"H/D={ratio} slack={slack} E={energy} 4q={endpoint} top tick={tick}")
        if q in (229, 457):
            # Direct signed-witness test: enclose min ||Mv||^2/q over all unit
            # vectors of this support, using the top of I - M^t M/q.
            gram = fmpz_mat([[f.diff[z][x] for x in K] for z in f.nonsquares])
            gram = gram.transpose()*gram
            shift = [[q*int(i == j)-int(gram[i, j]) for j in range(len(K))]
                     for i in range(len(K))]
            upper = 10**8-top_tick(shift, q)
            print(f"q={q} smallest Gram eigenvalue/q in ({upper-1},{upper}]/1e8")


def base_traces(r):
    """Euler criterion extracts the degree r-1 coefficient of the cubic^((r-1)/2).

    Center its residue using Hasse and 4 sqrt(r) < r. This computes all
    ordinary character sums with their sign before passing to the extension.
    """
    assert r > 16
    h = (r-1)//2
    coefficients = [comb(h, i)**2 % r for i in range(h+1)]
    lifted = [0, 0]
    for a in range(2, r):
        value = 0
        for coeff in reversed(coefficients):
            value = (a*value + coeff) % r
        residue = -((-1)**h)*value % r
        trace = residue if residue <= h else residue-r
        assert trace*trace <= 4*r
        lifted.append(2*r-trace*trace)
    # Direct upstairs quadratic-character evaluation via the norm on three
    # parameters, independent of the Hasse polynomial and Frobenius squaring.
    signs = [0] + [1 if pow(x, h, r) == 1 else -1 for x in range(1, r)]
    d = signs.index(-1)
    for a in (2, 3, r-1):
        total = 0
        for v in range(r):
            row = [signs[(u*u-d*v*v) % r] for u in range(r)]
            total += sum(row[u]*row[u-1]*row[u-a] for u in range(r))
        assert lifted[a] == total
    return lifted


def certify_decimal(matrix, scale, printed, *, signed):
    """Prove rounding to nine decimals by integer vector inequalities.

    For the signed matrix prove its square entrywise nonnegative, then
    use a positive vector upper bound on the square and a signed Rayleigh
    lower bound on the original matrix. The absolute matrix is nonnegative.
    """
    assert matrix == matrix.transpose()
    positive = matrix*matrix if signed else matrix
    assert min(positive) >= 0
    k = matrix.nrows()
    v = fmpz_mat(k, 1, [1]*k)
    for _ in range(18):
        w = matrix*v
        assert min(w) > 0
        ceiling = max(w)
        v = fmpz_mat(k, 1, [x*10**18//ceiling for x in w])
    assert min(v) > 0
    Av = matrix*v
    low, high = (2*printed-1)*scale, (2*printed+1)*scale
    denom = 2*10**9
    assert denom*sum(x*y for x, y in zip(v, Av)) > low*sum(x*x for x in v)
    if signed:
        assert all(denom**2*y < high**2*x for x, y in zip(v, matrix*Av))
    else:
        assert all(denom*y < high*x for x, y in zip(v, Av))


def large_square(r, expected):
    q = r*r
    n = (q-1)//2
    k = (isqrt(2*q-1)-1)//2
    assert 2*k*(k+1) <= q-1 < 2*(k+1)*(k+2)
    trace = base_traces(r)
    labels = range(1, k+1)
    T = [[trace[(y*pow(x, -1, r)) % r] for y in labels] for x in labels]
    # trace[1] = 0 is solely the matrix diagonal convention.
    histogram = Counter(t*t for i, row in enumerate(T) for j, t in enumerate(row) if i != j)
    tails, weights, slack = bins(q, histogram)
    W = sum(weights)
    assert (tails, W, histogram[4*q]) == expected[:3]
    centered = fmpz_mat([[0 if i == j else n*t-6*n-8 for j, t in enumerate(row)]
                         for i, row in enumerate(T)])
    certify_decimal(centered, 8*n*q, expected[3], signed=True)
    absolute = fmpz_mat([[abs(t) for t in row] for row in T])
    certify_decimal(absolute, q, expected[4], signed=False)
    print(f"r={r} k={k} tails={tails} bins={weights} W={W} slack={slack} "
          f"4q={histogram[4*q]} certified rounding signed={expected[3]}/1e9 "
          f"absolute={expected[4]}/1e9")


if __name__ == "__main__":
    # These synthetic trace squares test both sides of every threshold.
    # They are integer inputs to binning only, with no field-realizability claim.
    q = 37
    assert bins(q, Counter([0, q, 2*q, 3*q, 4*q])) == (
        (3, 2, 1), (q, 2*q, 3*q, 4*q), q)
    for j in (1, 2, 3):
        assert sum(bins(q, Counter([j*q-1, j*q, j*q+1]))[0]) == 3*j-2
    selected = {
        37: [((1, 27, 26), ((4, 4, 0), 472, 19, 4204204, 0)),
             ((1, 4, 34), ((2, 2, 0), 344, 15, 6576501, 0))],
        97: [((1, 25, 36, 86, 89), ((8, 8, 0), 1616, 53, 3114261, 0))],
        125: [((1, 41, 20, 115, 36, 24), ((12, 12, 0), 3960, 78, 2012903, 0)),
              ((1, 41, 20, 115, 36, 110), ((12, 10, 0), 3704, 94, 3184184, 0))],
        229: [((1, 12, 15, 26, 147, 184, 193), ((22, 22, 0), 14952, 175, 3959341, 0))],
        457: [((1, 2, 8, 9, 58, 65, 116, 152, 262, 408), ((56, 24, 24), 55080, 278, 3006951, 0))],
        853: [((1, 56, 220, 221, 378, 419), ((8, 8, 4), 28088, 106, 1347578, 0))],
    }
    for p, census in [(13,(2,0)), (17,(3,0)), (29,(6,0)), (37,(10,Fraction(4,3))),
                      (41,(20,Fraction(2,3))), (61,(20,0)), (73,(40,Fraction(1,2))),
                      (97,(70,Fraction(4,5)))]:
        small_controls(p, selections=selected.get(p, ()), census=census)
    small_controls(5, 3, selected[125], census=(84,Fraction(4,5)))
    for p in (229, 457, 853):
        small_controls(p, selections=selected[p])
    small_controls(5, 2, [((1, 2, 3), ((6, 0, 0), 216, 21, 333333, 0))], square_root=True)
    small_controls(7, 2, [((1, 2, 3, 4), ((8, 8, 8), 1584, 46, 4534050, 8))], square_root=True)
    large_square(1009, ((322312,245384,191072),1037138427360,0,87571281,896056337))
    large_square(1019, ((334312,300728,175504),1091447284672,19900,87651830,905392648))
    print("All independent integer checks passed.")
