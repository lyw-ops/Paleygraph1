#!/usr/bin/env python3
"""Exact algebra replay for the R209 quotient-polynomial determinant."""
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, isqrt


def formal_power_row(m, r, p):
    """Power sums from the binomial theorem, independently of a product."""
    top = m*r
    assert top < p
    f, invf = [1]*(top+1), [1]*(top+1)
    for i in range(1, top+1):
        f[i] = f[i-1]*i % p
    invf[top] = pow(f[top], -1, p)
    for i in range(top, 0, -1):
        invf[i-1] = invf[i]*i % p
    return [[m*f[m*j]*invf[m*v]*invf[m*(j-v)] % p for v in range(j+1)]
            for j in range(r+1)]


def poly_add(a, b, p):
    r = [0]*max(len(a), len(b))
    for i, v in enumerate(a):
        r[i] = v
    for i, v in enumerate(b):
        r[i] = (r[i]+v) % p
    return r


def poly_mult(a, b, p):
    r = [0]*(len(a)+len(b)-1)
    for i, v in enumerate(a):
        for j, w in enumerate(b):
            r[i+j] += v*w
    return [x % p for x in r]


def poly_eval(a, x, p):
    s = 0
    for v in reversed(a):
        s = (v+x*s) % p
    return s


def inverse_symbolic(m, r, p):
    """Use j*A_j = sum of power sums times A_{j-i}."""
    powers = formal_power_row(m, r, p)
    A = [[1]]
    for j in range(1, r+1):
        z = [0]
        for i in range(1, j+1):
            z = poly_add(z, poly_mult(powers[i], A[j-i], p), p)
        inv = pow(j, -1, p)
        A.append([x*inv % p for x in z])
        assert len(A[-1]) <= j+1
    return A


def factor_product(xs, p):
    row = [1]
    for x in xs:
        row = poly_mult(row, [1, -x], p)
    return row


def inverse_at_factors(xs, r, p):
    row = factor_product(xs, p)
    A = [1]
    for j in range(1, r+1):
        A.append(-sum(row[i]*A[j-i]
                      for i in range(1, min(j+1, len(row)))) % p)
    return A


def sign(perm):
    return (-1)**sum(x > y for i, x in enumerate(perm) for y in perm[i+1:])


def det_int(A, s, p):
    det = 0
    for perm in permutations(range(4)):
        term = sign(perm)
        for i, j in enumerate(perm):
            term = term*A[s+i+j] % p
        det += term
    return det % p


def det_poly(A, s, p):
    ans = [0]
    for perm in permutations(range(4)):
        term = [sign(perm)]
        for i, j in enumerate(perm):
            term = poly_mult(term, A[s+i+j], p)
        ans = poly_add(ans, term, p)
    assert len(ans) <= 4*(s+3)+1
    return ans


def hypothesis_window(m, N):
    assert min(m, N) > 10
    s = max(N-m, 0)+4
    assert s+6 < N
    return s


def verify_duplicate_recurrence(xs, m, N, s, p, inverse):
    assert len(xs) == m and all(pow(x, N, p) == 1 for x in xs)
    xs_set = set(xs)
    e = m-len(xs_set)
    if e > 3:
        return False
    E = factor_product([x for x, v in Counter(xs).items() for _ in range(v-1)], p)
    D = factor_product([x for x in range(1, p)
                        if pow(x, N, p) == 1 and x not in xs_set], p)
    assert len(D)-1 == N-m+e < s
    assert len(E)-1 == e and E[0] == 1
    # Every known low-duplicate case gives the claimed kernel vector.
    for j in range(s, s+7):
        assert sum(inverse[j-i]*E[i] for i in range(e+1)) % p == 0
    assert det_int(inverse, s, p) == 0
    return True


