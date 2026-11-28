"""Check the pointwise forward overlap identity on certified R221 rows."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
MIXED = runpy.run_path(str(HERE / "paley-signed-defect-mixed-convolution-check.py"))
SHIFTS = MIXED["SHIFTS"]
PROFILE = MIXED["PROFILE"]
TRANSFORM = MIXED["unitary_transform"]


def convolve(left, right, n):
    values = [arb(0) for _ in range(n)]
    for i, left_value in left.items():
        for j, right_value in right.items():
            values[(i + j) % n] += left_value * right_value
    return values


def check_pair(sign, side, early_contact, late_contact, root_n):
    n = len(sign)
    q_s, u_s, x_s, tau_s = early_contact
    _, u_d, _, _ = late_contact
    m_s = tau_s / x_s
    q_overlap = convolve(q_s, u_d, n)
    contact_overlap = convolve(u_s, u_d, n)
    q_mean = sum(q_s.values()) / root_n
    h = [u_d.get(i, arb(0)) - 1 / root_n for i in range(n)]
    height = [value.max(arb(0)) for value in h]
    dip = [q_mean - value for value in q_overlap]
    excess = [value - 1 for value in contact_overlap]
    residuals = [l + m_s * c - (1 + tau_s) * value
                 for l, c, value in zip(dip, excess, h)]
    residuals += [sum(q_overlap) / n - q_mean, sum(contact_overlap) / n - 1]

    hat_s = TRANSFORM(u_s, n, root_n)
    hat_d = TRANSFORM(u_d, n, root_n)
    allowed = [i for i, value in enumerate(sign) if value == side]
    cubic = root_n * sum(hat_s[i] * hat_d[i] ** 2 for i in allowed)
    residuals.append((sum(a * b for a, b in zip(h, excess)) - cubic) / root_n)
    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-8"):
        raise ValueError(f"the centered physical and cubic identities are unverified ({error})")

    energy = sum(value ** 2 for value in height)
    dip_energy = sum(value * l.max(arb(0)).min(value)
                     for value, l in zip(height, dip))
    return_energy = sum(value * (m_s * c).max(arb(0)).min(value)
                        for value, c in zip(height, excess))
    if not dip_energy + return_energy > energy:
        raise ValueError("the clipped lower bound is unverified")

    quartic = sum(hat_d[i] ** 4 for i in allowed)
    return_upper = m_s * root_n * (
        (sum(value ** 2 for value in u_s.values()) * quartic).sqrt() + 2
    )
    if not return_energy < return_upper:
        raise ValueError("the finite fourth-moment overlap bound is unverified")

    return {
        "error_upper": str(error),
        "clipped_dip_fraction": str(dip_energy / energy),
        "clipped_overlap_fraction": str(return_energy / energy),
        "late_sector_fourth_moment": str(quartic),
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
    early, late = arb(1) / 16, arb(1) / 2
    for side in (1, -1):
        lower = PROFILE["rational_ball"](theta[side][0]) / root_n
        upper = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lower.union(upper)
        rows = [SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
                for offset in (early, late)]
        result = check_pair(sign, side, *rows, root_n)
        print(json.dumps({"prime": prime, "sign": side, "offsets": ["1/16", "1/2"],
                          **result}), flush=True)
