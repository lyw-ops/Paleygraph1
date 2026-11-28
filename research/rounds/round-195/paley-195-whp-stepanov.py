"""Round 195, call weighted-hp-feasibility: exact finite-field checks of the Stepanov polynomial.

Exact arithmetic in F_p and F_{p^2}; no floating point.

Part A (rigidity, report Proposition 2).  p prime, d = (p-1)/2, A an n-subset of F_p,
  c the solution of sum_i c_i (-a_i)^l = [l = n-1] (0 <= l <= n-1),
  f(x) = sum_i c_i (x - a_i)^(n-1+d) - 1          (Hanson-Petridis / Yip Thm 1.6).
  For every b in F_p let z(b) = #{a in A : b - a a nonzero non-square}.  Checked:
    deg f = d;
    z(b) = 0, b not in A  =>  mult_b(f) >= n;
    z(b) = 0, b in A      =>  mult_b(f) = n - 1;
    z(b) >= 1             =>  mult_b(f) <= z(b) - 1   (so z(b) = 1 gives f(b) != 0);
    sum_b mult_b(f) <= d.
  A runs over all n-subsets containing 0 and 1 for small p and over random subsets otherwise.

Part B (square control, report Proposition 3).  q = p^2, C = F_p (a clique of P_q),
  n = (p+1)/2 (the largest Lucas-admissible n <= p), A = first n elements of F_p.
  Checked: binom(n-1+d, d) != 0 mod p, binom(m-1+d, d) = 0 mod p for (p+1)/2 < m <= p,
  deg f = d = (q-1)/2, and f = lead * prod_{a in A} (x-a)^(n-1) * prod_{b in F_p \\ A} (x-b)^n,
  i.e. the degree count (N-1) n <= d is an equality.

Usage: .venv/bin/python -B research/paley-195-whp-stepanov.py
Writes research/paley-195-whp-stepanov.jsonl
"""

import itertools
import json
import random
from math import comb
from pathlib import Path

OUT = Path(__file__).resolve().parent / "paley-195-whp-stepanov.jsonl"


# ------------------------------------------------------------------ fields

class Fp:
    def __init__(self, p):
        self.p = p
        self.zero, self.one = 0, 1

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return a * b % self.p

    def inv(self, a):
        return pow(a, self.p - 2, self.p)

    def from_int(self, m):
        return m % self.p

    def pow(self, a, e):
        return pow(a, e, self.p)


