"""Exact R214 finite controls. Run with Python 3.8+ and assertions enabled."""
from fractions import Fraction
from itertools import combinations, product
from math import isqrt


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def quadratic_characters(p):
    values = [-1] * p
    values[0] = 0
    for t in range(1, p):
        values[t * t % p] = 1
    return values


def maximum_clique(neighbors):
    """Branch on vertices in reverse greedy-color order, with exact upper bounds."""
    best = []

    def visit(chosen, pool):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen.copy()

        # Each successive class is an independent set, so each prefix of
        # the order needs at most the indicated number of colors.
        order = []
        uncolored = pool
        color = 0
        while uncolored:
            color += 1
            available = uncolored
            while available:
                bit = available & -available
                vertex = bit.bit_length() - 1
                order.append((bit, vertex, color))
                uncolored ^= bit
                available &= ~bit & ~neighbors[vertex]

        for bit, vertex, bound in reversed(order):
            if len(chosen) + bound <= len(best):
                return
            chosen.append(vertex)
            visit(chosen, pool & neighbors[vertex])
            chosen.pop()
            pool ^= bit

    visit([], (1 << len(neighbors)) - 1)
    return sorted(v + 1 for v in best)


def prime_check(p):
    assert is_prime(p) and p % 4 == 1
    n = isqrt(p)
    assert 2 * n < p
    roots = range(1, n + 1)
    chi = quadratic_characters(p)
    squares = [t * t % p for t in roots]
    assert len(set(squares)) == n

    rows = []
    neighbors = []
    for i, t in enumerate(roots):
        row = [chi[(t - s) % p] * chi[(t + s) % p] for s in roots]
        assert row == [chi[(squares[i] - y) % p] for y in squares]
        assert row[i] == 0 and row.count(0) == 1
        neighbors.append(sum(1 << j for j, a in enumerate(row) if a == 1))
        rows.append(row)
    witness = maximum_clique(neighbors)
    captured = [squares[t - 1] for t in witness]
    assert all(chi[y] == 1 for y in captured)
    assert all(chi[(x - y) % p] == 1 for x, y in combinations(captured, 2))

    # A is real symmetric. The diagonal of A^2 is n-1.
    trace4 = n * (n - 1) ** 2
    for i, j in combinations(range(n), 2):
        dot = sum(a * b for a, b in zip(rows[i], rows[j]))
        trace4 += 2 * dot ** 2
    assert (len(witness) - 1) ** 4 <= trace4
    if n <= 21:
        # Direct sum over the entire box, including every diagonal stratum.
        from_box = sum(
            chi[((a - b) * (b - c) * (c - d) * (d - a)) % p]
            for a, b, c, d in product(squares, repeat=4)
        )
        assert from_box == trace4
    print(f"p={p} N={n} maximum={len(witness)} trace4={trace4} roots={witness}")

    if p == 457:
        old_roots = [1, 2, 5, 13, 14]
        old_clique = {1, 2, 8, 9, 58, 65, 116, 152, 262, 408}
        assert all(chi[(t*t - s*s) % p] == 1 for t, s in combinations(old_roots, 2))
        assert len(witness) == len(old_roots) == 5
        assert all(chi[x] == 1 for x in old_clique)
        assert all(chi[(x-y) % p] == 1 for x, y in combinations(old_clique, 2))
        hits = [
            (d, sorted(old_clique & {d*y % p for y in squares}))
            for d in range(1, p) if chi[d] == 1
        ]
        d, vertices = max(hits, key=lambda pair: len(pair[1]))
        assert len(vertices) == 4
        print(f"R213 comparator: fixed-clique maximum=4 d={d} vertices={vertices}")


def square_check(r):
    """Enumerate squares in the actual extension F_r[u]/(u^2-c)."""
    assert is_prime(r) and r % 2
    base_char = quadratic_characters(r)
    c = base_char.index(-1)
    squares = {
        ((a*a + c*b*b) % r, (2*a*b) % r) for a, b in product(range(r), repeat=2)
        if a or b
    }
    assert len(squares) == (r*r-1)//2
    clique = {(t, 0) for t in range(1, r)}
    assert clique <= squares
    assert all(((a-b) % r, 0) in squares for (a, _), (b, _) in combinations(clique, 2))
    roots = range(1, (r-1)//2 + 1)
    image = {(t*t % r, 0) for t in roots}
    assert len(image) == len(roots) and image <= clique
    for t, s in combinations(roots, 2):
        assert ((t-s) % r, 0) in squares and ((t+s) % r, 0) in squares
    m = len(image)
    trace4 = (m-1)**4 + (m-1)
    print(f"q={r*r} r={r} compatible roots={m} top={m-1} trace4={trace4}")


if __name__ == "__main__":
    assert __debug__
    trace_exponent = (4 - Fraction(5, 14)) / 2 + Fraction(9, 56)
    assert trace_exponent == 2 - Fraction(1, 56)
    assert trace_exponent / 4 == Fraction(1, 2) - Fraction(1, 224)
    for prime in (229, 457, 1009, 4093, 65537):
        prime_check(prime)
    for root_prime in (5, 7, 41, 43):
        square_check(root_prime)
