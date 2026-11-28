#!/usr/bin/env python3
"""Exact finite controls and prime subgroup enumeration for Paley R209.

Uses integer field arithmetic (no numerical solvers or project imports).
"""
import argparse
from collections import Counter
from fractions import Fraction
from math import isqrt


class SmallField:
    """Prime or explicitly given monic irreducible polynomial extension."""

    def __init__(self, p, modulus=()):
        self.p = p
        self.modulus = modulus
        self.d = len(modulus) or 1
        self.q = p**self.d
        vectors = [
            [(x // p**i) % p for i in range(self.d)] for x in range(self.q)
        ]

        def encode(c):
            return sum((z % p) * p**i for i, z in enumerate(c))

        def prod(a, b):
            h = [0] * (2 * self.d - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    h[i + j] += x * y
            if modulus:
                for j in reversed(range(self.d, len(h))):
                    for i, v in enumerate(modulus):
                        h[j - self.d + i] -= h[j] * v
            return encode(h[:self.d])

        self.add = tuple(tuple(encode([x + y for x, y in zip(a, b)])
                               for b in vectors) for a in vectors)
        self.sub = tuple(tuple(encode([x - y for x, y in zip(a, b)])
                               for b in vectors) for a in vectors)
        self.mul = tuple(tuple(prod(a, b) for b in vectors) for a in vectors)
        self.Q = {self.mul[x][x] for x in range(1, self.q)}
        assert len(self.Q) == (self.q - 1) // 2
        self.chi = tuple(0 if x == 0 else 1 if x in self.Q else -1
                         for x in range(self.q))
        self.assert_every_nonzero_invertible()

    def assert_every_nonzero_invertible(self):
        for x in range(1, self.q):
            assert 1 in self.mul[x]

    def subgroup(self, k):
        for g in range(1, self.q):
            a = 1
            orbit = []
            while a not in orbit:
                orbit.append(a)
                a = self.mul[a][g]
            if len(orbit) == k:
                return orbit
        raise AssertionError((self.q, k))


def quadratic_data(p, L, chi, minus, times):
    """Exact block score, nonsquare leakage and cubic traces at all L inputs."""
    k = len(L)
    n = (p - 1) // 2
    b = Fraction(3, 4) + Fraction(1, n)
    hstar = Fraction(p + 7, 8) + Fraction(1, n)
    row = tuple(
        sum(chi[t] * chi[minus(t, 1)] * chi[minus(t, a)] for t in range(p))
        for a in L if a != 1
    )
    leakage = Fraction(sum(
        sum(chi[minus(t, a)] for a in L)**2
        for t in range(1, p) if chi[t] == -1
    ), k)
    assert all(t*t <= 4*p for t in row)
    score = (Fraction(sum(row), 8) - b * (k - 1)) / p
    assert hstar - p * score == (1 + Fraction(1, n)) * k + leakage / 4
    assert all(chi[a] == 1 for a in L)
    assert all(chi[minus(a, 1)] == 1 for a in L if a != 1)
    if p < 10_000:
        Q = {t for t in range(p) if chi[t] == 1}
        neigh = {a: {t for t in Q if chi[minus(t, a)] == 1} for a in L}
        d = (p - 5) // 4
        assert all(len(N) == d for N in neigh.values())
        actual = sum(Fraction(len(neigh[1] & neigh[a])) - Fraction(d*d, n)
                     for a in L if a != 1)
        assert actual == score * p
        assert all(times(a, 1) == a for a in L)
    # Include the diagonal trace -1 and the t=0 contribution k^2.
    assert k * (sum(row) - 1) == 2 * sum(
        sum(chi[minus(t, a)] for a in L)**2
        for t in range(p) if chi[t] == 1
    ) - p*k + 2*k*k
    return score, leakage, row


def exact_prime_score(p, L):
    chi = [-1]*p
    chi[0] = 0
    for a in range(1, (p + 1)//2):
        chi[a*a % p] = 1
    return quadratic_data(p, L, chi, lambda x, y: (x-y) % p,
                          lambda x, y: x*y % p)


def check_tiling(p, L, chi, plus, minus, times, inv):
    U = set(L) | {minus(0, a) for a in L}
    m = len(U)
    assert m == 2*len(L) and chi[plus(1, 1)] == -1
    r = Counter(minus(a, b) for a in U for b in U)
    assert {d: r[d] for d in range(1, p) if chi[d] == -1 and r[d]} == {
        plus(a, a): 1 for a in U
    }
    vals = []
    for c in range(1, p):
        if chi[c] != -1:
            continue
        answer = Counter(plus(a, times(c, b)) for a in U for b in U)
        c_inv = inv(c)
        A, B = r[plus(c, c)], r[plus(c_inv, c_inv)]
        assert sum(v*v for v in answer.values()) == m*m + m*(A+B)
        assert sum(v for v in answer.values() if v > 1) <= m*(A+B)
        quotient = {
            min(times(plus(1, times(c, a)), x) for x in U) for a in U
        }
        assert 0 not in answer and len(answer) == m * len(quotient)
        vals.append((len(answer), A+B))
    return min(v[0] for v in vals), max(v[0] for v in vals), max(v[1] for v in vals)


def controls():
    for p, modulus, ks in (
        (5, (2, 0), (1, 4)), (7, (1, 0), (3, 6)),
        (5, (1, 1, 0), (1, 31)),
        (37, (), (3,)), (101, (), (5,)), (109, (), (3,)), (541, (), (5,)),
    ):
        F = SmallField(p, modulus)
        for k in ks:
            L = F.subgroup(k)
            if any(F.chi[F.sub[a][1]] != 1 for a in L if a != 1):
                print(f"control q={F.q} k={k}: NOT a clique")
                continue
            score, leak, traces = quadratic_data(
                F.q, L, F.chi, lambda x, y: F.sub[x][y], lambda x, y: F.mul[x][y]
            )
            tile = None
            if F.q % 8 == 5 and k % 2:
                tile = check_tiling(
                    F.q, L, F.chi, lambda x, y: F.add[x][y],
                    lambda x, y: F.sub[x][y], lambda x, y: F.mul[x][y],
                    lambda x: F.mul[x].index(1),
                )
            print(f"control q={F.q} k={k} L={sorted(L)} traces={traces} "
                  f"score/q={score} leakage={leak} "
                  f"tile(min,max,max-collision-orbits)={tile}")
            if F.q == 37:
                assert score == Fraction(-28, 333) and traces == (-6, -6)
                print(f"  normalized nontrivial character mode: {-score/2}")
            if F.q == 25 and k == 4:
                assert score == -Fraction(1, 100) and leak == 0
            if F.q == 49 and k == 6:
                assert score == Fraction(19, 1176) and leak == 0


def smallest_factor(bound):
    f = list(range(bound + 1))
    for x in range(2, isqrt(bound) + 1):
        if f[x] == x:
            for y in range(x*x, bound + 1, x):
                if f[y] == y:
                    f[y] = x
    return f


def factor(n, spf):
    fs = []
    while n > 1:
        l, e = spf[n], 0
        while n % l == 0:
            n //= l
            e += 1
        fs.append((l, e))
    return fs


def divisors(factorization):
    ds = [1]
    for l, e in factorization:
        ds = [d * l**j for d in ds for j in range(e + 1)]
    return ds


def prime_scan(bound):
    spf = smallest_factor(bound)
    counts, large = Counter(), Counter()
    band_tests, band_cliques = 0, []
    records = []
    candidates = []
    max_ratio = Fraction(0)
    max_k = 0
    primes = 0
    for p in range(5, bound + 1, 8):
        if spf[p] != p:
            continue
        primes += 1
        fs = factor((p-1)//4, spf)
        # Every omitted k>=3 violates (2k-3)^2<=p, a necessary condition.
        ds = sorted(k for k in divisors(fs) if k >= 3 and (2*k-3)**2 <= p)
        if not ds:
            continue
        for g in range(2, p):
            if pow(g, (p-1)//2, p) != 1 and all(
                pow(g, (p-1)//l, p) != 1 for l, _ in fs
            ):
                break
        for k in ds:
            close = 25*k*k >= 4*p  # k >= (2/5) sqrt(p), exact test
            band_tests += close
            h = pow(g, (p-1)//k, p)
            a = h
            while a != 1 and pow((1-a) % p, (p-1)//2, p) == 1:
                a = a*h % p
            if a != 1:
                if close and len(candidates) < 8:
                    candidates.append((p, k, a))
                continue
            counts[k] += 1
            large[k] = p
            if close:
                band_cliques.append((p, k))
            if Fraction(k*k, p) > max_ratio or k > max_k:
                if Fraction(k*k, p) > max_ratio:
                    max_ratio = Fraction(k*k, p)
                max_k = max(max_k, k)
                records.append((p, k))
    print(f"scan p<={bound}, p=5 mod 8 primes={primes}; nontrivial subgroup clique counts={sorted(counts.items())}")
    print(f"last prime in each observed order={sorted(large.items())}")
    print(f"size-ratio or order record pairs={records}; maximum k²/p={max_ratio}")
    print(f"tested k>=(2/5)*sqrt(p): {band_tests}; all cliques in window={band_cliques}")
    print(f"first exact near-window rejection examples (p,k,x with chi(1-x)=-1): {candidates}")
    for p, k in sorted(set(records) | {(v, k) for k, v in large.items()}):
        # Roots of X^k-1, without trusting the generator used in the scan.
        L = [a for a in range(1, p) if pow(a, k, p) == 1]
        assert len(L) == k
        score, leak, ts = exact_prime_score(p, L)
        print(f"actual prime q={p} k={k} mean-tau={Fraction(sum(ts),k-1)} "
              f"range-tau={(min(ts),max(ts))} score/q={score} leakage={leak}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-bound", type=int, default=1_000_000)
    args = parser.parse_args()
    controls()
    prime_scan(args.prime_bound)


if __name__ == "__main__":
    main()
