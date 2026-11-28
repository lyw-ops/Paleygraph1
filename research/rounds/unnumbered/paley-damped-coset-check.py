"""Replay subgroup sign exclusions and the fractional-linear clique map."""

import argparse
from collections import Counter
from itertools import combinations
from math import isqrt
from pathlib import Path
import sys


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from theta import prime_field_generator


def divisors(number):
    values = set()
    for small in range(1, isqrt(number) + 1):
        if number % small == 0:
            values.update((small, number // small))
    return sorted(values)


def check_prime(prime, counts, largest):
    n = (prime - 1) // 2
    generator = prime_field_generator(prime)
    squares = {x * x % prime for x in range(1, n + 1)}
    for b in divisors(n):
        if b == 1:
            continue
        subgroup = {pow(generator, (prime - 1) // b * exponent, prime) for exponent in range(b)}
        signs = [1 if (1 - x) % prime in squares else -1 for x in subgroup if x != 1]
        positive = signs.count(1)
        counts["tested_subgroups"] += 1
        if b % 2 == 0:
            assert 4 * positive >= b - 2, (prime, b, positive)
            counts["even_sign_counts"] += 1
        if positive not in (0, b - 1):
            continue
        sigma = 1 if positive else -1
        if b % 2 == 0:
            assert sigma == 1 or b == 2, (prime, b, sigma)
            continue

        union = subgroup | {(-x) % prime for x in subgroup}
        assert len(union) == 2 * b
        eps = {x: 1 if x in subgroup else -1 for x in union}
        chi_two = 1 if 2 in squares else -1
        signed_score = 0
        for x, y in combinations(union, 2):
            sign = 1 if (x - y) % prime in squares else -1
            if (x + y) % prime == 0:
                assert sign == chi_two
            else:
                assert sign == (1 if sigma == 1 else -eps[x] * eps[y])
            signed_score += 2 * (sign if sigma == 1 else -eps[x] * eps[y] * sign)
        quotient = 2 * b - 2 + chi_two
        assert signed_score == len(union) * quotient and quotient**2 <= prime

        key = f"p_mod_8={prime % 8},sign={sigma:+d}"
        counts[key] += 1
        if b > largest.get(key, (0, 0))[0]:
            largest[key] = (b, prime)
        if chi_two == -1:
            continue
        if sigma == 1:
            clique = union
        else:
            a = min(subgroup - {1})
            clique = {(x - a) * pow(x - 1, -1, prime) % prime for x in union if x != 1}
            assert len(clique) == 2 * b - 1
        assert all((x - y) % prime in squares for x, y in combinations(clique, 2))
        assert len(clique) * (len(clique) - 1) <= n


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bound", type=int, default=10000)
    args = parser.parse_args()
    counts = Counter()
    largest = {}
    for prime in range(5, args.bound + 1, 4):
        if all(prime % divisor for divisor in range(3, isqrt(prime) + 1, 2)):
            check_prime(prime, counts, largest)
            counts["tested_primes"] += 1
    for label, count in sorted(counts.items()):
        print(f"{label}: {count}")
    for label, (b, prime) in sorted(largest.items()):
        print(f"{label}: largest subgroup order {b} at p={prime}")


if __name__ == "__main__":
    main()
