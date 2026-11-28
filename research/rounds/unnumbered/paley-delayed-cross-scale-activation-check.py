"""Replay the cross-scale activation identities on positive-floor Paley orbits."""

import argparse
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np

ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def replay(n, sign, extended):
    kernel = ORBIT["kernel"](n, sign)
    T = round(n ** (1 / 3))
    T += T**3 < n
    if extended:
        h = 4 * T
        L = ceil(h ** (7 / 4))
    else:
        h = isqrt(T)
        L = 4 * T - h

    counts = np.full(sign.size, 2.0)
    counts[[0, -1]] = 1
    offsets = np.full(sign.size, 4 / (T * n))
    offsets[0] = 4
    W = (counts @ offsets) / 4

    def inner(left, right):
        return (counts * left) @ right

    def center(vector):
        return vector - (counts @ vector) / n

    z = np.zeros_like(offsets)
    filtered = np.zeros_like(z)
    early_activation = np.zeros_like(z)
    early_weighted_activation = np.zeros_like(z)
    early_weighted_state = np.zeros_like(z)
    early_state_sum = np.zeros_like(z)
    late_activation = np.zeros_like(z)
    late_state = np.zeros_like(z)
    weighted_mass_second_moment = 0.0
    weighted_speed_sq = 0.0
    early_energy_sum = 0.0
    max_energy = 0.0

    for t in range(h + L):
        phi = np.sqrt(z * z + offsets)
        velocity = (kernel(phi) - z) / 2
        next_z = z + velocity
        filtered = (filtered + phi) / 2
        if t < h:
            weight = 2 * (h - t) / (h * (h + 1))
            mass = (counts @ phi) / (2 * sqrt(n))
            early_activation += phi / h
            early_weighted_activation += weight * phi
            early_weighted_state += weight * z
            early_state_sum += next_z
            weighted_mass_second_moment += weight * mass**2
            weighted_speed_sq += weight * inner(velocity, velocity)
            energy = inner(next_z, next_z)
            early_energy_sum += energy
            max_energy = max(max_energy, energy)
            if t + 1 == h:
                prefix_state = next_z
                prefix_filter = filtered
        else:
            late_activation += phi / L
            late_state += z / L
        z = next_z

    early_velocity = 2 * early_state_sum / (h * (h + 1))
    late_velocity = (z - prefix_state) / L
    early_center = center(early_activation)
    late_center = center(late_activation)
    g_early = (counts @ early_weighted_activation) / (2 * sqrt(n))
    g_late = (counts @ late_activation) / (2 * sqrt(n))
    loss = W - g_early**2
    covariance = inner(early_center, late_center)
    contact = (
        inner(early_weighted_activation + early_weighted_state, late_activation - late_state)
        + inner(early_weighted_activation - early_weighted_state, late_activation + late_state)
    ) / 4
    displacement_contact = inner(h * early_velocity, late_state)
    late_cross = inner(early_weighted_state + 2 * early_velocity, late_velocity)
    kappa = 2 * h / (h + 1)
    bulk_counts = counts[1:]
    early_bulk = early_activation[1:] - (bulk_counts @ early_activation[1:]) / (n - 1)
    late_bulk = late_activation[1:] - (bulk_counts @ late_activation[1:]) / (n - 1)
    bulk_covariance = (bulk_counts * early_bulk) @ late_bulk
    root_correction = n / (n - 1) * early_center[0] * late_center[0]

    np.testing.assert_allclose(
        [2 * loss, contact, displacement_contact, covariance - bulk_covariance],
        [
            2 * early_energy_sum / (h * (h + 1))
            + weighted_speed_sq + 2 * (weighted_mass_second_moment - g_early**2),
            2 * g_early * g_late + displacement_contact / h + late_cross,
            kappa * covariance - 2 * inner(prefix_state, late_state) / (h + 1)
            - 2 * kappa * inner(early_center, kernel(late_velocity)),
            root_correction,
        ],
        rtol=5e-10,
        atol=5e-10,
    )
    np.testing.assert_allclose(
        h * kernel(early_velocity), kappa * early_center - 2 * center(prefix_filter) / (h + 1),
        rtol=5e-10, atol=5e-10,
    )
    np.testing.assert_allclose(
        kernel(late_state), late_center - 2 * kernel(late_velocity), rtol=5e-10, atol=5e-10,
    )
    assert max_energy / 8 <= h * loss + 5e-10
    assert 2 * W <= contact + 5e-10
    assert g_late**2 <= W + max_energy / (2 * L) + 5e-10
    assert h * loss <= displacement_contact + h * max_energy / (2 * L) + h * late_cross + 5e-10
    displacement = sqrt(inner(late_velocity, late_velocity))
    late_state_norm = sqrt(inner(late_state, late_state))
    error_root = (
        (h * (1 + 4 / (h + 1)) + 2 * kappa * (1 + 2 / h)) * displacement
        + 2 * late_state_norm / (h + 1)
    )
    if L >= 16 * h:
        assert h * loss <= 4 * max(0, covariance) + 16 * error_root**2 + 5e-10

    return h, L, max_energy / sqrt(T), h * loss / sqrt(T), bulk_covariance / sqrt(T)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[5, 53, 997, 1597, 12553, 22769, 1000033])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[7, 31, 151])
    parser.add_argument("--extended", action="store_true")
    args = parser.parse_args()
    print("field   h      L    E(h)/sqrt(T)    h*loss/sqrt(T)    bulk_cov/sqrt(T)")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        h, L, energy, loss, covariance = replay(n, sign, args.extended)
        print(f"{p:<8} {h:3} {L:6} {energy:15.8f} {loss:17.8f} {covariance:19.8f}")
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = full_sign.size
        h, L, energy, loss, covariance = replay(n, full_sign[: n // 2 + 1], args.extended)
        print(f"{root:<5}^2  {h:3} {L:6} {energy:15.8f} {loss:17.8f} {covariance:19.8f}")


if __name__ == "__main__":
    main()
