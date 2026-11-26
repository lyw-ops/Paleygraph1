#!/usr/bin/env python3
"""Independent R210 finite-field referee replay. Run with assertions enabled."""

from collections import Counter
from itertools import combinations
from math import comb, isqrt


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p) + 1))


def squares(p):
    assert prime(p) and p % 8 == 5
    return {x * x % p for x in range(1, p)}


def subgroup(p, g):
    group = {x for x in range(1, p) if pow(x, g, p) == 1}
    assert len(group) == g and group <= squares(p)
    return group


def clique(vertices, Q, p):
    return all((x - y) % p in Q for x, y in combinations(vertices, 2))


def stabilizer(U, p):
    return {a for a in range(1, p) if all(a * x % p in U for x in U)}


def linear_factors(letters, p):
    poly = [1]
    for y in letters:
        poly = [(a - y * b) % p for a, b in zip(poly + [0], [0] + poly)]
    return poly


def geometric_series(letters, last, p):
    coeff = [1] + [0] * last
    for y in letters:
        # Ascending indices divide the previous series by 1-yW.
        for j in range(1, last + 1):
            coeff[j] = (coeff[j] + y * coeff[j - 1]) % p
    return coeff


def check_kernel(letters, N, S, last, d, p):
    freq = Counter(letters)
    assert 0 not in freq and all(pow(y, N, p) == 1 for y in freq)
    extras = [y for y, count in freq.items() for _ in range(count - 1)]
    missing = [y for y in range(1, p) if pow(y, N, p) == 1 and y not in freq]
    E = linear_factors(extras, p)
    D = linear_factors(missing, p)
    assert len(extras) <= d and len(D) - 1 == N - len(letters) + len(extras) < S
    assert last < N and E[0] == 1
    A = geometric_series(letters, last, p)
    product = [sum(E[j] * A[k-j] for j in range(min(k + 1, len(E)))) % p
               for k in range(last + 1)]
    assert product == D + [0] * (last + 1 - len(D))
    return A


