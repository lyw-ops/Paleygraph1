"""Replay the weighted complementary sampling identities at p=997."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
SUPPORT = runpy.run_path(str(HERE / "paley-signed-defect-support-exit-certificate.py"))
PROFILE = SUPPORT["PROFILE"]


def rootless_basis(sign, side):
    n = len(sign)
    positions = np.flatnonzero(sign[:n // 2 + 1] == side)
    angles = (2 * np.pi / n) * np.outer(np.arange(n), positions)
    scales = np.sqrt(np.where(positions == n // 2, 1.0, 2.0) / n)
    sector = np.cos(angles) * scales
    rotation, _ = np.linalg.qr(sector[0, :, None], mode="complete")
    return sector @ rotation[:, 1:]


def check(sign, side, offset, endpoint, root_n, root_T):
    n = len(sign)
    mean = endpoint - offset / root_T
    defect, positive, _ = SUPPORT["certify_contact"](sign, side, mean)
    defect_sum = sum(defect.values())
    defect_energy = sum(value * value for value in defect.values())
    tau = (defect_energy + mean * defect_sum / root_n) / (1 - mean / root_n)
    multiplier = (tau + defect_sum) / root_n
    mark = tau / multiplier

    u = np.zeros(n)
    u[0] = float(mark.mid())
    for index, value in defect.items():
        u[index] = float((value / multiplier).mid())
    sample_sites = np.array(list(positive), dtype=int)
    q = np.array([float(positive[i].mid()) for i in sample_sites])
    root = np.fft.ifft(sign == side).real
    template = 1 / np.sqrt(n) + ((u[0] - 1 / np.sqrt(n)) / root[0]) * root
    residual = u - template
    basis = rootless_basis(sign, side)
    coordinates = basis.T @ residual
    sampling_weights = n**0.25 * np.sqrt(q)
    operator = sampling_weights[:, None] * basis[sample_sites]
    data = -sampling_weights * template[sample_sites]
    mass_vector = np.sqrt(q) / n**0.25
    left, singular, right = np.linalg.svd(operator, full_matrices=False)
    keep = singular > 1e-10
    positive_coordinates = left[:, keep].T @ data / singular[keep]
    recovered = right[keep].T @ positive_coordinates
    template_defect = np.dot(coordinates, coordinates)
    inverse_energy = np.dot(positive_coordinates, positive_coordinates)
    low = singular[keep]**2 <= 0.01
    low_energy = np.dot(positive_coordinates[low], positive_coordinates[low])
    first_moment = np.linalg.norm(operator.T @ mass_vector)**2
    second_moment = np.linalg.norm(operator @ (operator.T @ mass_vector))**2
    m = float(multiplier.mid())
    v = -m * u
    v[0] = 1
    v[sample_sites] = q
    favorable_positions = np.flatnonzero(sign == side)
    ratios = (favorable_positions[:, None] - favorable_positions[None, :]) % n
    transformed_v = np.fft.ifft(v, norm="ortho")
    transformed_residual = np.fft.ifft(residual, norm="ortho")[favorable_positions]
    opposite_ratios = np.where(sign[ratios] == -side, transformed_v[ratios], 0)
    ratio_pairing = np.vdot(transformed_residual, opposite_ratios @ transformed_residual)
    expected_pairing = (
        -float(mean.mid()) * template_defect
        - m * np.sqrt(n) * np.dot(u, residual**2)
        + np.dot(data, data)
    )

    errors = {
        "sector": np.linalg.norm(residual - basis @ coordinates),
        "sampling": np.linalg.norm(operator @ coordinates - data),
        "adjoint_mass": np.linalg.norm(operator.T @ mass_vector - m * coordinates),
        "mass_to_data": np.linalg.norm(operator @ (operator.T @ mass_vector) - m * data),
        "minimum_norm_reconstruction": np.linalg.norm(recovered - coordinates),
        "energy_from_inverse": abs(inverse_energy - template_defect),
        "energy_from_first_moment": abs(first_moment / m**2 - template_defect),
        "data_from_second_moment": abs(second_moment / m**2 - np.dot(data, data)),
        "opposite_ratio_pairing": abs(ratio_pairing - expected_pairing),
    }
    if max(errors.values()) > 1e-8:
        raise ValueError(f"weighted sampling replay discrepancy {errors}")
    return {
        "sign": side,
        "offset": str(offset),
        "even_rootless_dimension": basis.shape[1],
        "positive_sampling_orbits": len({min(i, n - i) for i in positive}),
        "smallest_numerically_positive_eigenvalue": float(singular[keep][-1]**2),
        "inverse_energy_fraction_at_eigenvalues_through_0.01": float(low_energy / inverse_energy),
        "data_energy": float(np.dot(data, data)),
        "template_residual_energy": float(template_defect),
        "maximum_replay_error": float(max(errors.values())),
    }


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    for side in (1, -1):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lo.union(hi)
        for offset in (arb(1) / 2, arb(3) / 4):
            print(json.dumps({"prime": prime, **check(sign, side, offset, endpoint, root_n, root_T)}))
