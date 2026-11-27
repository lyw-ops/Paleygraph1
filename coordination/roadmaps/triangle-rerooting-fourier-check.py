"""Finite outward bounds for triangle-re-rooted Paley Fourier certificates."""

from fractions import Fraction
from math import ceil, floor, isqrt
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from theta import certify, cosine_intervals, optimize, paley_sign, prime_field_generator


SCALE = 10**10
PRIMES = (101, 401, 1009, 4001, 9413)


def triangle_orbits(prime, sign):
    n = len(sign)
    generator = pow(prime_field_generator(prime), 2, prime)
    positions = {pow(generator, j, prime): j for j in range(n)}
    remaining = {t for t, j in positions.items() if sign[j] == 1}
    result = []
    while remaining:
        t = min(remaining)
        u = (1 - t) % prime
        inv_t = pow(t, -1, prime)
        inv_u = pow(u, -1, prime)
        orbit = {t, u, inv_t, inv_u, -t * inv_u % prime, -u * inv_t % prime}
        assert orbit <= remaining
        result.append(tuple(sorted(positions[x] for x in orbit)))
        remaining.difference_update(orbit)
    assert sum(map(len, result)) == np.count_nonzero(sign == 1)
    return result


def split_by_opposite_sign(prime, orbits):
    """Split each orbit by the inversion-invariant character chi(1+t)."""
    generator = pow(prime_field_generator(prime), 2, prime)
    n = (prime - 1) // 2
    parts = []
    for orbit in orbits:
        by_sign = {}
        for j in orbit:
            value = (1 + pow(generator, j, prime)) % prime
            symbol = 0 if not value else (1 if pow(value, n, prime) == 1 else -1)
            by_sign.setdefault(symbol, []).append(j)
        parts.extend(tuple(group) for group in by_sign.values())
    assert all({(-j) % n for j in part} == set(part) for part in parts)
    return parts


def cosine_sums(n, orbit, frequency, table):
    phases = [(frequency * position) % n for position in orbit]
    return sum(table[min(phase, n - phase)] for phase in phases)


def restricted_bounds(n, orbits, cosine_table):
    lo, hi = cosine_table
    frequencies = np.arange(1, n // 2 + 1)
    sizes = [len(orbit) for orbit in orbits]
    columns = np.column_stack([
        np.cos((2 * np.pi / n) * (frequencies[:, None] * orbit % n)).sum(axis=1)
        for orbit in orbits
    ])
    lp = linprog(-np.array(sizes), A_ub=-columns, b_ub=np.ones(len(frequencies)),
                 bounds=(None, None), method="highs")
    if not lp.success:
        raise RuntimeError(lp.message)

    primal = [round(SCALE * float(entry)) for entry in lp.x]
    dual = [(k, max(0, round(-SCALE * float(entry))))
            for k, entry in enumerate(lp.ineqlin.marginals, start=1)]
    dual = [(k, weight) for k, weight in dual if weight]

    min_eigenvalue = min(
        SCALE**2 + sum(weight * cosine_sums(n, orbit, k, lo if weight >= 0 else hi)
                       for orbit, weight in zip(orbits, primal))
        for k in range(1, n // 2 + 1)
    )
    repair = max(0, ceil(Fraction(-min_eigenvalue, SCALE)))
    lower = 1 + Fraction(sum(m * weight for m, weight in zip(sizes, primal)), SCALE + repair)
    assert lower >= 1

    residual = 0
    for orbit in orbits:
        base = len(orbit) * SCALE**2
        low = base + sum(w * cosine_sums(n, orbit, k, lo) for k, w in dual)
        high = base + sum(w * cosine_sums(n, orbit, k, hi) for k, w in dual)
        residual += max(abs(low), abs(high))
    upper = 1 + Fraction(sum(weight for _, weight in dual), SCALE) + Fraction(residual, SCALE**2)
    assert lower <= upper
    return lower, upper


def ratio_ticks(n, lower, upper=None):
    root = isqrt(n * SCALE**2)
    lo = floor(lower * SCALE * 10**6 / (root + 1))
    hi = None if upper is None else ceil(upper * SCALE * 10**6 / root)
    return lo, hi


def main():
    print("p,orbit_count,orbit_lo,orbit_hi,split_count,split_lo,split_hi,full_lo,defect_lo",
          flush=True)
    for prime in PRIMES:
        sign = paley_sign(prime)
        n = len(sign)
        orbits = triangle_orbits(prime, sign)
        cosine_table = cosine_intervals(n, SCALE)
        lower, upper = restricted_bounds(n, orbits, cosine_table)
        split = split_by_opposite_sign(prime, orbits)
        split_lower, split_upper = restricted_bounds(n, split, cosine_table)
        unrestricted_row, _ = optimize(sign, 1)
        unrestricted_lower = certify(sign, 1, unrestricted_row, cosine_table, SCALE)
        assert unrestricted_lower > split_upper
        assert split_lower > upper
        lo, hi = ratio_ticks(n, lower, upper)
        split_lo, split_hi = ratio_ticks(n, split_lower, split_upper)
        full, _ = ratio_ticks(n, unrestricted_lower)
        defect = floor(10**6 * (unrestricted_lower - upper) / (upper - 1))
        print(prime, len(orbits), lo, hi, len(split), split_lo, split_hi, full, defect,
              sep=",", flush=True)


if __name__ == "__main__":
    main()
