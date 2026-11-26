#!/usr/bin/env python3
"""Exact independent controls for the bounded-coset rectangular argument."""

from collections import Counter
from itertools import combinations
from math import comb, isqrt


def field(p, g):
    assert p % 8 == 5 and all(p % d for d in range(2, isqrt(p) + 1))
    n = p - 1
    prime_factors = []
    r = n
    for d in range(2, isqrt(n) + 1):
        if r % d == 0:
            prime_factors.append(d)
            while r % d == 0:
                r //= d
    if r > 1:
        prime_factors.append(r)
    gen = next(a for a in range(2, p)
               if all(pow(a, n // q, p) != 1 for q in prime_factors))
    powers = [pow(gen, j, p) for j in range(n)]
    assert len(set(powers)) == n and n % (2 * g) == 0
    N = n // g
    Q = set(powers[::2])
    G = powers[::N]
    quotient = {x: j % N for j, x in enumerate(powers)}
    assert set(G) <= Q and len(G) == g
    assert (p - 1) in Q and 2 not in Q
    return powers, Q, G, quotient


def standard_parameters(p, g, h, d=None):
    N, u, M = (p - 1) // g, h * g, h * h * g
    d = 4 * h - 1 if d is None else d
    start = max(N - M, 0) + d + 1
    stop = start + h + d - 1
    return N, u, M, d, start, stop


def rank_pivots(rows, p):
    """Return indices of an independent collection of original rows."""
    pivots = {}
    chosen = []
    for i, row in enumerate(rows):
        work = [a % p for a in row]
        for j in range(len(work)):
            a = work[j]
            if not a:
                continue
            if j in pivots:
                work = [(x - a * y) % p for x, y in zip(work, pivots[j])]
            else:
                pivots[j] = [x * pow(a, -1, p) % p for x in work]
                chosen.append(i)
                break
    return chosen


def det(rows, p):
    """Square determinant with elimination not shared with rank_pivots."""
    a = [r[:] for r in rows]
    n = len(a)
    ans = 1
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j] % p), None)
        if pivot is None:
            return 0
        if j != pivot:
            ans = -ans
            a[j], a[pivot] = a[pivot], a[j]
        ans = ans * a[j][j] % p
        inv = pow(a[j][j], -1, p)
        for i in range(j + 1, n):
            k = a[i][j] * inv % p
            for col in range(j + 1, n):
                a[i][col] = (a[i][col] - k * a[j][col]) % p
    return ans % p


def matrix(A, d, start, stop):
    return [[A[i - j] for j in range(d + 1)] for i in range(start, stop + 1)]


def at_zero(letters, u, stop, p):
    # The integer binomial series independently gives the coefficients of
    # (1-yW)^(-u); combine once per distinct y by convolution.
    A = [1] + [0] * stop
    binomials = [comb(u + j - 1, j) % p for j in range(stop + 1)]
    for y in letters:
        B = [b * pow(y, j, p) % p for j, b in enumerate(binomials)]
        A = [sum(A[i - j] * B[j] for j in range(i + 1)) % p
             for i in range(stop + 1)]
    return A


