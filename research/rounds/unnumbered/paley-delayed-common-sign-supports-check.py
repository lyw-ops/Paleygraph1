"""Replay the common sign partition for the actual activation factors."""

import argparse
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np

ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def replay(label, n, sign, kappa):
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    offsets = np.full(sign.size, 4 / (T * n))
    offsets[0] = 4
    counts = np.full(sign.size, 2)
    counts[[0, -1]] = 1
    K = ORBIT["kernel"](n, sign)
    transform = ORBIT["evenfft"]

    def inner(left, right):
        return (counts * left) @ right

    def center(row):
        return row - (counts @ row) / n

    z = np.zeros(sign.size)
    f = np.zeros((2, sign.size))
    g = np.zeros_like(f)
    lag_energy = 0.0
    for t in range(b):
        phi = np.sqrt(z * z + offsets)
        activations = np.stack((phi + z, phi - z)) / 2
        if t < T:
            f += ((1 - 2.0 ** (t - T)) / T) * activations
        if t >= a:
            g += activations / (b - a)
        lag_energy += inner(z, z)
        z = (z + K(phi)) / 2

    combined = f + g
    overlap = (counts[1:] * combined[0, 1:]) @ combined[1, 1:]
    assert overlap <= 4 / T + 8 * lag_energy / (9 * T**2) + 5e-10
    mask = combined >= kappa * combined[::-1]
    mask[:, 0] = True
    assert not np.any(mask[0, 1:] & mask[1, 1:])
    f_cut, g_cut = f * mask, g * mask
    mu_f, mu_g = (counts @ f[0]) / sqrt(n), (counts @ g[0]) / sqrt(n)
    covariance = inner(center(f.sum(axis=0)), center(g.sum(axis=0)))
    retained = 0.0
    error_bound = 0.0
    gap_values = []
    for k, sigma in enumerate((1, -1)):
        wrong = sign == -sigma

        def leakage(row):
            coeffs = transform(row)[wrong]
            return (counts[wrong] @ (coeffs * coeffs)) / n

        f_error = f[k] - f_cut[k]
        g_error = g[k] - g_cut[k]
        assert inner(f_error, f_error) + inner(g_error, g_error) <= kappa * overlap + 5e-10
        assert inner(f[k], g[k]) - inner(f_cut[k], g_cut[k]) <= kappa * overlap / 4 + 5e-10
        physical = inner(f_cut[k], g_cut[k])
        sector = sigma * inner(f_cut[k], K(g_cut[k])) + (counts @ f_cut[k]) * (counts @ g_cut[k]) / n
        retained += sector
        error_bound += kappa * overlap / 4 + 2 * sqrt(leakage(f_cut[k]) * leakage(g_cut[k]))
        error_bound += sqrt(leakage(f[k]) * inner(g[1 - k], g[1 - k]))
        error_bound += sqrt(leakage(g[1 - k]) * inner(f[k], f[k]))
        gap_values.append(T * leakage(f_cut[k]) / inner(center(f_cut[k]), center(f_cut[k])))
        assert abs(sector - physical) <= 2 * sqrt(leakage(f_cut[k]) * leakage(g_cut[k])) + 5e-10

    retained -= 2 * mu_f * mu_g
    assert abs(covariance - retained) <= error_bound + 5e-10

    missing_fractions = []
    bulk_mask = mask.copy()
    bulk_mask[:, 0] = False
    f_bulk, g_bulk = f * bulk_mask, g * bulk_mask
    for k, sigma in enumerate((1, -1)):
        f_hat = transform(f_cut[k]) / (sqrt(n) * mu_f)
        g_hat = transform(g_cut[1 - k]) / (sqrt(n) * mu_g)
        profile = transform(f_hat * g_hat)
        mean_loss_sq = (f_hat[0] * g_hat[0] - 1) ** 2
        dispersion = inner(profile - 1, profile - 1) / n
        f_wrong = sign == -sigma
        g_wrong = sign == sigma
        bound = mean_loss_sq + counts[f_wrong] @ (f_hat[f_wrong] ** 2)
        bound += counts[g_wrong] @ (g_hat[g_wrong] ** 2)
        assert dispersion <= bound + 5e-10

        bulk_f_hat = transform(f_bulk[k]) / (sqrt(n) * mu_f)
        bulk_g_hat = transform(g_bulk[1 - k]) / (sqrt(n) * mu_g)
        bulk_profile = transform(bulk_f_hat * bulk_g_hat)
        root_profile = (f_cut[k, 0] * g_cut[1 - k] + g_cut[1 - k, 0] * f_cut[k]) / (mu_f * mu_g)
        root_profile[0] -= f_cut[k, 0] * g_cut[1 - k, 0] / (mu_f * mu_g)
        np.testing.assert_allclose(profile - bulk_profile, root_profile, atol=5e-10)
        dispersion_bulk = inner(bulk_profile - 1, bulk_profile - 1) / n
        root_dispersion = inner(root_profile, root_profile) / n
        assert sqrt(dispersion_bulk) <= sqrt(dispersion) + sqrt(root_dispersion) + 5e-10
        carriers = transform(transform(bulk_mask[k].astype(float)) * transform(bulk_mask[1 - k].astype(float))) / n
        np.testing.assert_allclose(carriers, np.rint(carriers), atol=5e-7, rtol=0)
        missing = carriers < 0.5
        assert np.max(np.abs(bulk_profile[missing]), initial=0) <= 5e-10
        missing_fraction = counts[missing].sum() / n
        assert missing_fraction <= dispersion_bulk + 5e-10
        missing_fractions.append(missing_fraction)

    print(f"{label:>9s}  {kappa:5.1f} {T * overlap:11.7f} {covariance / sqrt(T):11.7f} "
          f"{retained / sqrt(T):11.7f} {gap_values[0]:11.7f} {gap_values[1]:11.7f} "
          f"{max(missing_fractions):11.7f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[53, 997, 12553, 22769, 100049, 1000033])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 151, 313, 997])
    parser.add_argument("--kappa", type=float, default=2)
    args = parser.parse_args()
    if not args.kappa > 1:
        parser.error("expected kappa greater than one")
    print("    field  kappa     T delta   covariance    retained   plus trial  minus trial     missing")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.kappa)
    for r in args.square_roots:
        sign = square_field_sign(r)
        n = sign.size
        replay(f"{r}^2", n, sign[: n // 2 + 1], args.kappa)


if __name__ == "__main__":
    main()
