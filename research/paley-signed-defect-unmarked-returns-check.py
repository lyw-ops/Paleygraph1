"""Check the unmarked constant sampling on two certified support intervals."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
SUPPORT = runpy.run_path(str(HERE / "paley-signed-defect-support-exit-certificate.py"))
PROFILE = SUPPORT["PROFILE"]


def contact(sign, side, mean, root_n):
    defect, positive, rooted = SUPPORT["certify_contact"](sign, side, mean)
    defect_sum = sum(defect.values())
    squared_defect = sum(value * value for value in defect.values())
    tau = (squared_defect + mean * defect_sum / root_n) / (1 - mean / root_n)
    m = (tau + defect_sum) / root_n
    x = tau / m
    rooted_inverse = sum(value * value for value in rooted.values())
    rooted_mass = (1 + sum(rooted.values())) / root_n
    homogeneous = (m / mean) * (x * rooted_mass - 1)
    mass_projection = rooted_mass**2 + (1 + rooted_inverse) * homogeneous
    normalized_positive = {i: value / (1 + tau) for i, value in positive.items()}
    return normalized_positive, m / (1 + tau), tau, rooted_inverse, mass_projection


def check(sign, side, early, late, endpoint, root_n, root_T):
    n = len(sign)
    q_early, c_early, tau_early, rooted, projection = contact(
        sign, side, endpoint - early / root_T, root_n
    )
    q_late, c_late, tau_late, rooted_late, projection_late = contact(
        sign, side, endpoint - late / root_T, root_n
    )
    if q_early.keys() != q_late.keys():
        raise ValueError("the proposed endpoints have different positive complements")
    delta_c = c_late - c_early
    if not delta_c > 0:
        raise ValueError("the normalized multiplier increase is unverified")

    sample = np.array(list(q_early))
    difference = np.array([float((q_late[i] - q_early[i]).mid()) for i in sample])
    projector = np.fft.ifft(sign == side).real
    gram = projector[(sample[:, None] - sample[None, :]) % n]
    data = np.full(len(sample), -1 / np.sqrt(n))
    values, vectors = np.linalg.eigh(gram)
    coordinates = vectors.T @ data
    keep = values > 1e-11
    inverse = np.sum(coordinates[keep]**2 / values[keep])
    affine_energy = (1 + rooted) / projection
    expected_delta = projection * (late - early) / (
        root_T * rooted * (1 + tau_early) * (1 + tau_late)
    )

    rho = 0.75
    floor = (1 - rho)**2 / (4 * rho)
    actual_floor_energy = np.sum(coordinates**2 / (values + floor))
    reflection = np.full(n, -1.0)
    reflection[sample] = 1
    constant = np.full(n, 1 / np.sqrt(n))
    state = constant.copy()
    series = 1.0
    for step in range(1, 129):
        state = reflection * (state.mean() - side * np.fft.ifft(sign * np.fft.fft(state)).real)
        series += rho**step * np.dot(constant, state)
    return_floor_energy = 2 / (1 - rho) * ((1 + rho) * series - 1)

    errors = {
        "mass_projection": abs(float(affine_energy.mid()) - 1 - inverse),
        "offset_projection": abs(float((projection - projection_late).mid())),
        "offset_rooted_inverse": abs(float((rooted - rooted_late).mid())),
        "normalized_multiplier": abs(float((delta_c - expected_delta).mid())),
        "unmarked_source": np.linalg.norm(gram @ difference - float(delta_c.mid()) * data),
        "mass_difference": abs(-difference.sum() / (np.sqrt(n) * float(delta_c.mid())) - inverse),
        "one_vector_return": abs(return_floor_energy - actual_floor_energy),
    }
    if max(errors.values()) > 1e-8:
        raise ValueError(f"unmarked sampling discrepancy {errors}")
    return {
        "sign": side,
        "offsets": [float(early.mid()), float(late.mid())],
        "positive_complement_size": len(sample),
        "affine_energy": str(affine_energy),
        "rooted_inverse": str(rooted),
        "normalized_multiplier_increase": str(delta_c),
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
    for side, early, late in ((1, 850, 860), (-1, 950, 960)):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lo.union(hi)
        result = check(sign, side, arb(early) / 1000, arb(late) / 1000, endpoint, root_n, root_T)
        print(json.dumps({"prime": prime, **result}))
