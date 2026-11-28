#!/usr/bin/env python3
"""Exact Paley R209 field controls and an unpruned scan of odd subgroup orders."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt


def sieve(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = bytes(2)
    for i in range(2, isqrt(limit) + 1):
        if prime[i]:
            prime[i*i::i] = bytes((limit - i*i)//i + 1)
    return [i for i in range(2, limit + 1) if prime[i]]


def factor(num, primes):
    factors = {}
    for ell in primes:
        if ell*ell > num:
            break
        while num % ell == 0:
            factors[ell] = factors.get(ell, 0) + 1
            num //= ell
    if num > 1:
        factors[num] = 1
    return factors


def prime_cliques(limit):
    primes = sieve(limit)
    order_counts = Counter()
    last = {}
    records = set()
    band_hits = []
    nprime = tested = outside = band = max_order = 0
    ratio = Fraction(0)
    for p in primes:
        if p % 8 != 5:
            continue
        nprime += 1
        odd = (p-1)//4
        factors = factor(odd, primes)
        if not factors:
            continue
        # Generate just the odd part. Certify its order by every prime divisor.
        for base in range(2, p):
            gen = pow(base, 4, p)
            if all(pow(gen, odd//ell, p) != 1 for ell in factors):
                assert pow(gen, odd, p) == 1
                break
        else:
            raise ArithmeticError("no generator of odd part")
        divisors = [1]
        for ell, power in factors.items():
            divisors = [a * ell**i for a in divisors for i in range(power+1)]
        for k in sorted(divisors)[1:]:
            tested += 1
            old_cut = (2*k-3)**2 <= p
            outside += not old_cut
            near = 25*k*k >= 4*p
            band += near and old_cut
            step = pow(gen, odd//k, p)
            a = 1
            for _ in range(1, k):
                a = a * step % p
                if pow(a-1, (p-1)//2, p) != 1:
                    break
            else:
                assert a*step % p == 1 and old_cut
                assert p <= 13801 or 2*k <= 10 or 15*(2*k)**2 <= 14*(p-1)+220*k
                order_counts[k] += 1
                last[k] = p
                if near:
                    band_hits.append((p, k))
                new_ratio = Fraction(k*k, p)
                if new_ratio > ratio or k > max_order:
                    records.add((p, k))
                ratio = max(ratio, new_ratio)
                max_order = max(max_order, k)
    print("scan", limit, "eligible primes", nprime, "odd orders >1", tested,
          "outside old cut", outside, "in band after old cut", band)
    print("band cliques", band_hits, "max k^2/p", ratio, "max order", max_order)
    print("cliques by order", sorted(order_counts.items()), "last primes", sorted(last.items()))
    if limit == 1_000_000:
        assert (nprime, band, band_hits, ratio, max_order) == (
            19623, 2996, [(37, 3)], Fraction(9, 37), 21)
    return records | {(p, k) for k, p in last.items()}


def mask(elements, q):
    octets = bytearray((q+7)//8)
    for a in elements:
        octets[a//8] |= 1 << (a%8)
    return int.from_bytes(octets, 'little')


class Extension:
    """Construct a degree two or three field using a monic without linear roots."""
    def __init__(self, p, d):
        self.q = p**d
        self.zero = (0,)*d
        self.one = (1,) + (0,)*(d-1)
        self.elements = list(product(range(p), repeat=d))
        self.index = {x: i for i, x in enumerate(self.elements)}
        coeff = next(c for c in self.elements if c[0] and all(
            (x**d + sum(v*x**i for i, v in enumerate(c))) % p for x in range(p)))
        self.add = lambda a, b: tuple((x+y) % p for x, y in zip(a, b))
        self.neg = lambda a: tuple(-x % p for x in a)

        def multiply(a, b):
            # Horner evaluation of a(basis element) times b using multiplication by X.
            acc = self.zero
            for scalar in reversed(a):
                acc = tuple(((acc[i-1] if i else 0) - acc[-1]*coeff[i]
                             + scalar*b[i]) % p for i in range(d))
            return acc
        self.mul = multiply
        self.nonzero = set(self.elements) - {self.zero}
        self.squares = {multiply(x, x) for x in self.nonzero}
        assert all(self.power(x, self.q-1) == self.one for x in self.nonzero)
        assert len(self.squares) == (self.q-1)//2

    def power(self, a, exponent):
        out = self.one
        for bit in bin(exponent)[2:]:
            out = self.mul(out, out)
            if bit == '1':
                out = self.mul(out, a)
        return out


def inspect(q, k, square, zero, one, group, translate, at):
    """Evaluate Schur/codegree entries and cubic signs as separate bit counts."""
    assert len(group) == k
    all_bits = (1 << q)-1
    ns = all_bits ^ square ^ (1 << zero)
    assert all(square & (1 << a) for a in group)
    q1 = translate(square, one)
    if any(a != one and not q1 & (1 << a) for a in group):
        print("field", q, "order", k, "nonclique")
        return
    n, d = (q-1)//2, (q-5)//4
    b = Fraction(3, 4)+Fraction(1, n)
    tau = []
    score = Fraction(0)
    layers = [ns]
    for a in group:
        qa = translate(square, a)
        na = translate(ns, a)
        assert (qa & square).bit_count() == d
        if a != one:
            live = all_bits ^ ((1 << zero) | (1 << one) | (1 << a))
            t = q-3 - 2*((ns ^ translate(ns, one) ^ na) & live).bit_count()
            tau.append(t)
            common = (square & q1 & qa).bit_count()
            entry = common - Fraction(d*d, n)
            assert entry == Fraction(t, 8)-b and t*t <= 4*q
            score += entry
        # Layer j counts nonsquare t for which exactly j column entries are -1.
        nxt = [0]*(len(layers)+1)
        for j, members in enumerate(layers):
            nxt[j] |= members & ~na
            nxt[j+1] |= members & na
        layers = nxt
    assert sum(v.bit_count() for v in layers) == n
    leak = Fraction(sum((k-2*j)**2*v.bit_count() for j, v in enumerate(layers)), k)
    assert sum(tau) == q+1-2*k-2*leak
    assert Fraction(q+7, 8)+Fraction(1, n)-score == (1+Fraction(1, n))*k+leak/4
    print("field", q, "order", k, "trace multiset", sorted(Counter(tau).items()),
          "signed mean", Fraction(sum(tau), k-1) if k > 1 else "empty",
          "score/q", score/q, "leakage", leak)
    if at:
        at(score/q, tau)


def extension_controls():
    for p, d, orders in [(5, 2, [1, 4]), (7, 2, [3, 6]), (5, 3, [1, 31])]:
        f = Extension(p, d)
        idx = f.index
        square = mask((idx[x] for x in f.squares), f.q)

        def translate(bits, a):
            return mask((idx[f.add(x, f.elements[a])] for i, x in enumerate(f.elements)
                         if bits & (1 << i)), f.q)

        for k in orders:
            roots = [idx[x] for x in f.nonzero if f.power(x, k) == f.one]
            inspect(f.q, k, square, idx[f.zero], idx[f.one], roots, translate, None)
            if f.q == 125 and k == 1:
                # In the cubic extension the only odd clique is the singleton.
                # Its doubled set has four sums at each nonsquare dilation.
                doubled = (f.one, f.neg(f.one))
                for c in f.nonzero-f.squares:
                    hist = Counter(f.add(x, f.mul(c, y)) for x in doubled for y in doubled)
                    assert f.zero not in hist and sorted(hist.values()) == [1, 1, 1, 1]


def prime_control(p, k):
    square = mask((x*x % p for x in range(1, p)), p)
    full = (1 << p)-1

    def rotate(bits, shift):
        return ((bits << shift) & full) | (bits >> (p-shift))

    def order_three(score, traces):
        if p == 37:
            assert traces == [-6, -6] and score == -Fraction(28, 333)
            print("37 nontrivial score/p", -score/2)

    roots = [a for a in range(1, p) if pow(a, k, p) == 1]
    inspect(p, k, square, 0, 1, roots, rotate, order_three)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--limit', type=int, default=1_000_000)
    args = parser.parse_args()
    selected = prime_cliques(args.limit)
    extension_controls()
    selected.update([(37, 3), (101, 5), (109, 3), (541, 5), (2269, 9),
                     (10253, 11), (12781, 15), (107101, 21), (963397, 21)])
    for p, k in sorted(selected):
        prime_control(p, k)


if __name__ == '__main__':
    main()
