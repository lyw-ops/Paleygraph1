"""Certify the weighted negative level set for a finite orbit split."""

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
    phi_s, phi_d = [TRANSFORM(row, n, root_n) for row in (u_s, u_d)]
    allowed = [i for i, value in enumerate(sign) if value == side]
    early_cut, late_cut = arb(1) / 50, arb(1) / 5
    z_s = {i: root_n * tau_s / x_s * phi_s[i] for i in allowed}
    z_d = {i: root_n * tau_d / x_d * abs(phi_d[i]) for i in allowed}
    for values, cutoff in ((z_s, early_cut), (z_d, late_cut)):
        if not all(value < cutoff or value > cutoff for value in values.values()):
            raise ValueError("a joint mask decision is uncertain")
    mask = {i for i in allowed if z_s[i] > early_cut and z_d[i] > late_cut}
    if not mask or {(-i) % n for i in mask} != mask:
        raise ValueError("a nonempty even joint mask is required")
    reps = sorted(i for i in mask if i <= (-i) % n)
    q_sites = {i: value for i, value in v.items() if i != 0}
    q_weights = list(q_sites.values())
    q_mass = sum(q_weights)
    root_terms, overlaps, waves = [], [], []
    for i in reps:
        size = 1 if (2 * i) % n == 0 else 2
        root = size * phi_d[i] / root_n
        root_terms.append(root)
        overlaps.append(z_s[i] * size * phi_d[i] * phi_d[i])
        waves.append([root * (arb.pi() * (2 * i * h % (2 * n)) / n).cos() for h in q_sites])

    total_overlap = sum(overlaps)
    # This only proposes a split. The weighted level-set bound is checked with balls.
    generator = np.random.default_rng(997)
    signs = generator.choice([-1, 1], size=(512, len(reps)))
    j_values = np.array([float(value.mid()) for value in overlaps])
    a_values = np.array([[float(value.mid()) for value in row] for row in waves])
    weights = np.array([float(value.mid()) for value in q_weights])
    candidates = signs[np.abs(signs @ j_values) < float(total_overlap.mid()) / 2]
    if len(candidates) == 0:
        raise ValueError("no proposed split retains both overlap fractions")
    pattern = candidates[np.argmax(np.maximum(candidates @ a_values, 0) @ weights)]
    columns = list(zip(*waves))
    w = [sum(column) for column in columns]
    difference = [sum(bit * value for bit, value in zip(pattern, column)) for column in columns]
    parent = [u_d.get(i, 0) - value for i, value in zip(q_sites, w)]
    child = [u_d.get(i, 0) - (value + delta) / 2
             for i, value, delta in zip(q_sites, w, difference)]
    positive_difference = sum(q * value.max(arb(0)) for q, value in zip(q_weights, difference))
    contact_sample = sum(q * u_d.get(i, 0) for i, q in q_sites.items())
    z = positive_difference - 2 * contact_sample - sum(root_terms)
    if not z > 0:
        raise ValueError(f"the finite split does not certify a positive margin for sign {side}: {z}")
    height = z / (16 * q_mass)
    l_b = root_n * sum(q * value * value for q, value in zip(q_weights, w))
    l_r = root_n * sum(q * value * value for q, value in zip(q_weights, difference))
    target = z * z * root_n / (8 * l_b.max(l_r))
    child_overlap = sum(value for bit, value in zip(pattern, overlaps) if bit == 1)
    if not (child_overlap > total_overlap / 4 and
            total_overlap - child_overlap > total_overlap / 4):
        raise ValueError("the split did not certify both overlap fractions")

    parent_weights, child_weights = [
        [q for q, value in zip(q_weights, row) if -value > height]
        for row in (parent, child)
    ]
    parent_mass, child_mass = sum(parent_weights), sum(child_weights)
    if not (parent_mass > target or child_mass > target):
        raise ValueError("neither exterior certifies the weighted level-set bound")
    mean_error = sum(q * value for q, value in zip(q_weights, parent)) - (
        endpoint - x_d + sum(root_terms)
    )
    if not mean_error.contains(0) or not abs(mean_error).upper() < arb("1e-6"):
        raise ValueError("the parent mean identity is unverified")
    return {
        "mask_size": len(mask),
        "child_overlap_fraction": str(child_overlap / total_overlap),
        "height": str(height),
        "parent_sample_mass": str(parent_mass),
        "child_sample_mass": str(child_mass),
        "child_sample_sites": len(child_weights),
        "certified_lower_bound": str(target.lower()),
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
        contacts = [OVERLAP["SHIFTS"]["contact"](sign, side, endpoint - offset / root_T, root_n)
                    for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side,
                          **replay(sign, side, endpoint, v, *contacts, root_n)}), flush=True)
