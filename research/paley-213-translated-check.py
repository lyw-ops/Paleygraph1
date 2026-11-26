"""Exact finite checks for R213. Run with python3 -B; standard library only."""

from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import gcd, isqrt


def is_prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p) + 1))


def collisions(p, start, length, height):
    """Compute the energy by ratio buckets and bound it by integer lines."""
    buckets = Counter()
    denoms = range(height, 2 * height)
    for u in denoms:
        inv = pow(u, -1, p)
        buckets.update(n * inv % p for n in range(start + 1, start + length + 1))
    energy = sum(count * count for count in buckets.values())
    line_bound = 0
    for u in denoms:
        for v in denoms:
            low, high = v - u * length, v * length - u
            residue = (u - v) * start
            lifts = (high - residue) // p - (low - 1 - residue) // p
            line_bound += lifts * (1 + (length - 1) * gcd(u, v) // max(u, v))
    assert height * length <= energy <= line_bound
    return energy, line_bound


def check_collisions():
    p, length, height = 257, 41, 5
    results = [collisions(p, a, length, height)[0] for a in range(p)]
    assert (min(results), max(results)) == (307, 369)
    print(f"p={p} H={height} L={length} all shifts: E={min(results)}..{max(results)}")
    weights = {1: 4, 2: -3, 4: 2, 5: -1, 8: 1, 10: 3, 16: -2}
    start = p - 20
    nu = Counter()
    for u in range(height, 2*height):
        inv = pow(u, -1, p)
        for n_lift in range(start + 1, start + length + 1):
            r = n_lift * inv % p
            for m, a_m in weights.items():
                for k, a_k in weights.items():
                    nu[r, u*m % p, u*k % p] += abs(a_m*a_k)
    assert sum(nu.values()) == height*length * sum(map(abs, weights.values()))**2
    second = sum(count**2 for count in nu.values())
    second_bound = results[start] * sum(w*w for w in weights.values())**2
    assert second <= second_bound
    print(f"weighted collisions: second moment={second} bound={second_bound}")
    p = 65537
    assert is_prime(p)
    n = isqrt(p)
    # V=p^(1/8), H=floor(N/(10V)). Use integer comparisons throughout.
    height = max(h for h in range(1, n) if (10*h)**8 * p <= n**8)
    vs = [v for v in range(1, n) if p <= v**8 < 2**8*p]
    length = n + (2*height - 1) * max(vs)
    for a in (0, (p-1)//2, p-n//2):
        start = a - (length-n)
        energy, bound = collisions(p, start, length, height)
        print(f"p={p} N={n} H={height} v={vs} A={a} L={length} E={energy} bound={bound}")
    odds = [u for u in range(height, 2*height) if u % 2]
    u, v = odds[0], odds[-1]
    n1, n2 = (p+u)//2, (p+v)//2
    assert v*n1 - u*n2 == p*((v-u)//2)
    print(f"old lift: u1,u2={u},{v} n1,n2={n1},{n2} quotient={(v-u)//2}")


def positive_definite(matrix):
    """Exact symmetric Schur complements, stopping at a nonpositive pivot."""
    work = [[Fraction(x) for x in row] for row in matrix]
    for j in range(len(work)):
        pivot = work[j][j]
        if pivot <= 0:
            return False
        for i in range(j + 1, len(work)):
            for k in range(i, len(work)):
                work[i][k] -= work[j][i] * work[j][k] / pivot
    return True


def singular_tick(rows, p):
    """Floor(10^8 ||rows||_op / p) from exact positive-definiteness tests."""
    columns = list(zip(*rows))
    size = len(columns)
    gram = [[sum(x*y for x, y in zip(c, d)) for d in columns] for c in columns]
    scale = 10**8

    def strict_upper(t):
        return positive_definite([[(p*t)**2 * (i == j) - scale**2 * gram[i][j]
                                   for j in range(size)] for i in range(size)])

    lo, hi = 0, scale
    while not strict_upper(hi):
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi)//2
        if strict_upper(mid):
            hi = mid
        else:
            lo = mid
    assert not strict_upper(lo) and strict_upper(hi)
    return lo


def check_blocks():
    p = 457
    clique = (1, 2, 8, 9, 58, 65, 116, 152, 262, 408)
    assert is_prime(p) and p % 4 == 1
    squares = {j*j % p for j in range(1, p)}
    chi = [0] + [1 if j in squares else -1 for j in range(1, p)]
    assert set(clique) <= squares and 2*len(clique)*(len(clique)+1) <= p-1
    assert all((x-y) % p in squares for x, y in combinations(clique, 2))
    n, degree = len(squares), (p-5)//4
    b = Fraction(3, 4) + Fraction(1, n)
    neighbors = {x: {z for z in squares if (z-x) % p in squares} for x in clique}
    assert all(len(s) == degree for s in neighbors.values())
    length = isqrt(p)
    anchored = [{d*t % p for t in range(1, length+1)} for d in range(1, p)]
    for a, d, target, wrap, expected in (
        (43, 50, (1, 8, 58, 65, 408), False, (32340, 24056796)),
        (450, 196, (1, 2, 65, 262), True, (25232, 22679505)),
    ):
        interval = {d*(a+t) % p for t in range(1, length+1)}
        assert (0 in interval) == wrap and len(interval) == length
        cols = tuple(sorted(set(clique) & (interval - {0})))
        assert cols == target and not any(set(cols) <= s for s in anchored)
        rows = []
        for x in clique:
            row = []
            for y in cols:
                ratio = y*pow(x, -1, p) % p
                raw = sum(chi[t]*chi[(t-1) % p]*chi[(t-ratio) % p] for t in range(p))
                trace = raw if x != y else 0
                if x == y:
                    assert raw == -1
                else:
                    centered = len(neighbors[x] & neighbors[y]) - Fraction(degree**2, n)
                    assert centered == Fraction(trace, 8) - b
                row.append(trace)
            rows.append(row)
        frob_sq = sum(x*x for row in rows for x in row)
        tick = singular_tick(rows, p)
        assert (frob_sq, tick) == expected
        print(f"p={p} a={a} d={d} U={cols} Frob^2={frob_sq} singular tick={tick}")


if __name__ == "__main__":
    check_collisions()
    check_blocks()