def singular_controls():
    for p, g, h, d, target in (
        (397, 6, 3, 12, (1, 34, 362)),
        (397, 6, 3, 11, None),
        (941, 10, 3, 11, (1, 428, 557)),
    ):
        N, u, M, d, start, stop = standard_parameters(p, g, h, d)
        powers, Q, G, _ = field(p, g)
        square_letters = sorted({pow(a, g, p) for a in powers[::2]})
        assert len(square_letters) == N // 2 and square_letters[0] == 1
        assert d < M and M + start - 1 < p and stop < N
        cases, singular = 0, []
        witness = None
        for other in combinations(square_letters[1:], h - 1):
            letters = (1,) + other
            rows = matrix(at_zero(letters, u, stop, p), d, start, stop)
            chosen = rank_pivots(rows, p)
            assert len(chosen) == d + 1
            first = det(rows[:d + 1], p)
            assert bool(first) == (chosen == list(range(d + 1)))
            if not first:
                singular.append(letters)
                minor = det([rows[k] for k in chosen], p)
                assert minor
                if letters == target or witness is None:
                    witness = (letters, chosen, minor)
            cases += 1
        assert cases == comb(N // 2 - 1, h - 1)
        if target is not None:
            assert target in singular and witness[0] == target
            reps = [next(a for a in powers if pow(a, g, p) == root) for root in target]
            U = {a * b % p for a in reps for b in G}
            assert len(U) == u and not antipodal(U, Q, p)
        print("rank p,g,h,d:", p, g, h, d, "cases/singular first:",
              cases, len(singular), "witness (letters, rows, minor):", witness)


def quotient_letters(reps, G, c, p):
    return [pow(a + c * b * v, len(G), p) for a in reps for b in reps for v in G]


def diffcount(U, p):
    return Counter((x - y) % p for x in U for y in U)


def antipodal(U, Q, p):
    r = diffcount(U, p)
    return ({z: k for z, k in r.items() if z and z not in Q}
            == {2 * x % p: 1 for x in U})


def product_linear(values, stop, p):
    """Coefficients of the product of 1-yW, truncated to degree stop."""
    A = [1] + [0] * stop
    for step, y in enumerate(values, 1):
        for j in range(min(step, stop), 0, -1):
            A[j] = (A[j] - y * A[j - 1]) % p
    return A


def invert_scalar(P, stop, p):
    assert P[0] == 1
    A = [1]
    for i in range(1, stop + 1):
        A.append(-sum(P[j] * A[i - j] for j in range(1, i + 1)) % p)
    return A


def duplicate_identity(values, N, start, stop, p):
    freq = Counter(values)
    dups = [x for x, m in freq.items() for _ in range(m - 1)]
    alphabet = {x for x in range(1, p) if pow(x, N, p) == 1}
    absent = alphabet - freq.keys()
    assert len(alphabet) == N and set(freq) <= alphabet
    assert len(absent) == N - len(values) + len(dups) < start <= stop < N
    P = product_linear(values, stop, p)
    E = product_linear(dups, len(dups), p)
    D = product_linear(absent, stop, p)
    A = invert_scalar(P, stop, p)
    B = [sum(E[j] * A[i - j] for j in range(min(i, len(dups)) + 1)) % p
         for i in range(stop + 1)]
    assert B == D and not any(B[start:])
    return A


def actual_control():
    p, g, h = 853, 6, 2
    powers, Q, G, q = field(p, g)
    N, u, M, d, start, stop = standard_parameters(p, g, h)
    # Independently enumerate the square cosets containing the second
    # representative of a normalized candidate, checking actual stabilizers.
    candidates = set()
    for b in powers[2:N:2]:
        U = set(G) | {b * a % p for a in G}
        assert len(U) == u
        if antipodal(U, Q, p):
            assert {k for k in U if {k * x % p for x in U} == U} == set(G)
            candidates.add(q[b])
    reps = (1, 56)
    assert q[reps[1]] in candidates
    U = {a * b % p for a in reps for b in G}
    K = sorted(x for x in U if x < p - x)
    assert {p - x for x in K}.isdisjoint(K) and set(K) | {p - x for x in K} == U
    for A in (K, [x * x % p for x in K]):
        assert all((x - y) % p in Q for x, y in combinations(A, 2))
    r = diffcount(U, p)
    assert antipodal(U, Q, p) and sum(r[z] for z in Q) == u * (u - 2)
    es = Counter()
    pairs = 0
    tests = 0
    for c in powers[1:N:2]:
        exact = Counter((x + c * y) % p for x in U for y in U)
        assert 0 not in exact
        by_orbit = {}
        for z, n in exact.items():
            prev = by_orbit.setdefault(q[z], n)
            assert prev == n
        assert len(exact) == g * len(by_orbit)
        values = quotient_letters(reps, G, c, p)
        freq = Counter(values)
        assert freq == {pow(powers[k], g, p): n for k, n in by_orbit.items()}
        assert sum(by_orbit.values()) == sum(freq.values()) == M
        pair_count = sum(m * (m - 1) // 2 for m in by_orbit.values())
        inv = pow(c, -1, p)
        diff_convolution = sum(r[2 * c * x % p] + r[2 * inv * x % p] for x in U)
        assert diff_convolution == 2 * g * pair_count
        assert sum(m * (m - 1) for m in exact.values()) == diff_convolution
        e = M - len(freq)
        assert e <= pair_count
        if e <= d:
            A = duplicate_identity(values, N, start, stop, p)
            assert len(rank_pivots(matrix(A, d, start, stop), p)) <= d
            tests += 1
        es[e] += 1
        pairs += pair_count
    assert sum(es.values()) == N // 2 == tests == 71
    assert sum(e * n for e, n in es.items()) == pairs == h * (M - 2 * h) == 40
    print("actual p,g,h:", p, g, h, "K:", K,
          "normalized second cosets:", len(candidates), "good checked:", tests,
          "excess histogram:", sorted(es.items()), "total pairs:", pairs)


def add_product(out, a, b, scale, p):
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + scale * x * y) % p


def inverse_parameter_polys(reps, G, stop, p):
    # Work in the actual polynomial ring F_p[c,W], then descend to T=c^g.
    g = len(G)
    P = [[1]] + [[0] * (g * j + 1) for j in range(1, stop + 1)]
    count = 0
    for a in reps:
        for b in reps:
            for x in G:
                linpower = [comb(g, j) * pow(a, g-j, p) * pow(b*x, j, p) % p
                            for j in range(g + 1)]
                count += 1
                for j in range(min(count, stop), 0, -1):
                    add_product(P[j], P[j-1], linpower, -1, p)
    assert all(not coeff for row in P for i, coeff in enumerate(row) if i % g)
    P = [row[::g] for row in P]
    A = [[1]]
    for j in range(1, stop + 1):
        row = [0] * (j + 1)
        for k in range(1, j + 1):
            add_product(row, P[k], A[j-k], -1, p)
        A.append(row)
    return A


def eval_poly(A, t, p):
    y = 0
    for coefficient in reversed(A):
        y = (y * t + coefficient) % p
    return y


def exact_degree(values, p):
    """Table at every t in F_p; forward differences give a degree < p."""
    degree, k = -1, 0
    while values and any(values):
        if values[0]:
            degree = k
        values = [(b - a) % p for a, b in zip(values, values[1:])]
        k += 1
    return degree


def signed_window(p, g):
    h = 2
    powers, Q, G, _ = field(p, g)
    N, u, M, d, start, stop = standard_parameters(p, g, h)
    reps = (1, powers[2] if g % 2 == 0 else p - 1)
    U = {a * b % p for a in reps for b in G}
    assert len(U) == u and {p - x for x in U} == U
    assert not antipodal(U, Q, p)
    assert min(N, M) >= 10 * h and stop < N and M + start - 1 < p
    C = inverse_parameter_polys(reps, G, stop, p)
    rows = matrix([c[0] for c in C], d, start, stop)
    assert [c[0] for c in C] == at_zero([pow(a, g, p) for a in reps], u, stop, p)
    chosen = rank_pivots(rows, p)
    assert len(chosen) == d + 1
    evals = []
    for t in range(p):
        A = [eval_poly(c, t, p) for c in C]
        evals.append(det([[A[start + i - j] for j in range(d+1)] for i in chosen], p))
    bound = (d + 1) * start + sum(chosen) - d * (d + 1) // 2
    assert bound < p
    degree = exact_degree(evals, p)
    assert evals[0] and 0 <= evals.count(0) <= degree <= bound
    good = 0
    for c in powers[1:N:2]:
        t = pow(c, g, p)
        A = [eval_poly(a, t, p) for a in C]
        values = quotient_letters(reps, G, c, p)
        assert A == invert_scalar(product_linear(values, stop, p), stop, p)
        if M - len(set(values)) <= d:
            assert duplicate_identity(values, N, start, stop, p) == A and evals[t] == 0
            good += 1
    # At the maximum admitted excess, concentrate all extra copies on a
    # single letter so that repeat pairs and duplicate excess differ.
    alphabet = sorted({pow(x, g, p) for x in powers})
    assert len(alphabet) == N and 1 <= M-d <= N
    artificial = alphabet[:M-d] + [alphabet[0]] * d
    A = duplicate_identity(artificial, N, start, stop, p)
    assert len(rank_pivots(matrix(A, d, start, stop), p)) <= d
    assert M-len(set(artificial)) == d < comb(d+1, 2)
    print("nonclique sign p,g,h,N-M:", p, g, h, N-M, "window:", (start, stop),
          "degree/bound/roots:", degree, bound, evals.count(0), "nonsquare good:", good,
          "synthetic excess:", d)


if __name__ == "__main__":
    actual_control()
    singular_controls()
    signed_window(157, 6)
    signed_window(197, 7)
    signed_window(757, 14)
