"""Independent R213 arithmetic replay. Run with Python 3 and python-flint."""

from collections import Counter
from itertools import combinations, product
from math import comb, isqrt

from flint import fmpz_mat


SCALE = 10**8


def collision_counts(p, center, length, denominators, weights=None):
    """Fix the two denominators and the first numerator; count lifts of the second."""
    weights = weights or {}
    count = weighted = 0
    for first, second in product(denominators, repeat=2):
        ratio = second * pow(first, -1, p) % p
        pairs = 0
        for n in range(center + 1, center + length + 1):
            residue = ratio * n % p
            pairs += (center + length - residue) // p - (center - residue) // p
        count += pairs
        # The two row labels match independently; use the inverse denominator ratio.
        matching = sum(abs(value * weights.get(m * pow(ratio, -1, p) % p, 0))
                       for m, value in weights.items())
        weighted += pairs * matching**2
    return count, weighted


def check_collisions():
    p = 257
    denominators = range(5, 10)
    energies = [collision_counts(p, a, 41, denominators)[0] for a in range(p)]
    assert (min(energies), max(energies)) == (307, 369)
    weights = {1: 4, 2: -3, 4: 2, 5: -1, 8: 1, 10: 3, 16: -2}
    energy, second = collision_counts(p, p-20, 41, denominators, weights)
    bound = energy * sum(a*a for a in weights.values())**2
    assert (energy, second, bound) == (359, 397468, 695024)
    print(f"257: energy range {min(energies)}..{max(energies)}, "
          f"wrapping energy {energy}, weighted moment {second} <= {bound}")

    p = 65537
    n = isqrt(p)
    height = 0
    while (10*(height+1))**8 * p <= n**8:
        height += 1
    shifts = [v for v in range(1, n+1) if p <= v**8 < 256*p]
    denominators = range(height, 2*height)
    smallest_shift = min(denominators) * min(shifts)
    largest_shift = max(denominators) * max(shifts)
    length = n + largest_shift
    energies = []
    tight_energies = []
    for center in (0, (p-1)//2, p-n//2):
        start = center - largest_shift
        energy, _ = collision_counts(p, start, length, denominators)
        energies.append(energy)
        tight, _ = collision_counts(p, start, length-smallest_shift, denominators)
        tight_energies.append(tight)
        # For each pair of shifts the endpoint mask recovers exactly N integers.
        for u, v in product(denominators, shifts):
            shifted_back = [x + u*v for x in range(start+1, start+length+1)
                            if center < x+u*v <= center+n]
            assert shifted_back == list(range(center+1, center+n+1))
    assert (height, shifts, length, energies) == (6, [5, 6, 7, 8], 344, [3524, 2402, 3522])
    u, v = 7, 11
    x, y = (p+u)//2, (p+v)//2
    assert (2*x-u, 2*y-v, v*x-u*y) == (p, p, 2*p)
    print(f"65537: denominators {denominators}, shifts {shifts}, "
          f"length {length}, energies {energies}, old quotient {(v*x-u*y)//p}")
    print(f"65537: tight common hull length {length-smallest_shift}, energies {tight_energies}")


def eigen_tick(integer_matrix, denominator, square_root=False):
    """Bracket the largest eigenvalue of a real symmetric integer matrix.

    The spectrum is divided by denominator (after sqrt, for a Gram matrix).
    For a real-rooted monic P, x exceeds its largest root iff all coefficients
    of P(x+X) are strictly positive. Equality at the lower tick is allowed.
    """
    m = fmpz_mat(integer_matrix)
    assert m == m.transpose()
    power = 2 if square_root else 1
    polynomial = [int(c) for c in (m * SCALE**power).charpoly()]

    def above(t):
        x = (denominator*t)**power
        return all(sum(comb(i, j) * polynomial[i] * x**(i-j)
                       for i in range(j, len(polynomial))) > 0
                   for j in range(len(polynomial)))

    lo, hi = 0, SCALE
    assert not above(lo)
    while not above(hi):
        hi *= 2
    while hi-lo > 1:
        mid = (hi+lo)//2
        if above(mid):
            hi = mid
        else:
            lo = mid
    assert not above(lo) and above(lo+1)
    return lo


def block_statistics(block, q):
    cols = list(zip(*block))
    gram = [[sum(x*y for x, y in zip(a, b)) for a in cols] for b in cols]
    return sum(gram[i][i] for i in range(len(cols))), eigen_tick(gram, q, True)


def prime_control():
    p = 457
    assert all(p % j for j in range(2, isqrt(p)+1)) and p % 4 == 1
    k = (1, 2, 8, 9, 58, 65, 116, 152, 262, 408)
    squares = {x*x % p for x in range(1, p)}
    def chi(x):
        x %= p
        return 0 if x == 0 else 1 if x in squares else -1
    assert len(set(k)) == len(k) and set(k) <= squares
    assert 2*len(k)*(len(k)+1) <= p-1
    assert all(chi(x-y) == 1 for x, y in combinations(k, 2))
    # Count affine points on every fiber at once by solving for its parameter.
    # The two omitted abscissas each give the unique ordinate 0 on every fiber.
    fibers = Counter()
    for x in range(2, p):
        inv = pow(x*(x-1), -1, p)
        fibers.update((x-y*y*inv) % p for y in range(p))
    traces = [fibers[z]+2-p for z in range(p)]
    assert traces[1] == -1
    nonsquares = set(range(1, p)) - squares
    n = isqrt(p)
    def preimages(vertices, slope, center):
        inv = pow(slope, -1, p)
        return tuple(x for x in vertices if 1 <= (x*inv-center) % p <= n)
    test_center, test_slope = 82, 5
    physical = preimages(k, test_slope, test_center)
    roots = [(x*pow(test_slope,-1,p)-test_center) % p for x in physical]
    assert physical == (8,58) and chi(test_slope) == -1
    assert sum(chi(t-s) for t,s in product(roots, repeat=2)) == -len(roots)*(len(roots)-1)
    print(f"457: nonsquare slope {test_slope}, center {test_center}, representatives {roots}")
    for center, slope, expected, wrap, reference in [
        (43, 50, (1,8,58,65,408), False, (32340,24056796)),
        (450, 196, (1,2,65,262), True, (25232,22679505)),
    ]:
        cols = preimages(k, slope, center)
        assert cols == expected
        assert (1 <= (-center) % p <= n) == wrap
        assert all(preimages(cols, d, 0) != cols for d in range(1, p))
        block = []
        for x in k:
            row = []
            for y in cols:
                raw = traces[y*pow(x, -1, p) % p]
                if x != y:
                    restricted = sum(chi(z-x)*chi(z-y) for z in nonsquares)
                    assert raw == -2 - 2*restricted
                row.append(raw if x != y else 0)
            block.append(row)
        value = block_statistics(block, p)
        assert value == reference
        print(f"457: center {center}, slope {slope}, U={cols}, "
              f"Frobenius squared {value[0]}, rectangular tick {value[1]}")

    # Small illustration of the next test: exact all-positive principal set
    # on the roots, and maximum intersection with this particular K.
    roots = list(range(1, n+1))
    def largest(remaining):
        if not remaining:
            return ()
        x, rest = remaining[0], remaining[1:]
        yes = (x,) + largest([s for s in rest if chi(x*x-s*s) == 1])
        return max(yes, largest(rest), key=len)
    subset = largest(roots)
    captured = max(len(set(k) & {d*t*t % p for t in roots}) for d in squares)
    print(f"457: quadratic image, maximum compatible root set {len(subset)} "
          f"(example {subset}), maximum captured from the given K {captured}")


def extension_control(p, modulus, selections):
    """Construct the square set by squaring polynomials modulo a monic modulus."""
    degree = len(modulus)-1
    q = p**degree
    # Every quadratic or cubic used here is irreducible iff it has no base-field root.
    assert degree in (2, 3) and modulus[-1] == 1
    assert all(sum(c*x**i for i, c in enumerate(modulus)) % p for x in range(p))
    digits = [tuple(x//p**i % p for i in range(degree)) for x in range(q)]
    def encode(poly):
        return sum((a % p)*p**i for i, a in enumerate(poly))
    squares = set()
    for a in digits[1:]:
        coeff = [0]*(2*degree-1)
        for i, j in product(range(degree), repeat=2):
            coeff[i+j] += a[i]*a[j]
        for j in range(len(coeff)-1, degree-1, -1):
            lead = coeff[j]
            for h, c in enumerate(modulus):
                coeff[j-degree+h] -= lead*c
        squares.add(encode(coeff[:degree]))
    n = (q-1)//2
    assert len(squares) == n and 0 not in squares
    signs = [0]+[1 if x in squares else -1 for x in range(1,q)]
    diff = [[signs[encode([c-d for c,d in zip(a,b)])] for b in digits] for a in digits]
    for vertices, expected in selections:
        assert set(vertices) <= squares and all(diff[x][y] == 1 for x,y in combinations(vertices,2))
        # Physical cubic sum, without forming a quotient or using Frobenius squaring.
        raw = [[sum(signs[z]*diff[z][x]*diff[z][y] for z in range(q))
                for y in vertices] for x in vertices]
        assert all(raw[i][i] == -1 for i in range(len(vertices)))
        block = [[0 if i == j else t for j,t in enumerate(row)] for i,row in enumerate(raw)]
        frob, rect = block_statistics(block, q)
        centered = [[0 if i == j else n*t-6*n-8 for j,t in enumerate(row)]
                    for i,row in enumerate(block)]
        top = eigen_tick(centered, 8*n*q)
        assert (frob, top) == expected
        print(f"{q}: K={vertices}, Frobenius squared {frob}, "
              f"centered tick {top}, signed singular tick {rect}")


if __name__ == "__main__":
    check_collisions()
    prime_control()
    extension_control(5, [-2,0,1], [((1,2,3), (216,333333))])
    extension_control(7, [-3,0,1], [((1,2,3,4), (1584,4534050))])
    extension_control(5, [1,1,0,1], [
        ((1,41,20,115,36,24), (3960,2012903)),
        ((1,41,20,115,36,110), (3704,3184184)),
    ])
    print("All independent checks passed.")
