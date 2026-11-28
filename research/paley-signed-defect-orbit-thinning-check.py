"""Certify one inversion-orbit split at each exact endpoint at p=997."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
ENDPOINT = runpy.run_path(str(HERE / "paley-signed-defect-endpoint-gram-check.py"))
OVERLAP = ENDPOINT["OVERLAP"]
PROFILE = ENDPOINT["PROFILE"]
TRANSFORM = ENDPOINT["TRANSFORM"]


def replay(sign, side, endpoint, v, early, later, root_n):
    n = len(sign)
    (_, u_s, x_s, tau_s), (_, u_d, x_d, tau_d) = early, later
    m_s, m_d = tau_s / x_s, tau_d / x_d
    phi_s, phi_d, v_hat = [TRANSFORM(row, n, root_n) for row in (u_s, u_d, v)]
    allowed = [i for i, value in enumerate(sign) if value == side]
    z_s = {i: m_s * root_n * phi_s[i] for i in allowed}
    z_d = {i: m_d * root_n * abs(phi_d[i]) for i in allowed}
    early_cut, late_cut = arb(1) / 50, arb(1) / 5
    for values, cut in ((z_s, early_cut), (z_d, late_cut)):
        if not all(value < cut or value > cut for value in values.values()):
            raise ValueError("a joint mask decision is uncertain")
    mask = {i for i in allowed if z_s[i] > early_cut and z_d[i] > late_cut}
    if not mask or {(-i) % n for i in mask} != mask:
        raise ValueError("a nonempty even mask is required")
    representatives = sorted(i for i in mask if i <= (-i) % n)
    q_sites = [i for i in v if i != 0]
    q_weights = [v[i] for i in q_sites]
    harmonics, energies, overlaps, diagonals, residuals = [], [], [], [], []
    for i in representatives:
        size = 1 if (2 * i) % n == 0 else 2
        amplitude = size * phi_d[i] / root_n
        row = [amplitude * (arb.pi() * (2 * i * h % (2 * n)) / n).cos()
               for h in q_sites]
        energy = size * phi_d[i] * phi_d[i]
        overlap = z_s[i] * energy
        diagonal = root_n * sum(q * value * value for q, value in zip(q_weights, row))
        coefficient = (endpoint - 1 / root_n if size == 1 else
                       endpoint + v_hat[(2 * i) % n] - 2 / root_n)
        residuals.append(diagonal - coefficient * energy)
        harmonics.append(row)
        energies.append(energy)
        overlaps.append(overlap)
        diagonals.append(diagonal)

    total_energy = sum(energies)
    total_overlap = sum(overlaps)
    if not sum(diagonals) > total_energy / 4:
        raise ValueError("the finite orbit diagonal does not meet the chosen threshold")

    # Propose a split in floating point, then use the exact enclosures for all checks.
    generator = np.random.default_rng(997)
    signs = generator.choice([-1, 1], size=(512, len(representatives)))
    floating_overlaps = np.array([float(value.mid()) for value in overlaps])
    floating_harmonics = np.array([[float(value.mid()) for value in row] for row in harmonics])
    floating_q = np.array([float(value.mid()) for value in q_weights])
    balanced = np.abs(signs @ floating_overlaps) < float(total_overlap.mid()) / 2
    candidates = signs[balanced]
    if len(candidates) == 0:
        raise ValueError("no split proposal retains the two overlap fractions")
    objective = np.abs(candidates @ floating_harmonics) @ floating_q
    pattern = candidates[np.argmax(objective)]
    parts = [[k for k, bit in enumerate(pattern) if bit == branch] for branch in (1, -1)]
    retained = [sum(overlaps[k] for k in part) for part in parts]
    if not all(value > total_overlap / 4 for value in retained):
        raise ValueError("the proposed split did not certify its overlap fractions")
    samples = [[sum(harmonics[k][j] for k in part) for j in range(len(q_sites))]
               for part in parts]
    absolute = [sum(q * abs(value) for q, value in zip(q_weights, row)) for row in samples]
    chosen = max(range(2), key=lambda index: float(absolute[index].mid()))
    y = [u_d.get(h, 0) - value for h, value in zip(q_sites, samples[chosen])]
    positive = sum(q * value.max(arb(0)) for q, value in zip(q_weights, y))
    negative = sum(q * (-value).max(arb(0)) for q, value in zip(q_weights, y))
    if not (positive > 0 and negative > 0):
        raise ValueError("the exterior samples do not have both signs")
    root = sum((1 if (2 * representatives[k]) % n == 0 else 2)
               * phi_d[representatives[k]] for k in parts[chosen]) / root_n
    residuals.append(positive - negative - (endpoint - x_d + root))
    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-6"):
        raise ValueError(f"the orbit identities are unverified ({error})")
    return {
        "orbits": len(representatives),
        "retained_fraction": str(retained[chosen] / total_overlap),
        "diagonal_over_energy": str(sum(diagonals) / total_energy),
        "negative_over_root_energy": str(negative / total_energy.sqrt()),
        "positive_over_root_energy": str(positive / total_energy.sqrt()),
        "residual_upper": str(error),
    }


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    witnesses = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in witnesses if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    for side, denominator in ((1, 4096), (-1, 1024)):
        guess = float(theta[side][0]) / float(root_n) - 1 / (denominator * float(root_T))
        endpoint, v = ENDPOINT["certify_endpoint"](sign, side, guess, root_n)
        rows = [OVERLAP["SHIFTS"]["contact"](sign, side, endpoint - offset / root_T, root_n)
                for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side,
                          **replay(sign, side, endpoint, v, *rows, root_n)}), flush=True)
