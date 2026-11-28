"""Check the common sector coefficients of the two actual activation windows."""

import argparse
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np

ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def sector_coefficients(n, sign):
    kernel = ORBIT["kernel"](n, sign)
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    offsets = np.full(sign.size, 4 / (T * n))
    offsets[0] = 4
    counts = np.full(sign.size, 2)
    counts[[0, -1]] = 1
    z = np.zeros(sign.size)
    prefix_phi = np.zeros_like(z)
    prefix_z = np.zeros_like(z)
    delayed_phi = np.zeros_like(z)
    delayed_z = np.zeros_like(z)
    energy = 0.0
    for t in range(b):
        phi = np.sqrt(z * z + offsets)
        if t < T:
            weight = (1 - 2.0 ** (t - T)) / T
            prefix_phi += weight * phi
            prefix_z += weight * z
        if t >= a:
            delayed_phi += phi / (b - a)
            delayed_z += z / (b - a)
        z = (z + kernel(phi)) / 2
        energy = max(energy, (counts * z) @ z)

    def coset_masses(row, order):
        full = np.concatenate((row, row[-2:0:-1]))
        return full.reshape(-1, order).sum(axis=0) / full.sum()

    transform = ORBIT["evenfft"]
    orders = ORBIT["subgroup"](n, sign)
    for sigma, order in zip((1, -1), orders):
        f_row = (prefix_phi + sigma * prefix_z) / 2
        g_row = (delayed_phi + sigma * delayed_z) / 2
        f = transform(f_row)
        g = transform(g_row)
        product = (f / f[0]) * (g / g[0])
        assert np.max(np.abs(product)) <= 1 + 5e-10
        subgroup = slice(None, None, n // order)
        np.testing.assert_allclose(
            (counts[subgroup] @ product[subgroup]) / order,
            coset_masses(f_row, order) @ coset_masses(g_row, order),
            atol=5e-10,
        )
        for opposite in ((prefix_phi - sigma * prefix_z) / 2, (delayed_phi - sigma * delayed_z) / 2):
            opposite_transform = transform(opposite)
            normalized = opposite_transform[sign == sigma] / opposite_transform[0]
            forbidden_sq = counts[sign == sigma] @ (normalized * normalized)
            assert np.max(np.abs(coset_masses(opposite, order) - 1 / order)) <= sqrt(forbidden_sq / order) + 5e-10
        selection = sign == sigma
        yield sigma, T, energy, counts, selection, product, order


def check_field(label, n, sign, thresholds):
    for sigma, T, energy, counts, selection, product, order in sector_coefficients(n, sign):
        positive = np.maximum(product[selection], 0)
        total_positive = counts[selection] @ positive
        if total_positive > 0:
            cumulative = [counts[selection] @ (positive * (positive >= level)) / total_positive for level in thresholds]
            peak = np.max(positive)
        else:
            cumulative = [0] * len(thresholds)
            peak = 0.0
        print(f"{label:>9s}  {sigma:+2d}  {order:5d}  {energy / sqrt(T):9.6f}  {peak:11.8f}  "
              + "  ".join(f"{share:10.6f}" for share in cumulative))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[53, 997, 12553, 22769, 100049, 1000033])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 151, 313])
    parser.add_argument("--levels", nargs="+", type=float, default=[0.01, 0.05, 0.1, 0.5, 0.9])
    parser.add_argument("--subgroups-through", type=int)
    args = parser.parse_args()
    if any(not 0 < level < 1 for level in args.levels):
        parser.error("expected all levels strictly between zero and one")
    print("    field sign  order  E(b)/sqrt(T)        peak   " + "  ".join(f"share≥{level:<5g}" for level in args.levels))
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        check_field(str(p), n, sign, args.levels)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = sign.size
        check_field(f"{root}^2", n, sign[: n // 2 + 1], args.levels)
    if args.subgroups_through is not None:
        largest = [(0, 0), (0, 0)]
        tested = 0
        for p in range(5, args.subgroups_through + 1, 4):
            if ORBIT["prime"](p):
                n, sign = ORBIT["field"](p)
                orders = ORBIT["subgroup"](n, sign)
                largest = [max(previous, (order, p)) for previous, order in zip(largest, orders)]
                tested += 1
        print(f"{tested} primes: largest plus (order, p) {largest[0]}, largest minus {largest[1]}")


if __name__ == "__main__":
    main()
