"""Certify delayed height supports and replay their actual complement coefficients."""

import argparse
import json
from math import isqrt
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np
from scipy.linalg import LinAlgError, eigh


INSTANT = runpy.run_path(str(Path(__file__).with_name("paley-delayed-instantaneous-gap-certificate.py")))
CERT = INSTANT["CERT"]
ORBIT = INSTANT["ORBIT"]


def delayed_rows(n, full_sign, T):
    a, b = isqrt(T), 4 * T
    size = n // 2 + 1
    z = [arb(0)] * size
    offsets = [arb(4)] + [arb(4) / (T * n)] * (size - 1)
    delay = b - a
    rows = [[arb(0)] * size for _ in range(2)]
    reciprocal_rows = [[arb(0)] * (size - 1) for _ in range(2)]
    bulk_floor = arb(1) / (T * n)
    for t in range(b):
        if t == a:
            z_a = z
        if t >= a:
            phi = [(value * value + offset).sqrt() for value, offset in zip(z, offsets)]
            activations = [[(amplitude + sigma * value) / 2 for amplitude, value in zip(phi, z)]
                           for sigma in (1, -1)]
            for index, active in enumerate(activations):
                rows[index] = [total + value / delay for total, value in zip(rows[index], active)]
                reciprocal_rows[index] = [total + bulk_floor / (value * delay)
                                          for total, value in zip(reciprocal_rows[index], activations[1 - index][1:])]
        z = INSTANT["advance"](z, offsets, full_sign)
    for row, reciprocals in zip(rows, reciprocal_rows):
        assert all(value.overlaps(reciprocal) for value, reciprocal in zip(row[1:], reciprocals))
    return rows, reciprocal_rows, [(last - first) / delay for first, last in zip(z_a, z)]


def masks(row, height):
    inner, outer = [0], [0]
    for i, value in enumerate(row[1:], 1):
        margin = value - height
        if margin >= 0:
            inner.append(i)
        if not margin < 0:
            outer.append(i)
    return inner, outer


def certifies_gap(n, column, support, sigma, gap):
    if len(support) == n // 2 + 1:
        return False
    with ctx.workprec(128):
        leakage, gram = CERT["matrices"](n, column, support, sigma)
        matrix = leakage - gap * gram
        try:
            CERT["certify_pd"](matrix, CERT["midpoint"](matrix))
        except (AssertionError, LinAlgError):
            return False
    return True


def actual_coefficients(n, sign, sigma, T, complement, row, reciprocal_row, velocity):
    indices = np.arange(n // 2 + 1)
    weights = np.full(len(indices), np.sqrt(2))
    weights[[0, -1]] = 1
    fourier = np.cos(2 * np.pi * np.outer(indices, indices) / n) * np.outer(weights, weights) / np.sqrt(n)
    favorable, opposing = fourier[:, sign == sigma], fourier[:, sign == -sigma]
    on_complement = weights[complement]

    def observe(vector):
        sampled = vector[complement]
        return sampled - np.multiply.outer(on_complement, (on_complement @ sampled) / (on_complement @ on_complement))

    g = weights * np.array([float(value.mid()) for value in row])
    D = weights * np.array([float(value.mid()) for value in velocity])
    forbidden_velocity = opposing @ (opposing.T @ D)
    np.testing.assert_allclose(opposing.T @ (g + sigma * forbidden_velocity), 0, atol=2e-10)
    sample = observe(favorable)
    values, vectors = eigh(sample.T @ sample)
    amplitudes = vectors.T @ (favorable.T @ g)
    reciprocal = weights * np.array([0.0] + [float(value.mid()) for value in reciprocal_row])
    rotated = sample @ vectors
    reciprocal_sources = rotated.T @ observe(reciprocal)
    velocity_sources = rotated.T @ observe(sigma * forbidden_velocity)
    sources = reciprocal_sources + velocity_sources
    np.testing.assert_allclose(values * amplitudes, sources, atol=2e-10)
    zero = values < 1e-10
    low = (values < 1 / T) & ~zero
    np.testing.assert_allclose(sources[low] / values[low], amplitudes[low], atol=2e-7)
    middle = (values >= T**(-7 / 4)) & low
    reciprocal_amplitudes = reciprocal_sources[middle] / values[middle]
    return dict(observation_residual=float(np.max(np.abs(values * amplitudes - sources))),
                near_zero_modes=int(zero.sum()), near_zero_energy=float(amplitudes[zero] @ amplitudes[zero]),
                middle_reciprocal_energy=float(reciprocal_amplitudes @ reciprocal_amplitudes),
                favorable_energy=float(amplitudes @ amplitudes))


def replay(label, n, sign, kappa, gap_denominator):
    T = round(n ** (1 / 3))
    T += T**3 < n
    full_sign = CERT["expand"](list(map(int, sign)))
    column = [value.real for value in acb.dft(full_sign, inverse=True)]
    rows, reciprocal_rows, velocity = delayed_rows(n, full_sign, T)
    height = (arb(kappa) / (T * n)).sqrt()
    for sigma, row, reciprocal_row in zip((1, -1), rows, reciprocal_rows):
        inner, outer = masks(row, height)
        complement = np.ones(len(sign), dtype=bool)
        complement[outer] = False
        order = CERT["subgroup_witness"](n, sign, inner, sigma)
        # The upper bound on observation rank must use the largest possible complement.
        dimension_defect = int(np.count_nonzero(sign == sigma)) - max(0, len(sign) - len(inner) - 1)
        assert all(value > 0 for value in row)
        fixed_gap = not order and dimension_defect <= 0 and certifies_gap(
            n, column, outer, sigma, arb(1) / (gap_denominator * T)
        )
        diagnostics = {}
        if inner == outer and np.any(complement) and np.any(sign == sigma):
            diagnostics = actual_coefficients(n, sign, sigma, T, complement, row, reciprocal_row, velocity)
        print(json.dumps(dict(field=label, T=T, kappa=kappa, sign=sigma, support_even_size=len(outer),
                              ambiguous_sites=len(outer) - len(inner),
                              certified_lower=f"1/{gap_denominator * T}" if fixed_gap else None,
                              signed_nullity_lower=max(0, dimension_defect), subgroup_witness_order=order,
                              **diagnostics)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[53, 97, 401, 997, 1597, 4093, 8209])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[19, 31])
    parser.add_argument("--kappa", type=int, default=8)
    parser.add_argument("--gap-denominator", type=int, default=200)
    parser.add_argument("--precision", type=int, default=1536)
    args = parser.parse_args()
    if args.kappa <= 0 or args.gap_denominator <= 0 or args.precision < 64:
        parser.error("expected positive scale and gap denominator and at least 64 bits")
    ctx.prec = args.precision
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.kappa, args.gap_denominator)
    for root in args.square_roots:
        sign = CERT["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[: n // 2 + 1], args.kappa, args.gap_denominator)


if __name__ == "__main__":
    main()