def prepare(p, m):
    assert p % 8 == 5 and all(p % d for d in range(2, isqrt(p)+1))
    assert (p-1) % m == 0 and m % 4 == 2
    N = (p-1)//m
    s = hypothesis_window(m, N)
    U = [u for u in range(1, p) if pow(u, m, p) == 1]
    assert len(U) == m and p-1 in U
    L = [u for u in U if pow(u, m//2, p) == 1]
    is_clique = all(pow((1-a) % p, (p-1)//2, p) == 1 for a in L if a != 1)
    reps = {}
    for c in range(1, p):
        t = pow(c, m, p)
        if t not in reps:
            reps[t] = c
    assert len(reps) == N
    return N, s, U, is_clique, reps


def synthetic_multiplicities(p, m):
    N, s, U, is_clique, reps = prepare(p, m)
    assert not is_clique and m <= N
    roots = sorted(reps)
    n_cases = 0
    for e in range(4):
        xs = roots[:m-e] + roots[:e]
        assert len(xs) == m and m-len(set(xs)) == e
        A = inverse_at_factors(xs, s+6, p)
        assert verify_duplicate_recurrence(xs, m, N, s, p, A)
        n_cases += 1
    return n_cases


def near_window_control(p, m):
    N, s, U, is_clique, reps = prepare(p, m)
    assert not is_clique
    A = inverse_symbolic(m, s+6, p)
    D = det_poly(A, s, p)
    assert D[0] != 0
    assert [v[0] for v in A] == [comb(m+j-1, j) % p for j in range(s+7)]
    # Compare the explicit polynomial with direct products at every coset.
    # Count roots over the *whole* prime field, also outside the coset domain.
    observed = 0
    for t, c in reps.items():
        xs = [pow(1+c*a, m, p) for a in U]
        B = inverse_at_factors(xs, s+6, p)
        assert B == [poly_eval(a, t, p) for a in A]
        assert det_int(B, s, p) == poly_eval(D, t, p)
        if pow(c, (p-1)//2, p) == p-1:
            observed += verify_duplicate_recurrence(xs, m, N, s, p, B)
    all_roots = sum(poly_eval(D, t, p) == 0 for t in range(p))
    deg = max(i for i, v in enumerate(D) if v)
    assert all_roots <= deg <= 4*(s+3) and D[0] != 0
    return N, s, deg, D[0], all_roots, observed


def clique_control(p, m):
    N, s, U, is_clique, reps = prepare(p, m)
    assert is_clique
    rs = Counter((a-b) % p for a in U for b in U)
    powers = formal_power_row(m, s+6, p)
    binomials = [comb(m+j-1, j) % p for j in range(s+7)]
    det0 = det_int(binomials, s, p)
    assert det0 != 0
    excesses, good = [], 0
    for t, c in reps.items():
        if pow(c, (p-1)//2, p) != p-1:
            continue
        xs = [pow(1+c*a, m, p) for a in U]
        count = Counter(xs)
        e = m-len(count)
        excesses.append(e)
        assert 2*sum(comb(v, 2) for v in count.values()) == (
            rs[2*c % p]+rs[2*pow(c, -1, p) % p]
        )
        assert 0 not in count
        # Compare the direct product row with the recurrence from Newton sums.
        A = inverse_at_factors(xs, s+6, p)
        S = [poly_eval(z, t, p) for z in powers]
        assert all((j*A[j]-sum(S[i]*A[j-i] for i in range(1, j+1))) % p == 0
                   for j in range(1, s+7))
        good += verify_duplicate_recurrence(xs, m, N, s, p, A)
    assert len(excesses) == N//2
    assert sum(excesses) <= m-2
    assert Fraction(N, 2)-Fraction(m-2, 4) <= good <= 4*(s+3)
    return N, s, sum(excesses), good, det0


def main():
    # No large cliques at the old threshold in the finite scan. These four
    # rows independently test the algebra near that threshold, not the mean.
    for p, m in ((197, 14), (397, 18), (397, 22), (677, 26)):
        print(f"nonclique algebra p={p} m={m} "
              f"(N,s,deg,det(0),root_count,good_NS)={near_window_control(p,m)}")
    for p, m in ((197, 14), (397, 18)):
        print(f"synthetic exact e=0,1,2,3 at p={p},m={m}: "
              f"{synthetic_multiplicities(p,m)} checked")
    for p, m in ((2269, 18), (10253, 22)):
        print(f"actual clique p={p} m={m} "
              f"(N,s,sum_excess,good_NS,det(0))={clique_control(p,m)}")


if __name__ == "__main__":
    main()