class Fp2:
    """F_p[t]/(t^2 - g), g a non-square mod p; elements are pairs (u, v) = u + v t."""

    def __init__(self, p):
        self.p = p
        self.g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) == p - 1)
        self.zero, self.one = (0, 0), (1, 0)

    def add(self, a, b):
        return ((a[0] + b[0]) % self.p, (a[1] + b[1]) % self.p)

    def sub(self, a, b):
        return ((a[0] - b[0]) % self.p, (a[1] - b[1]) % self.p)

    def mul(self, a, b):
        p = self.p
        return ((a[0] * b[0] + self.g * a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)

    def inv(self, a):
        p = self.p
        norm = (a[0] * a[0] - self.g * a[1] * a[1]) % p
        ni = pow(norm, p - 2, p)
        return (a[0] * ni % p, (-a[1]) * ni % p)

    def from_int(self, m):
        return (m % self.p, 0)

    def pow(self, a, e):
        r = self.one
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r


# ------------------------------------------------------------------ polynomials (low degree first)

def solve_vandermonde(F, A):
    """c with sum_i c_i (-a_i)^l = [l = n-1]: c_i = 1 / prod_{j != i} (a_j - a_i)."""
    c = []
    for i, ai in enumerate(A):
        prod = F.one
        for j, aj in enumerate(A):
            if j != i:
                prod = F.mul(prod, F.sub(aj, ai))
        c.append(F.inv(prod))
    # verify the defining system
    n = len(A)
    for l in range(n):
        s = F.zero
        for ci, ai in zip(c, A):
            s = F.add(s, F.mul(ci, F.pow(F.sub(F.zero, ai), l)))
        assert s == (F.one if l == n - 1 else F.zero)
    return c


def stepanov_poly(F, A, d, char):
    n = len(A)
    D = n - 1 + d
    coeffs = [F.zero] * (D + 1)
    binoms = [comb(D, k) % char for k in range(D + 1)]
    for ci, ai in zip(solve_vandermonde(F, A), A):
        neg = F.sub(F.zero, ai)
        power = F.one  # (-a_i)^k
        for k in range(D + 1):
            if binoms[k]:
                term = F.mul(F.mul(ci, power), F.from_int(binoms[k]))
                coeffs[D - k] = F.add(coeffs[D - k], term)
            power = F.mul(power, neg)
    coeffs[0] = F.sub(coeffs[0], F.one)
    while coeffs and coeffs[-1] == F.zero:
        coeffs.pop()
    return coeffs


def multiplicity(F, coeffs, b):
    """Multiplicity of b as a root, by repeated synthetic division."""
    cur = list(coeffs)
    mult = 0
    while len(cur) > 1:
        quotient = [F.zero] * (len(cur) - 1)
        carry = F.zero
        for i in range(len(cur) - 1, -1, -1):
            carry = F.add(cur[i], F.mul(carry, b))
            if i > 0:
                quotient[i - 1] = carry
        if carry != F.zero:  # remainder = value at b
            break
        mult += 1
        cur = quotient
    return mult


# ------------------------------------------------------------------ Part A

def part_a(p, subsets, label):
    F = Fp(p)
    d = (p - 1) // 2
    chi = [0] + [1 if pow(x, d, p) == 1 else -1 for x in range(1, p)]
    stats = {"part": "A", "p": p, "sampling": label, "subsets": 0, "points": 0,
             "max_mult_when_z_ge_1": -1, "z1_roots": 0, "violations": 0,
             "max_total_mult_over_d": 0.0, "n_values": set()}
    for A in subsets:
        n = len(A)
        f = stepanov_poly(F, A, d, p)
        ok = len(f) - 1 == d
        total = 0
        for b in range(p):
            z = sum(1 for a in A if chi[(b - a) % p] == -1)
            m = multiplicity(F, f, b)
            total += m
            stats["points"] += 1
            if z == 0 and b not in A:
                ok &= m >= n
            elif z == 0:
                ok &= m == n - 1
            else:
                ok &= m <= z - 1
                stats["max_mult_when_z_ge_1"] = max(stats["max_mult_when_z_ge_1"], m)
                if z == 1 and m > 0:
                    stats["z1_roots"] += 1
        ok &= total <= d
        stats["max_total_mult_over_d"] = max(stats["max_total_mult_over_d"], total / d)
        stats["subsets"] += 1
        stats["n_values"].add(n)
        if not ok:
            stats["violations"] += 1
    stats["n_values"] = sorted(stats["n_values"])
    return stats


def subsets_exhaustive(p, n):
    # f and the multiplicity pattern are equivariant under x -> ux + v with u a square,
    # so fixing 0 in A loses nothing; all (n-1)-subsets of the rest are enumerated.
    for rest in itertools.combinations(range(1, p), n - 1):
        yield (0,) + rest


def subsets_random(p, n, count, rng):
    for _ in range(count):
        yield tuple(rng.sample(range(p), n))


def subsets_cliquey(p, n, count, rng):
    """Random greedy sets with many square differences (so that z(b) = 0 occurs)."""
    d = (p - 1) // 2
    sq = {x for x in range(1, p) if pow(x, d, p) == 1}
    for _ in range(count):
        A = [rng.randrange(p)]
        tries = 0
        while len(A) < n and tries < 2000:
            tries += 1
            x = rng.randrange(p)
            if x not in A and all((x - a) % p in sq for a in A):
                A.append(x)
        while len(A) < n:
            x = rng.randrange(p)
            if x not in A:
                A.append(x)
        yield tuple(A)


# ------------------------------------------------------------------ Part B

def lucas_nonzero(a, b, p):
    while a or b:
        if b % p > a % p:
            return False
        a //= p
        b //= p
    return True


def part_b(p):
    F = Fp2(p)
    q = p * p
    d = (q - 1) // 2
    n = (p + 1) // 2
    admissible = [m for m in range(1, p + 1) if lucas_nonzero(m - 1 + d, d, p)]
    assert admissible == list(range(1, n + 1)), admissible
    assert all(comb(m - 1 + d, d) % p == 0 for m in range(n + 1, p + 1))
    assert comb(n - 1 + d, d) % p != 0
    # F_p is a clique of P_q: every nonzero element of F_p is a square in F_{p^2}
    assert all(F.pow((x, 0), d) == F.one for x in range(1, p))
    A = [(x, 0) for x in range(n)]
    rest = [(x, 0) for x in range(n, p)]
    f = stepanov_poly(F, A, d, p)
    deg = len(f) - 1
    # product prod_A (x-a)^(n-1) prod_rest (x-b)^n, scaled by the leading coefficient
    prod = [f[-1]]
    for root, mult in [(a, n - 1) for a in A] + [(b, n) for b in rest]:
        for _ in range(mult):
            new = [F.zero] * (len(prod) + 1)
            for i, coef in enumerate(prod):
                new[i + 1] = F.add(new[i + 1], coef)
                new[i] = F.sub(new[i], F.mul(coef, root))
            prod = new
    return {"part": "B", "q": q, "p": p, "d": d, "n": n, "N": p,
            "degree_equals_d": deg == d,
            "count_equals_degree": (p - 1) * n == d,
            "f_equals_product_of_roots": prod == f,
            "admissible_m_up_to_N": [1, n]}


def main():
    rng = random.Random(195)
    records = []
    for p, n in [(13, 3), (13, 4), (17, 3), (17, 4), (29, 3), (29, 4)]:
        records.append(part_a(p, subsets_exhaustive(p, n), f"all {n}-subsets containing 0"))
    for p in [37, 41, 61, 101, 197, 401]:
        ns = sorted({2, 3, 5, min(9, (p + 1) // 2), min(14, (p + 1) // 2)})
        subs = itertools.chain.from_iterable(
            itertools.chain(subsets_random(p, n, 40, rng), subsets_cliquey(p, n, 40, rng))
            for n in ns)
        records.append(part_a(p, subs, "40 random + 40 greedy near-clique subsets per n"))
    for p in [3, 5, 7, 11, 13, 17, 19, 23]:
        records.append(part_b(p))
    with open(OUT, "w") as fh:
        for rec in records:
            line = json.dumps(rec)
            fh.write(line + "\n")
            print(line)


if __name__ == "__main__":
    main()
