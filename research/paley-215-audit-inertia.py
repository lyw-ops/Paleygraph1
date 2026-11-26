"""Independent R215 controls. Run with Python 3.12, using only the standard library."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt

SCALE = 10**6


class CharacterRows:
    """Represent field elements by (real, imaginary), and test characters by norms."""

    def __init__(self, r, quadratic=False):
        self.r = r
        residues = [pow(t, (r - 1) // 2, r) for t in range(r)]
        self.symbol = [v if v < 2 else -1 for v in residues]
        self.d = self.symbol.index(-1)
        self.q = r**2 if quadratic else r
        self.points = list(product(range(r), range(r) if quadratic else (0,)))
        self.squares = [x for x in self.points if self.sign(x) == 1]
        self.nonsquares = [x for x in self.points if self.sign(x) == -1]
        self.n = (self.q - 1) // 2
        assert len(self.nonsquares) == len(self.squares) == self.n
        self.columns = {}

    def sign(self, z):
        x, y = z
        norm = x*x - self.d*y*y if self.q != self.r else x
        return self.symbol[norm % self.r]

    def difference(self, z, x):
        return self.sign((z[0] - x[0], z[1] - x[1]))

    def times(self, x, y):
        a, b = x
        c, e = y
        return ((a*c + self.d*b*e) % self.r, (a*e + b*c) % self.r)

    def local(self, labels):
        return (len(set(labels)) == len(labels) and
                all(self.sign(x) == 1 for x in labels) and
                all(self.difference(x, y) == 1 for x, y in combinations(labels, 2)))

    def gram(self, labels):
        for x in labels:
            assert self.sign(x) == 1
            if x not in self.columns:
                column = [self.difference(z, x) for z in self.nonsquares]
                assert all(s in (-1, 1) for s in column)
                self.columns[x] = sum(1 << i for i, s in enumerate(column) if s == 1)
        bits = [self.columns[x] for x in labels]
        return [[self.n - 2*(a ^ b).bit_count() for b in bits] for a in bits]

    def verify_identities(self, labels, gram, a):
        assert self.local(labels) and self.sign(a) == 1 and a != (1, 0)
        moved = [self.times(a, x) for x in labels]
        assert self.gram(moved) == gram
        for z in self.nonsquares:
            az = self.times(a, z)
            assert self.sign(az) == -1
            assert all(self.difference(az, y) == self.difference(z, x)
                       for x, y in zip(labels, moved))
        n, q = self.n, self.q
        degree = (q - 5)//4
        hstar = Fraction(q + 7, 8) + Fraction(1, n)
        neighbors = [{z for z in self.squares if self.difference(z, x) == 1}
                     for x in labels]
        assert all(len(block) == degree for block in neighbors)
        for i, x in enumerate(labels):
            for j, y in enumerate(labels):
                diagonal = i == j
                if not diagonal:
                    signs = [self.difference(z, x)*self.difference(z, y) for z in self.points]
                    cubic = sum(self.sign(z)*s for z, s in zip(self.points, signs))
                    assert sum(signs) == -1 and 2*gram[i][j] == -2-cubic
                    assert cubic*cubic <= 4*q
                codegree = len(neighbors[i] & neighbors[j])
                centered = (codegree - Fraction(degree**2, n)) if not diagonal else 0
                assert hstar*diagonal - centered == 1 + Fraction(1, n) + Fraction(gram[i][j], 4)


def negative_count(gram, scale, cut):
    """Inertia of scale*G - cut*I by integer congruences and positive rescaling."""
    A = [[scale*x - cut*(i == j) for j, x in enumerate(row)] for i, row in enumerate(gram)]
    count = 0
    while A:
        row = A[0]
        if row[0] == 0:
            j = next((j for j, x in enumerate(row) if x), None)
            if j is None:
                A = [r[1:] for r in A[1:]]
                continue
            # e_0 -> e_0 + t e_j. At least one of t=1, -1 gives a nonzero pivot.
            t = 1 if 2*row[j] + A[j][j] else -1
            row[0] = 2*t*row[j] + A[j][j]
            for i in range(1, len(A)):
                row[i] += t*A[j][i]
                A[i][0] = row[i]
        pivot = row[0]
        count += pivot < 0
        sign = 1 if pivot > 0 else -1
        # The trailing block is |pivot| times its Schur complement.
        A = [[sign*(pivot*A[i][j] - row[i]*row[j]) for j in range(1, len(A))]
             for i in range(1, len(A))]
        factor = gcd(*(x for r in A for x in r))
        if factor > 1:
            A = [[x//factor for x in r] for r in A]
    return count


def check_ticks(gram, q, *ticks):
    for index, tick in enumerate(ticks, 1):
        assert negative_count(gram, SCALE, q*tick) < index
        assert negative_count(gram, SCALE, q*(tick + 1)) >= index


def base(numbers):
    return [(x, 0) for x in numbers]


def prime_controls():
    # At 5 the size cutoff gives k<=1; at 13 the mission permits one directed pair.
    assert 1*2 <= 2 < 2*3
    field = CharacterRows(13)
    K = base([1, 4])
    assert field.local(K) and len(set(K) & {field.times((4,0), x) for x in K}) == 1
    G = field.gram(K)
    field.verify_identities(K, G, (4,0))
    assert max(len(set(K) & {field.times(a,x) for x in K}) for a in field.squares if a != (1,0)) == 1
    print("prime 13, one directed pair; Gram", G)
    cases = [
        (61, [1, 15, 16, 57], 15, 3, (393442, 524590), (360655, 524590)),
        (73, [1, 3, 9, 70], 72, 2, (438356, 438356), (328767, 392962)),
        (229, [1, 12, 15, 26, 147, 184, 193], 173, 5, (342163, 366549), (313129, 340012)),
        (457, [1, 2, 8, 9, 58, 65, 116, 152, 262, 408], 51, 3,
         (357471, 390597), (329103, 347469)),
    ]
    for p, labels, a, m, ticks, union_ticks in cases:
        field = CharacterRows(p)
        K = base(labels)
        G = field.gram(K)
        field.verify_identities(K, G, (a, 0))
        k = len(K)
        assert 400*k*k >= 81*p and k*(k+1) <= field.n
        ratios = Counter(y*pow(x, -1, p) % p for x in labels for y in labels if x != y)
        assert ratios[a] == max(ratios.values()) == m
        S = sorted(set(labels) | {a*x % p for x in labels})
        assert len(S) == 2*k-m
        check_ticks(G, p, *ticks)
        check_ticks(field.gram(base(S)), p, *union_ticks)
        if p in (61, 229):
            chains = []
            for x in sorted(set(labels) - {a*y % p for y in labels}):
                chain = []
                while x in labels:
                    chain.append(x)
                    x = a*x % p
                chains.append(chain)
            assert chains == ([[16, 57, 1, 15]] if p == 61 else [[26, 147, 12, 15], [193, 184, 1]])
            assert not field.local(base([x*x % p for x in labels]))
        if p == 73:
            u = [1, -1, 1, 1]
            assert G == [[32*(i == j) + 4*x*y for j, y in enumerate(u)] for i, x in enumerate(u)]
            assert set(labels) & {-x % p for x in labels} == {3, 70}
        print("prime", p, "m", m, "ticks", ticks, union_ticks)
    field = CharacterRows(73)
    K = base([1, 2, 72, 71])
    G = field.gram(K)
    field.verify_identities(K, G, (72, 0))
    for sign, expect in [(1, [[32, -8], [-8, 32]]), (-1, [[40, 0], [0, 40]])]:
        assert [[G[i][j] + sign*G[i][j+2] for j in range(2)] for i in range(2)] == expect
    print("prime 73 two-cycle spectra (24,40), (40,40)")


def rooted_census():
    cases = [(17,1,470588), (29,6,344827), (37,4,282594), (41,8,269651),
             (53,20,261579), (61,20,393442), (73,40,328767), (89,0,None), (97,20,351995)]
    for p, expected, floor in cases:
        field = CharacterRows(p)
        candidates = [x for x, _ in field.squares if field.symbol[(x-1) % p] == 1]
        count = 0
        below_next = False
        for k in range(2, isqrt(field.n) + 1):
            if k*(k+1) > field.n or 400*k*k < 81*p:
                continue
            for others in combinations(candidates, k-1):
                labels = [1, *others]
                K = base(labels)
                if not field.local(K):
                    continue
                quotients = Counter(y*pow(x, -1, p) % p for x in labels for y in labels if x != y)
                m = max(quotients.values())
                if m < 2 or 2*m < k:
                    continue
                count += 1
                assert floor is not None
                G = field.gram(K)
                assert negative_count(G, SCALE, p*floor) == 0
                below_next |= negative_count(G, SCALE, p*(floor+1)) > 0
        assert count == expected and below_next == bool(expected)
        print("rooted census", p, count, floor)


def separation(field, k, G, expected):
    n = field.n
    B = [[n*(i == j) - G[i][j] for j in range(k)] for i in range(k)]
    lengths = [sum(x*x for x in row) for row in B]
    raw = sum(lengths)
    saving = Fraction(0)
    pairs = [(x-1, field.r-x-1) for x in range(1, k+1) if x < field.r-x <= k]
    for i, j in pairs:
        determinant = lengths[i]*lengths[j] - sum(x*y for x,y in zip(B[i],B[j]))**2
        assert determinant >= 0
        if lengths[i] + lengths[j]:
            saving += Fraction(determinant, lengths[i] + lengths[j])
    budget = raw - saving
    assert budget < n*n < raw
    ticks = (len(pairs), raw*SCALE//(n*n), budget*SCALE//(n*n))
    assert ticks == expected
    check_ticks(G, field.q, 150884 if field.r == 61 else 145417)
    print("squared-order budget", field.q, ticks)


def completion_at_49(field):
    """Check the R208 upper certificate in cyclic coordinates reconstructed from the field."""
    values = {2: -1, 3: -9, 5: -9, 9: 23, 10: -1, 11: -9}
    n = field.n
    for generator in field.squares:
        powers = [(1, 0)]
        for _ in range(1, n):
            powers.append(field.times(powers[-1], generator))
        if len(set(powers)) != n:
            continue
        edges = {j for j in range(1, n) if field.difference(powers[0], powers[j]) == 1}
        if set(range(1, n//2 + 1)) - edges != set(values):
            continue
        row = [0]*n
        for j in range(1, n):
            if j in edges:
                neighbors = {(i+j) % n for i in edges}
                row[j] = n*len(edges & neighbors) - len(edges)**2
            else:
                row[j] = values[min(j, n-j)]
        assert row[1:] == row[:0:-1]
        slack = [[73*(i == j) - row[(i-j) % n] for j in range(n)] for i in range(n)]
        assert negative_count(slack, 1, 0) == 0
        print("order 49 full completion, exact PSD upper bound", Fraction(73, n*field.q))
        return
    raise AssertionError("No compatible generator for the order 49 certificate")


def square_controls():
    cases = [(3,444444), (5,160000), (7,135496), (13,181054), (19,173883),
             (29,152497), (31,154221), (41,153520), (43,151880)]
    for r, tick in cases:
        field = CharacterRows(r, True)
        full = base(range(1, r))
        assert field.local(full)
        for z in field.nonsquares:
            assert sum(field.difference(z, x) for x in full) == 0
        k = max(i for i in range(1, r) if i*(i+1) <= field.n)
        K = full[:k]
        G = field.gram(K)
        check_ticks(G, field.q, tick)
        if r in (3, 5, 7):
            field.verify_identities(K, G, (r-1, 0))
        if r == 3:
            assert k == 1 and field.gram(full) == [[4,-4],[-4,4]]
        if r in (29, 31):
            half = base(sorted({x*x % r for x in range(1, r)}))
            a = half[1]
            assert a != (1, 0) and {field.times(a,x) for x in half} == set(half)
            check_ticks(field.gram(half), field.q, 199762 if r == 29 else 299687)
        if r == 7:
            a = (0, 3)  # encoded as 21 in the study
            orbit = [(1,0), a, (6,0), (0,4)]
            assert [field.times(a,x) for x in orbit] == orbit[1:] + orbit[:1]
            G4 = field.gram(orbit)
            field.verify_identities(orbit, G4, a)
            alt = (1, -1, 1, -1)
            assert [sum(x*y for x,y in zip(row,alt)) for row in G4] == [16*x for x in alt]
            assert negative_count(G4, 1, 16) == 0
            hstar = Fraction(field.q+7, 8) + Fraction(1, field.n)
            assert (hstar - Fraction(16,4))/field.q == Fraction(73,1176)
            print("order-four Gram first row", G4[0], "exact minimum 16, score 73/1176")
            completion_at_49(field)
        print("square", r, "trimmed size and tick", k, tick, "full indicator null")
    for r, expected in [(61, (12,1031712,901730)), (71, (14,1025991,894941))]:
        field = CharacterRows(r, True)
        k = max(i for i in range(1, r) if i*(i+1) <= field.n)
        K = base(range(1, k+1))
        assert field.local(K)
        separation(field, k, field.gram(K), expected)


if __name__ == "__main__":
    assert negative_count([[0,1],[1,0]], 1, 0) == 1
    assert negative_count([[0,0],[0,-1]], 1, 0) == 1
    prime_controls()
    rooted_census()
    square_controls()
    print("All independent exact checks passed.")
