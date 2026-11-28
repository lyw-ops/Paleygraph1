"""Exact independent R214 controls. Run with python-flint and assertions enabled."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import isqrt

from flint import fmpz, fmpz_mat, fq_default_ctx


def character_table(p):
    assert fmpz(p).is_prime()
    signs = [pow(x, (p - 1) // 2, p) for x in range(p)]
    assert set(signs) == {0, 1, p - 1}
    return tuple(-1 if x == p - 1 else x for x in signs)


def largest_cliques(signs):
    """Pivoted Bron–Kerbosch, pruning only by remaining vertex count.

    Count every maximum clique and keep one witness. A maximal extension
    must meet P outside the pivot's neighbors, or contain the pivot itself.
    X records previously explored vertices to prevent duplicate extensions.
    """
    neighbors = [sum(1 << j for j, entry in enumerate(row) if entry == 1)
                 for row in signs]
    best, number = (), 0

    def search(chosen, possible, excluded):
        nonlocal best, number
        if len(chosen) + possible.bit_count() < len(best):
            return
        if not possible:
            if not excluded:
                if len(chosen) > len(best):
                    best, number = chosen, 0
                number += 1
            return
        union = possible | excluded
        pivot = (union & -union).bit_length() - 1
        choices = possible & ~neighbors[pivot]
        while choices:
            bit = choices & -choices
            vertex = bit.bit_length() - 1
            search(chosen + (vertex,), possible & neighbors[vertex],
                   excluded & neighbors[vertex])
            possible ^= bit
            excluded |= bit
            choices ^= bit

    search((), (1 << len(signs)) - 1, 0)
    return sorted(i + 1 for i in best), number


def fourth_trace(matrix):
    square = matrix * matrix
    fourth = square * square
    return int(sum(fourth[i, i] for i in range(fourth.nrows())))


def top_ticks(matrix, scale=1000):
    """Bracket scale times the largest eigenvalue in [low, high)."""
    polynomial = (scale * matrix).charpoly()
    derivatives = []
    while polynomial.degree() > 0:
        derivatives.append(polynomial)
        polynomial = polynomial.derivative()
    # For a monic real-rooted P, all coefficients of P(t+X) are positive
    # exactly when t is strictly above the largest root.
    radius = scale * max(sum(abs(int(matrix[i, j])) for j in range(matrix.ncols()))
                         for i in range(matrix.nrows())) + 1
    low, high = -radius, radius
    while high - low > 1:
        mid = (high + low) // 2
        if all(derivative(mid) > 0 for derivative in derivatives):
            high = mid
        else:
            low = mid
    return low, high


def check_signed_deficit(p, chi, fixed):
    """Compare the entire scaled R208 identity using physical graph codegrees."""
    qrows = [z for z in range(1, p) if chi[z] == 1]
    n = len(qrows)
    degree = (p-5)//4
    columns = sorted(fixed)
    incidence = fmpz_mat([[int(chi[(z-x) % p] == 1) for x in columns] for z in qrows])
    common = incidence.transpose() * incidence
    m = fmpz_mat([[chi[(z-x) % p] for x in columns] for z in range(1, p) if chi[z] == -1])
    gram = m.transpose() * m
    # Multiply h*I - C = (1+1/n)J + M^t M/4 by 8n.
    for i in range(len(columns)):
        for j in range(len(columns)):
            if i == j:
                assert common[i, i] == degree
                lhs = n*(p+7) + 8
            else:
                lhs = -8*(n*common[i, j] - degree**2)
            assert lhs == 8*(n+1) + 2*n*gram[i, j]
    print("  R208 scaled matrix identity verified from graph codegrees and nonsquare rows")


def prime_control(p, reported_roots, reported_trace):
    chi = character_table(p)
    n = isqrt(p)
    roots = range(1, n + 1)
    images = [t * t % p for t in roots]
    assert p % 4 == 1 and 2 * n < p and len(set(images)) == n
    signs = [[chi[(x - y) % p] for y in images] for x in images]
    for i, t in enumerate(roots):
        assert chi[images[i]] == 1
        for j, s in enumerate(roots):
            entry = signs[i][j]
            assert (entry == 0) == (t == s)
            assert entry == signs[j][i] == chi[(t - s) % p] * chi[(t + s) % p]
    witness, count = largest_cliques(signs)
    for sample in [witness, reported_roots]:
        assert len(set(sample)) == len(witness) and set(sample) <= set(roots)
        assert all(signs[a-1][b-1] == 1 for a, b in combinations(sample, 2))
    matrix = fmpz_mat(signs)
    trace = fourth_trace(matrix)
    assert trace == reported_trace
    assert (len(witness) - 1) ** 4 <= trace
    print(f"prime {p}: N={n} maximum={len(witness)} maximizers={count} "
          f"roots={witness} vertices={[images[t-1] for t in witness]} trace4={trace}")
    if p in (229, 457):
        # Keep adjacent repetitions, opposite repetitions, and four distinct
        # labels as separate strata. Evaluate the integer form at the roots.
        strata = Counter()
        for a, b, c, d in product(roots, repeat=4):
            value = ((a*a-b*b)*(b*b-c*c)*(c*c-d*d)*(d*d-a*a)) % p
            adjacent = a == b or b == c or c == d or d == a
            label = "adjacent" if adjacent else "opposite" if a == c or b == d else "distinct"
            strata[label] += chi[value]
        assert strata["adjacent"] == 0
        assert strata["opposite"] == n * (n - 1) * (2*n - 3)
        assert sum(strata.values()) == trace
        print("  direct signed box:", dict(sorted(strata.items())))
    if p != 457:
        return

    print("  signed ticks at scale 1000:",
          "lambda_max", top_ticks(matrix), "minus lambda_min", top_ticks(-matrix))
    old = [1, 2, 5, 13, 14]
    assert len(witness) == len(old)
    assert all(signs[t-1][s-1] == 1 for t, s in combinations(old, 2))
    fixed = {1, 2, 8, 9, 58, 65, 116, 152, 262, 408}
    assert all(chi[x] == 1 for x in fixed)
    assert all(chi[(x-y) % p] == 1 for x, y in combinations(fixed, 2))
    # Count multipliers by solving x = d*y. Each physical intersection
    # element contributes once because nonzero image labels are distinct.
    hits = Counter(x * pow(y, -1, p) % p for x in fixed for y in images)
    assert all(chi[d] == 1 for d in hits)
    histogram = Counter(hits[d] for d in range(1, p) if chi[d] == 1)
    optimum = max(histogram)
    winners = sorted(d for d in hits if hits[d] == optimum)
    assert sum(histogram.values()) == (p-1)//2 and 158 in winners
    captured = sorted(fixed & {158*y % p for y in images})
    assert captured == [2, 8, 58, 262] and len(captured) == optimum
    print(f"  fixed clique: histogram={dict(sorted(histogram.items()))} "
          f"best d={winners} vertices at 158={captured}")
    check_signed_deficit(p, chi, fixed)


def square_control(r):
    """Use an independent extension-field implementation and Euler's criterion."""
    assert r % 2 and fmpz(r).is_prime()
    field = fq_default_ctx(r, 2, "z")
    half = (r*r - 1)//2
    plus, minus = field(1), field(-1)

    def sign(x):
        if x == field(0):
            return 0
        value = x ** half
        assert value == plus or value == minus
        return 1 if value == plus else -1

    subfield = [field(i) for i in range(1, r)]
    assert all(sign(x) == 1 for x in subfield)
    assert all(sign(x-y) == 1 for x, y in combinations(subfield, 2))
    # Both a truncated C and a C beyond the antipodal cut.
    for c in (Fraction(1, 3), Fraction(1)):
        m = min(int(c*r), (r-1)//2)
        reps = subfield[:m]
        image = [x*x for x in reps]
        assert all(y in subfield for y in image) and len(set(image)) == m
        entries = [[sign(x-y) for y in image] for x in image]
        for i, t in enumerate(reps):
            for j, s in enumerate(reps):
                assert entries[i][j] == int(i != j) == sign(t-s)*sign(t+s)
        matrix = fmpz_mat(entries)
        trace = fourth_trace(matrix)
        assert trace == (m-1)**4 + m-1
        assert top_ticks(matrix, 1) == (m-1, m)
        print(f"square {r}^2: base_sign(-1)={(-1)**((r-1)//2)} C={c} "
              f"occupied={m} top={m-1} trace4={trace}")


def power_controls():
    """Check the audit-added cycle extension at actual collisions and a wrapped shift."""
    p = 229
    chi = character_table(p)
    for start in (1, p-7):
        roots = [(start+t) % p for t in range(isqrt(p))]
        for e in (1, 2, 3, 4, 6):
            pos = [pow(t, e, p) for t in roots]
            signed = [[chi[(x-y) % p] for y in pos] for x in pos]
            # Leave the zero root out of reciprocal powers.
            ix = [i for i, x in enumerate(roots) if x]
            inv = [pow(pos[i], -1, p) for i in ix]
            for i, x in zip(ix, inv):
                for j, y in zip(ix, inv):
                    assert chi[(x-y) % p] == chi[pos[i]]*signed[i][j]*chi[pos[j]]
            if e == 6 and start == 1:
                assert len(set(pos)) < len(pos)
                print(f"power collision: p={p} e={e} roots={len(roots)} "
                      f"distinct images={len(set(pos))}")
            if e in (3, 4):
                trace = fourth_trace(fmpz_mat(signed))
                direct = sum(chi[((a-b)*(b-c)*(c-d)*(d-a)) % p]
                             for a, b, c, d in product(pos, repeat=4))
                assert trace == direct


if __name__ == "__main__":
    assert __debug__
    for prime, reported, trace in [
        (229, [7, 8, 10, 12, 15], 5534),
        (457, [5, 13, 14, 15, 19], 15604),
        (1009, [7, 11, 13, 14, 22, 26, 28], 54766),
        (4093, [8, 29, 31, 34, 39, 48, 58, 62], 461710),
        (65537, [28, 31, 34, 39, 50, 86, 163, 208, 245, 251, 255], 34367424),
    ]:
        prime_control(prime, reported, trace)
    for root_prime in (5, 7, 41, 43):
        square_control(root_prime)
    power_controls()
