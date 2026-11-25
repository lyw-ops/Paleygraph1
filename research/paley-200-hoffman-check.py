"""Exact finite complement of the analytic R200 cutoff and prime-power controls."""

from collections import Counter, defaultdict
from pathlib import Path
from runpy import run_path

FIELD = run_path(str(Path(__file__).with_name("paley-194-nsuniv-field.py")))
is_prime = FIELD["is_prime"]
prime_divisors = FIELD["prime_divisors"]
CUTOFF = 157**2


def binomial_fiber_bound(p):
    """All equal eigenvalues have equal reduction in this embedding over p."""
    n = (p - 1) // 2
    inverses = [0, 1]
    last = 1
    counts = Counter()
    for j in range(1, n):
        if j > 1:
            inverses.append(-((p // j) * inverses[p % j]) % p)
        last = -last * (n - j + 1) * inverses[j] % p
        counts[last] += 1
    return max(counts.values())


def finite_rank(matrix, ell):
    if not matrix:
        return 0
    r = 0
    for col in range(len(matrix[0])):
        pivot = next((i for i in range(r, len(matrix)) if matrix[i][col]), None)
        if pivot is None:
            continue
        matrix[r], matrix[pivot] = matrix[pivot], matrix[r]
        inverse = pow(matrix[r][col], -1, ell)
        for i in range(r + 1, len(matrix)):
            scale = matrix[i][col] * inverse % ell
            if scale:
                matrix[i] = [(x - scale * y) % ell for x, y in zip(matrix[i], matrix[r])]
        r += 1
    return r


def split_root(n):
    ell = n + 1
    while not is_prime(ell):
        ell += n
    factors = prime_divisors(n)
    z = next(x for x in range(2, ell) if pow(x, n, ell) == 1
             and all(pow(x, n // d, ell) != 1 for d in factors))
    return ell, z


def rank_control(p, exponent=1):
    """Split CM characters by exact reductions and check every possible fiber."""
    q = p**exponent
    n = (q - 1) // 2
    s, _ = FIELD["sign_a"](p, exponent)
    if exponent > 1:
        s2, _ = FIELD["sign_b"](p, exponent)
        assert FIELD["find_multiplier"](s, s2) is not None
    minus = [j for j, v in enumerate(s) if v == -1]
    assert len(minus) == n // 2
    assert set(minus) == {(-j) % n for j in minus}
    ell, z = split_root(n)
    powers = [pow(z, j, ell) for j in range(n)]
    fibers = defaultdict(list)
    for a in range(1, n):
        b = sum(powers[a * j % n] for j in minus) % ell
        fibers[b].append(a)
    defects = []
    for fiber in fibers.values():
        cols = [0, *fiber]
        matrix = [[powers[j * a % n] for a in cols] for j in minus]
        rank = finite_rank(matrix, ell)
        if rank != len(cols):
            defects.append((fiber, rank))
    print(f"q={q} ell={ell} root={z} fiber_sizes={dict(sorted(Counter(map(len,fibers.values())).items()))}"
          f" rank_exceptions={defects}")
    return defects


def main():
    dominated = 0
    remaining = []
    for p in range(5, CUTOFF + 1, 4):
        if is_prime(p):
            b = binomial_fiber_bound(p)
            if (2 * b + 1) ** 2 < p:
                dominated += 1
            else:
                remaining.append(p)
    print(f"4k+1 primes through {CUTOFF}: {dominated} pass diagonal dominance;"
          f" remaining {remaining}")
    assert dominated == 1347
    assert remaining == [5, 13, 17, 29, 37, 61, 73, 149, 157]
    for p in remaining:
        defects = rank_control(p)
        if p == 5:
            assert defects == [([1], 1)]
        else:
            assert not defects
    for p in (5, 7):
        defects = rank_control(p, 2)
        n = (p**2 - 1) // 2
        subfield_frequencies = set(range(p - 1, n, p - 1))
        assert any(subfield_frequencies <= set(cols) for cols, _ in defects)
    assert not rank_control(5, 3)


if __name__ == "__main__":
    main()
