"""Replay the finite inverse-energy formula and marked renewal at p=997."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
SUPPORT = runpy.run_path(str(HERE / "paley-signed-defect-support-exit-certificate.py"))
PROFILE = SUPPORT["PROFILE"]


def check(sign, side, offset, endpoint, root_n, root_T, depth):
    n = len(sign)
    mean = endpoint - offset / root_T
    defect, positive, _ = SUPPORT["certify_contact"](sign, side, mean)
    defect_sum = sum(defect.values())
    defect_energy = sum(value * value for value in defect.values())
    tau = (defect_energy + mean * defect_sum / root_n) / (1 - mean / root_n)
    multiplier = (tau + defect_sum) / root_n
    m = float(multiplier.mid())
    u = np.zeros(n)
    u[0] = float((tau / multiplier).mid())
    for index, value in defect.items():
        u[index] = float((value / multiplier).mid())
    q = np.zeros(n)
    for index, value in positive.items():
        q[index] = float(value.mid())

    root = np.fft.ifft(sign == side).real
    root_direction = root / np.sqrt(root[0])
    template_coordinates = np.array([1.0, (u[0] - n**-0.5) / np.sqrt(root[0])])
    template_basis = np.column_stack((np.full(n, n**-0.5), root_direction))
    template = template_basis @ template_coordinates
    energy = np.linalg.norm(u - template)**2

    cap = 2.0
    scale = 1 + cap
    scaled_weights = (q > 0) + np.minimum(np.sqrt(n) * q, cap)
    weights = scaled_weights / np.sqrt(n)
    first = np.sqrt(scaled_weights / scale)
    second = np.sqrt(1 - first**2)
    lift = np.concatenate((first, second))
    lifted_basis = np.vstack((template_basis, np.zeros_like(template_basis)))
    marked = lifted_basis[:, 1]

    def sampling_reflection(vector):
        top, bottom = np.split(vector, 2)
        projected = first * top + second * bottom
        return 2 * lift * np.tile(projected, 2) - vector

    def base_step(vector):
        top, bottom = np.split(vector, 2)
        reflected = top.mean() - side * np.fft.ifft(sign * np.fft.fft(top)).real
        return sampling_reflection(np.concatenate((reflected, bottom)))

    def step(vector):
        return base_step(vector - 2 * np.dot(marked, vector) * marked)

    data = -n**0.25 * np.sqrt(weights) * template
    mass = np.zeros(n)
    np.divide(q, n**0.25 * np.sqrt(weights), out=mass, where=weights > 0)
    lifted_data = lift * np.tile(data, 2)
    lifted_mass = lift * np.tile(mass, 2)
    running = np.zeros_like(lifted_data)
    current = lifted_data.copy()
    fejer = 0.0
    for length in range(1, depth):
        running += current
        fejer += (depth - length) * np.dot(running, running)
        current = step(current)
    fejer *= 4 / (scale * depth**2)
    returned_mass = lifted_mass.copy()
    for _ in range(depth):
        returned_mass = step(returned_mass)
    remainder = scale * np.linalg.norm(returned_mass - lifted_mass)**2 / (4 * m**2 * depth**2)

    base_matrices = [np.eye(2)]
    columns = lifted_basis.copy()
    for _ in range(depth - 1):
        columns = np.column_stack([base_step(column) for column in columns.T])
        base_matrices.append(lifted_basis.T @ columns)
    marked_matrices = [np.eye(2)]
    for j in range(1, depth):
        correction = sum(np.outer(base_matrices[j - i][:, 1], marked_matrices[i][1, :])
                         for i in range(j))
        marked_matrices.append(base_matrices[j] - 2 * correction)
    template_returns = np.array([
        template_coordinates @ matrix @ template_coordinates for matrix in marked_matrices
    ])
    data_returns = (
        2 * template_returns[:-1]
        + np.concatenate((template_returns[1:2], template_returns[:-2]))
        + template_returns[1:]
    ) * (scale / 4)
    lag = np.arange(depth - 1)
    coefficients = (depth - lag)**3 - (depth - lag)
    renewal_fejer = 2 / (3 * scale * depth**2) * (
        np.dot(coefficients, 2 * data_returns) - coefficients[0] * data_returns[0]
    )

    rho = 0.75
    floor = scale * (1 - rho)**2 / (4 * rho)
    base_resolvent = np.tensordot(rho**np.arange(depth), base_matrices, axes=1)
    denominator = 2 * base_resolvent[1, 1] - 1
    marked_resolvent = base_resolvent - (
        2 * np.outer(base_resolvent[:, 1] - np.array([0, 1]), base_resolvent[1, :])
        / denominator
    )
    abel = 2 / (1 - rho) * (
        (1 + rho) * (template_coordinates @ marked_resolvent @ template_coordinates)
        - np.dot(template_coordinates, template_coordinates)
    )
    sites = np.flatnonzero(q)
    rootless = root[(sites[:, None] - sites[None, :]) % n] - np.outer(
        root_direction[sites], root_direction[sites]
    )
    masked_weights = n**0.25 * np.sqrt(weights[sites])
    gram = rootless * np.outer(masked_weights, masked_weights)
    regularized = np.dot(data[sites], np.linalg.solve(gram + floor * np.eye(len(sites)), data[sites]))

    inverse_error = abs(energy - fejer - remainder)
    renewal_error = abs(fejer - renewal_fejer)
    abel_error = abs(abel - regularized)
    if max(inverse_error, renewal_error, abel_error) > 1e-9:
        raise ValueError(f"Return replay discrepancies {inverse_error}, {renewal_error}, {abel_error}")
    return {
        "sign": side,
        "offset": float(offset.mid()),
        "depth": depth,
        "energy": float(energy),
        "fejer_energy": float(fejer),
        "exact_remainder_formula": float(remainder),
        "uniform_remainder_bound": float(scale * np.dot(mass, mass) / (m**2 * depth**2)),
        "inverse_error": float(inverse_error),
        "renewal_error": float(renewal_error),
        "positive_floor_error": float(abel_error),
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
            print(json.dumps({"prime": prime, **check(sign, side, offset, endpoint, root_n, root_T, 128)}))