def edge_trace_control(K, Q, p):
    n, valency = (p - 1) // 2, (p - 5) // 4
    chi = [0] + [1 if x in Q else -1 for x in range(1, p)]
    ratios = Counter(y * pow(x, -1, p) % p for x in K for y in K if x != y)
    trace = {a: sum(chi[t] * chi[(t-1) % p] * chi[(t-a) % p] for t in range(p))
             for a in ratios}
    direct_second = 0
    for x, y in combinations(K, 2):
        codegree = sum((t-x) % p in Q and (t-y) % p in Q for t in Q)
        scaled = 8 * (n * codegree - valency**2) + 6 * n + 8
        a = y * pow(x, -1, p) % p
        assert scaled == n * trace[a] and trace[a]**2 <= 4 * p
        direct_second += 2 * (scaled // n)**2
    assert direct_second == sum(count * trace[a]**2 for a, count in ratios.items())
    return direct_second


def proper_subgroup_control(U, Q, slopes, p):
    # Repartition the same genuine doubled set into four orbits. The smaller
    # subgroup has odd order and does not contain the antipodal multiplier.
    G = subgroup(p, 3)
    assert G < stabilizer(U, p) and p-1 not in G
    reps = sorted({min(a*x % p for a in G) for x in U})
    assert len(reps) == 4 and {a*r % p for a in G for r in reps} == U
    by_t = {pow(c, 3, p): c for c in range(1, p) if c not in Q}
    hist, pair_sum = Counter(), 0
    for c in by_t.values():
        letters = [pow(r+c*s*a, 3, p) for r in reps for s in reps for a in G]
        freq = Counter(letters)
        excess = len(letters) - len(freq)
        pairs = sum(comb(n, 2) for n in freq.values())
        assert excess <= pairs and 3*pairs == slopes[c]
        if excess <= 15:
            check_kernel(letters, 284, 252, 270, 15, p)
        hist[excess] += 1
        pair_sum += pairs
    assert len(by_t) == 142 and pair_sum == 4*(48-8) == 160
    print(f"853 proper subgroup g=3, h=4, excess={sorted(hist.items())}, pair sum={pair_sum}")


def actual_two_cosets():
    p, g = 853, 6
    G, Q = subgroup(p, g), squares(p)
    cosets = {tuple(sorted(x * a % p for a in G)) for x in Q - G}
    assert len(cosets) == 70
    valid = []
    for coset in sorted(cosets):
        U = G.union(coset)
        K = sorted(x for x in U if x < p - x)
        if not (clique(K, Q, p) and clique([x*x % p for x in K], Q, p)):
            continue
        assert len(K) == 6 and U == set(K) | {p-x for x in K}
        assert stabilizer(U, p) == G
        valid.append((coset[0], K))
        diff = Counter((x-y) % p for x in U for y in U)
        nonsquares = set(range(1, p)) - Q
        assert {z: diff[z] for z in nonsquares if diff[z]} == {2*x % p: 1 for x in U}
        # Each unordered pair of distinct grid points has at most one finite
        # slope c for which their respective x+cy values collide.
        grid = [(x, y) for x in U for y in U]
        slopes = Counter((a-x) * pow(y-b, -1, p) % p
                         for (x, y), (a, b) in combinations(grid, 2) if y != b)
        profiles = {}
        fiber = Counter()
        for c in nonsquares:
            freq = Counter((x+c*y) % p for x, y in grid)
            assert 0 not in freq
            t = pow(c, g, p)
            counts = Counter(pow(z, g, p) for z in freq.elements())
            assert all(n % g == 0 for n in counts.values())
            quotient = Counter({y: n // g for y, n in counts.items()})
            assert all(freq[z] == quotient[pow(z, g, p)] for z in freq)
            reps = (1, coset[0])
            letters = [pow(r + c*s*a, g, p) for r in reps for s in reps for a in G]
            assert Counter(letters) == quotient
            collisions = sum(comb(n, 2) for n in quotient.values())
            assert slopes[c] == g * collisions
            inv = pow(c, -1, p)
            assert 2 * slopes[c] == sum(diff[2*x*c % p] + diff[2*x*inv % p] for x in U)
            if t not in profiles:
                check_kernel(letters, 142, 126, 134, 7, p)
                profiles[t] = (quotient, collisions)
            assert profiles[t] == (quotient, collisions)
            fiber[t] += 1
        hist = Counter(24 - len(profile) for profile, _ in profiles.values())
        assert len(fiber) == 71 and set(fiber.values()) == {g}
        assert hist == {0: 43, 1: 16, 2: 12}
        assert sum(pairs for _, pairs in profiles.values()) == 40
        print(f"853 second coset min={coset[0]}, K={K}, excess={sorted(hist.items())}, "
              f"pair sum=40, trace second moment={edge_trace_control(K, Q, p)}")
        if coset[0] == 56:
            proper_subgroup_control(U, Q, slopes, p)
    assert len(valid) == 2 and (56, [1, 56, 220, 221, 378, 419]) in valid


def determinant(rows, p):
    """Integer Bareiss determinant, reduced modulo p only at the end."""
    mat = [row[:] for row in rows]
    n, sign, previous = len(mat), 1, 1
    for k in range(n - 1):
        if mat[k][k] == 0:
            swap = next((r for r in range(k+1, n) if mat[r][k]), None)
            if swap is None:
                return 0
            mat[swap], mat[k] = mat[k], mat[swap]
            sign = -sign
        pivot = mat[k][k]
        for r in range(k+1, n):
            for c in range(k+1, n):
                mat[r][c] = (mat[r][c]*pivot - mat[r][k]*mat[k][c]) // previous
        previous = pivot
    return sign * mat[-1][-1] % p


def rank_scan(p, g, d, expected_cases, expected_failures, target=None):
    Q = squares(p)
    N, h, u = (p-1)//g, 3, 3*g
    S = max(0, N-h*u) + d + 1
    last = S+h+d-1
    roots = sorted({pow(x, g, p) for x in Q} - {1})
    assert last < N and h*u + S-1 < p
    failures, cases = [], 0
    for pair in combinations(roots, 2):
        letters = (1, *pair)
        B = linear_factors(letters, p)
        # The first-order equation B A' + u B' A = 0 is a short recurrence.
        A = [1]
        for k in range(1, last + 1):
            total = sum((k+(u-1)*i)*B[i]*A[k-i] for i in range(1, min(h, k)+1))
            A.append(-total * pow(k, -1, p) % p)
        rows = [[A[k-j] for j in range(d+1)] for k in range(S, last+1)]
        cases += 1
        if determinant(rows[:d+1], p):
            continue
        failures.append(letters)
        assert any(determinant([rows[i] for i in subset], p)
                   for subset in combinations(range(len(rows)), d+1))
        if target is not None and target[0] == letters:
            _, indices, residue = target
            assert determinant([rows[i] for i in indices], p) == residue
            U = {x for x in Q if pow(x, g, p) in letters}
            assert any((x-y) % p not in Q and (x+y) % p for x, y in combinations(U, 2))
    assert cases == expected_cases and len(failures) == expected_failures
    if target is not None:
        assert target[0] in failures
    print(f"{p} cutoff={d}, full rank={cases}/{cases}, singular leading tuples={failures}")


def audit_small_primes(limit):
    # Vertices are antipodal pairs. Their compatibility is independent of
    # the orientation chosen within each pair. Recursion visits every clique.
    presentations = Counter()
    for p in range(5, limit+1, 8):
        if not prime(p):
            continue
        Q = squares(p)
        vertices = sorted(x for x in Q if x < p-x)
        later = {x: {y for y in vertices if y > x and (x-y) % p in Q and (x+y) % p in Q}
                 for x in vertices}

        def visit(K, choices):
            for x in choices:
                support = K + [x]
                U = set(support) | {p-y for y in support}
                u = len(U)
                sym = len(stabilizer(U, p))
                for g in range(1, sym+1):
                    if sym % g:
                        continue
                    h, N = u//g, (p-1)//g
                    M = h*u
                    assert (u-3)**2 <= p and (M-N)*g <= 6*h*g-8
                    if g == 1:
                        branch = "g=1"
                        assert u == h
                    elif min(M, N) < 10*h:
                        branch = "small window"
                        assert (M >= 10*h or u < 10) and (N >= 10*h or u < 16)
                    else:
                        branch = "main"
                        assert 2*N-M+2*h <= 16*h*(max(0, N-M)+5*h-1)
                    if u > 80*h:
                        assert (16*h-1)*max(0, u-5)**2 <= (16*h-2)*(p-1)
                    presentations[branch] += 1
                visit(support, choices & later[x])

        visit([], set(vertices))
    assert presentations["g=1"] and presentations["small window"]
    print(f"admissible doubled sets, all subgroup presentations, p<={limit}: {dict(presentations)}")


def eval_at(coeff, x, p):
    value = 0
    for a in reversed(coeff):
        value = (value*x+a) % p
    return value


def full_field_degree(values, p):
    # Coefficients of the Lagrange basis 1-(X-t)^(p-1), in descending order.
    weights = values[:]
    for j in range(p-1, 0, -1):
        if sum(weights) % p:
            return j
        weights = [t*w % p for t, w in enumerate(weights)]
    return 0 if values[0] else -1


def degree_and_root_control(p, g, second, expected):
    Q, G = squares(p), subgroup(p, g)
    reps = (1, second)
    U = G | {a*second % p for a in G}
    assert len(U) == 2*g and U <= Q and all(p-x in U for x in U)
    assert any((x-y) % p not in Q and (x+y) % p for x, y in combinations(U, 2))
    d, N, M = 7, (p-1)//g, 4*g
    S = max(N-M, 0)+d+1
    last = S+d+1
    # Sum (r+csa)^(gk) over the subgroup. Only powers c^(g*j)
    # survive. Newton's identities then recover the inverse series.
    R = [sum(pow(r, g*k, p) for r in reps) % p for k in range(last+1)]
    power_sums = [[g*comb(g*k, g*j)*R[k-j]*R[j] % p for j in range(k+1)]
                  for k in range(1, last+1)]
    actual = {pow(c, g, p): c for c in range(1, p) if c not in Q}
    assert len(actual) == N//2
    values, good = [], 0
    for t in range(p):
        sums = [0] + [eval_at(poly, t, p) for poly in power_sums]
        A = [1]
        for k in range(1, last+1):
            A.append(sum(sums[i]*A[k-i] for i in range(1, k+1)) * pow(k, -1, p) % p)
        rows = [[A[S+i-j] for j in range(d+1)] for i in range(d+1)]
        value = determinant(rows, p)
        values.append(value)
        if t in actual:
            c = actual[t]
            letters = [pow(r+c*s*a, g, p) for r in reps for s in reps for a in G]
            assert A == geometric_series(letters, last, p)
            if M-len(set(letters)) <= d:
                assert check_kernel(letters, N, S, last, d, p) == A and value == 0
                good += 1
    bound = (d+1)*S
    assert values[0] and bound < p
    result = (full_field_degree(values, p), values.count(0), good)
    assert result == expected and result[0] == bound
    alphabet = sorted({pow(x, g, p) for x in range(1, p)})
    synthetic = alphabet[:M-d] + [1]*d
    check_kernel(synthetic, N, S, last, d, p)
    assert M-len(set(synthetic)) == 7 and sum(comb(n, 2) for n in Counter(synthetic).values()) == 28
    print(f"{p} N-M={N-M}, window={S}..{last}, degree/roots/good={result}, synthetic 7/28")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that verification assertions are enabled.")
    actual_two_cosets()
    rank_scan(397, 6, 12, 496, 1, ((1, 34, 362), [*range(12), 14], 322))
    rank_scan(397, 6, 11, 496, 0)
    rank_scan(941, 10, 11, 1035, 3, ((1, 428, 557), [*range(11), 12], 645))
    audit_small_primes(157)
    # For the even-order cases the source picks the square of the least
    # primitive root. Use those same inputs to compare exact root counts.
    for p, g, second, expected in (
        (157, 6, 25, (80, 19, 7)), (197, 7, 196, (64, 0, 0)),
        (757, 14, 4, (64, 0, 0)),
    ):
        degree_and_root_control(p, g, second, expected)
