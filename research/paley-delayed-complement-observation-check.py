"""Check complement formulas and compatible-band observation on real trajectories."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.linalg import eigh
from scipy.optimize import brentq, nnls

ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def expand(row):
    return np.concatenate((row, row[-2:0:-1]))


def cone_formulas(n, sign, sigma, complement):
    indices = np.arange(n // 2 + 1)
    counts = np.full(len(indices), 2)
    counts[[0, -1]] = 1
    weights = np.sqrt(counts)
    dc = weights / sqrt(n)
    basis = np.cos(2 * np.pi * np.outer(indices, indices) / n) * np.outer(weights, weights) / sqrt(n)
    center = np.eye(len(indices)) - np.outer(dc, dc)
    C = complement[:len(indices)]
    S = ~C
    V = basis[:, sign == sigma]
    W = basis[:, sign == -sigma]
    if not V.shape[1] or not np.any(C):
        return False
    sample = V[C]
    cc = weights[C]
    sample = sample - np.outer(cc, cc @ sample) / (cc @ cc)
    P = W[S] @ W[S].T
    signed_gap = eigh(P, center[np.ix_(S, S)], eigvals_only=True, subset_by_index=[0, 0])[0]
    observed_gap = eigh(sample.T @ sample, eigvals_only=True, subset_by_index=[0, 0])[0]
    np.testing.assert_allclose(signed_gap, observed_gap, atol=5e-10)

    coefficient = np.cos(np.arange(V.shape[1], dtype=float))
    orthonormal_row = V @ (coefficient / np.linalg.norm(coefficient))
    row = orthonormal_row / weights
    _, distance = nnls(center[:, S], orthonormal_row)

    def derivative(shift):
        return counts[C] @ (shift - row[C]) + counts[S] @ np.maximum(shift - row[S], 0)

    shift = brentq(derivative, float(row.min()), float(row.max()))
    cost = counts[C] @ ((row[C] - shift) ** 2) + counts[S] @ (np.maximum(shift - row[S], 0) ** 2)
    np.testing.assert_allclose(distance**2, cost, atol=5e-10)
    return True


def check_band(n, order, reps, complement, opposite, mass, observed_coefficients):
    step = n // order
    positions = (np.array(reps)[:, None] + step * np.arange(order)).ravel()[1:]
    M_star = step * mass / sqrt(n)
    Q_star = 0.0
    for b in range(order):
        indices = np.arange(b, n, order)
        retained = indices[complement[indices]]
        harmonics = np.exp((2j * np.pi / n) * np.outer(retained, reps))
        weight = opposite[retained]
        gram = harmonics.conj().T @ (weight[:, None] * harmonics)
        assert np.linalg.eigvalsh(gram)[0] >= M_star / 2 - 5e-10
        Q_star = max(Q_star, weight @ weight)
    gram = observed_coefficients[(positions[:, None] - positions) % n] / n
    local_mean = observed_coefficients[positions] / sqrt(n)
    observed_gram = gram - np.outer(local_mean, local_mean.conj()) / np.count_nonzero(complement)
    lower = mass**2 / (4 * len(reps) * order * Q_star)
    observed = np.linalg.eigvalsh(observed_gram)[0]
    assert observed >= lower - 5e-10
    return observed / lower


def band_tests(n, sign, sigma, complement, opposite, velocity_norm, T, ratio):
    mass = opposite.sum() / sqrt(n)
    observed_coefficients = np.fft.fft(complement.astype(float))
    tested, multi, largest_size = 0, 0, 0
    minimum_ratio = np.inf
    for order in range(1, min(n, 32) + 1):
        if n % order:
            continue
        step = n // order
        band_signs = sign.reshape(order, step)
        if not np.all(band_signs[1:, 0] == sigma):
            continue
        rho = (sqrt(order) * velocity_norm + 1 / sqrt(T * ratio) + order * opposite[0] / sqrt(n)) / mass
        if rho > 0.5:
            continue
        eligible = np.all(band_signs == sigma, axis=0)
        reps = [0]
        max_bands = min(4, int(0.5 / rho))
        for x in np.flatnonzero(eligible):
            if len(reps) >= max_bands:
                break
            if all(eligible[(x - y) % step] for y in reps):
                reps.append(int(x))
        dimension = order * len(reps) - 1
        if not dimension:
            continue
        factor = check_band(n, order, reps, complement, opposite, mass, observed_coefficients)
        tested += 1
        multi += len(reps) > 1
        largest_size = max(largest_size, dimension)
        minimum_ratio = min(minimum_ratio, factor)

    mixed_ratios = 0
    rho = (velocity_norm + 1 / sqrt(T * ratio) + opposite[0] / sqrt(n)) / mass
    allowed = np.flatnonzero(sign == sigma)
    if len(allowed) and 3 * rho <= 0.5:
        first = int(allowed[0])
        incompatible = allowed[sign[(allowed - first) % n] == -sigma]
        leakage = np.abs(np.fft.fft(opposite)) / opposite.sum()
        for second in incompatible:
            if 3 * rho + leakage[(second - first) % n] <= 0.5:
                check_band(n, 1, [0, first, int(second)], complement, opposite, mass, observed_coefficients)
                mixed_ratios = 1
                break
    return tested, multi, largest_size, minimum_ratio if tested else None, mixed_ratios


def replay(label, n, sign, ratio):
    T = round(n ** (1 / 3))
    T += T**3 < n
    b = 4 * T
    kernel = ORBIT["kernel"](n, sign)
    height = (ratio - 1) / sqrt(ratio * T * n)
    offsets = np.full(sign.size, 4 / (T * n))
    offsets[0] = 4
    z = np.zeros_like(offsets)
    full_sign = expand(sign)
    for t in range(b):
        phi = np.sqrt(z * z + offsets)
        velocity = (kernel(phi) - z) / 2
        if t in {T, b - 1}:
            for sigma in (1, -1):
                complement = expand(sigma * z < height)
                complement[0] = False
                opposite = expand((phi - sigma * z) / 2)
                norm_velocity = sqrt(ORBIT["sq"](velocity))
                count, multi, largest, factor, mixed = band_tests(
                    n, full_sign, sigma, complement, opposite, norm_velocity, T, ratio
                )
                cone = cone_formulas(n, sign, sigma, complement) if n <= 500 else False
                print(json.dumps(dict(field=label, time=t, sign=sigma, band_tests=count, multiband_tests=multi,
                                      largest_dimension=largest, smallest_observed_over_lower=factor,
                                      mixed_ratio_test=mixed, cone_formulas_checked=cone)), flush=True)
        z = z + velocity


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[97, 401, 997, 12553, 100049])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 151])
    parser.add_argument("--ratio", type=int, default=8)
    args = parser.parse_args()
    if args.ratio <= 1:
        parser.error("expected ratio greater than one")
    for prime in args.primes:
        if not ORBIT["prime"](prime):
            parser.error(f"expected a prime congruent to 1 mod 4, got {prime}")
        n, sign = ORBIT["field"](prime)
        replay(str(prime), n, sign, args.ratio)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = sign.size
        replay(f"{root}^2", n, sign[:n // 2 + 1], args.ratio)


if __name__ == "__main__":
    main()
