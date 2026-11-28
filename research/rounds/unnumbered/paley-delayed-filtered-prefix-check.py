"""Replay the filtered-prefix contact identity inside the original horizon."""

import argparse
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np

ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def replay(n, sign, h, a, b, T):
    kernel = ORBIT["kernel"](n, sign)
    counts = np.full(sign.size, 2.0)
    counts[[0, -1]] = 1
    offsets = np.full(sign.size, 4 / (T * n))
    offsets[0] = 4
    W = (counts @ offsets) / 4
    L = b - a
    kappa = 2 * h / (h + 1)

    def inner(left, right):
        return (counts * left) @ right

    def sq(vector):
        return inner(vector, vector)

    def center(vector):
        return vector - (counts @ vector) / n

    z = np.zeros_like(offsets)
    F = np.zeros_like(z)
    filtered_mean = np.zeros_like(z)
    prefix_phi = np.zeros_like(z)
    prefix_state = np.zeros_like(z)
    prefix_velocity = np.zeros_like(z)
    triangular_phi = np.zeros_like(z)
    triangular_state = np.zeros_like(z)
    delayed_phi = np.zeros_like(z)
    delayed_state = np.zeros_like(z)
    late_mass_second_moment = 0.0
    late_kinetic = 0.0
    prefix_max_energy = 0.0
    max_energy = 0.0

    for t in range(b):
        phi = np.sqrt(z * z + offsets)
        velocity = (kernel(phi) - z) / 2
        F = (F + phi) / 2
        next_z = z + velocity
        energy = sq(next_z)
        max_energy = max(max_energy, energy)
        if t < h:
            omega = 2 * (h - t) / (h * (h + 1))
            beta = (1 - 2.0 ** (t - h)) / h
            filtered_mean += F / h
            prefix_phi += beta * phi
            prefix_state += beta * z
            prefix_velocity += beta * velocity
            triangular_phi += omega * phi
            triangular_state += omega * z
            prefix_max_energy = max(prefix_max_energy, energy)
        if t == a:
            start = z
        if t >= a:
            delayed_phi += phi / L
            delayed_state += z / L
            late_kinetic += sq(velocity)
            late_mass_second_moment += ((counts @ phi) / (2 * sqrt(n))) ** 2 / L
        z = next_z

    np.testing.assert_allclose(filtered_mean, prefix_phi, rtol=5e-10, atol=5e-10)
    early_mass = (counts @ triangular_phi) / (2 * sqrt(n))
    late_mass = (counts @ delayed_phi) / (2 * sqrt(n))
    Y = h * (W - early_mass**2)
    covariance = inner(center(prefix_phi), center(delayed_phi))
    contact_slack = (inner(triangular_phi, delayed_phi) - inner(triangular_state, delayed_state)) / 2 - 2 * W
    distance_start = sq(start - triangular_state)
    distance_end = sq(z - triangular_state)
    variance = late_mass_second_moment - late_mass**2
    predicted = (
        Y + h * (distance_end - distance_start + late_kinetic) / (2 * L)
        + h * (variance + (early_mass - late_mass)**2 + contact_slack)
    )
    np.testing.assert_allclose(kappa * covariance, predicted, rtol=5e-10, atol=5e-10)
    assert contact_slack >= -5e-10
    assert prefix_max_energy <= 8 * Y + 5e-10
    distance_factor = 2 if a == h else 4
    assert distance_start <= distance_factor * Y + 5e-10
    assert (1 - distance_factor * h / (2 * L)) * Y <= kappa * covariance + 5e-10
    if h == T:
        assert max_energy <= 16 * prefix_max_energy + 5e-10

    def transform(vector):
        return ORBIT["evenfft"](vector) / sqrt(n)

    f_total, g_total = transform(prefix_phi), transform(delayed_phi)
    selected = sign != 0
    sign_covariances = []
    coordinate_errors = np.zeros_like(z)
    velocity_bound = sqrt(prefix_max_energy) / h
    assert sq(prefix_velocity) <= velocity_bound**2 + 5e-10
    delayed_velocity = (z - start) / L
    for sigma in (1, -1):
        f = transform((prefix_phi + sigma * prefix_state) / 2)
        g = transform((delayed_phi + sigma * delayed_state) / 2)
        own = sign == sigma
        wrong = sign == -sigma
        np.testing.assert_allclose(f[wrong], -sigma * transform(prefix_velocity)[wrong], atol=5e-10)
        np.testing.assert_allclose(g[wrong], -sigma * transform(delayed_velocity)[wrong], atol=5e-10)
        sign_covariances.append((counts[own] * f[own]) @ g[own])
        coordinate_errors[own] = np.abs(f_total[own] * g_total[own] - f[own] * g[own])

    np.testing.assert_allclose(covariance, (counts[selected] * f_total[selected]) @ g_total[selected], atol=5e-10)
    error_bound = velocity_bound * sqrt(sq(center(delayed_phi))) + sqrt(sq(prefix_phi)) * sqrt(sq(delayed_velocity))
    assert (counts @ coordinate_errors) <= error_bound + 5e-10
    return np.array([max_energy, covariance, *sign_covariances]) / sqrt(T), abs(kappa * covariance - predicted)


def check_field(label, n, sign):
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    for h in sorted({a, T}):
        values, residual = replay(n, sign, h, a, b, T)
        print(f"{label:>9} {h:4d}  " + "  ".join(f"{value:11.7f}" for value in values) + f"  {residual:.2e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[5, 53, 997, 12553, 22769, 100049, 1000033])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[31, 151, 313])
    args = parser.parse_args()
    print("    field    h  E(b)/sqrt(T)   C/sqrt(T)   plus sector  minus sector  residual")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        check_field(str(p), n, sign)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = full_sign.size
        check_field(f"{root}^2", n, full_sign[: n // 2 + 1])


if __name__ == "__main__":
    main()
