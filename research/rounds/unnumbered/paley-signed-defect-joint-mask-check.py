"""Outward replay of the two-cutoff overlap and complementary samples."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
OVERLAP = runpy.run_path(str(HERE / "paley-signed-defect-physical-overlap-check.py"))
SHIFTS = OVERLAP["SHIFTS"]
PROFILE = OVERLAP["PROFILE"]
TRANSFORM = OVERLAP["TRANSFORM"]


def check_pair(sign, side, early, late, root_n):
    n = len(sign)
    q_s, u_s, x_s, tau_s = early
    q_d, u_d, x_d, tau_d = late
    m_s, m_d = tau_s / x_s, tau_d / x_d
    phi_s, phi_d = [TRANSFORM(row, n, root_n) for row in (u_s, u_d)]
    allowed = [i for i in range(n) if sign[i] == side]
    z_s = {i: root_n * m_s * phi_s[i] for i in allowed}
    z_d = {i: root_n * m_d * phi_d[i] for i in allowed}
    bulk_s, bulk_d = [sum(value ** 2 for i, value in row.items() if i != 0)
                      for row in (u_s, u_d)]
    bulk_distance = sum((u_s.get(i, 0) - u_d.get(i, 0)) ** 2 for i in range(1, n))
    cross_q = sum(value * u_s.get(i, 0) for i, value in q_d.items())
    residuals = [bulk_s - bulk_d - bulk_distance - 2 * (x_s - x_d + cross_q) / m_d]

    cutoff_counts = []
    for early_limit, late_limit in ((arb(1) / 4, arb(1)),
                                    (arb(1) / 50, arb(1) / 5)):
        if not all(z_s[i] > early_limit or z_s[i] < early_limit for i in allowed):
            raise ValueError("early mask membership is uncertain")
        if not all(abs(z_d[i]) > late_limit or abs(z_d[i]) < late_limit for i in allowed):
            raise ValueError("late mask membership is uncertain")
        joint = {i for i in allowed if z_s[i] > early_limit and abs(z_d[i]) > late_limit}
        low_d = [i for i in allowed if abs(z_d[i]) < late_limit]
        omitted = sum(z_s[i] * phi_d[i] ** 2 for i in low_d)
        bounded = late_limit / (root_n * m_d) * (
            sum(value ** 2 for value in z_s.values()) * sum(phi_d[i] ** 2 for i in allowed)
        ).sqrt()
        if not abs(omitted) < bounded:
            raise ValueError("the low-receiver estimate is unverified")
        cutoff_counts.append(len(joint))
        if not joint:
            continue

        inverse = acb.dft([phi_d[i] if i in joint else 0 for i in range(n)], inverse=True)
        if not all(value.imag.contains(0) for value in inverse):
            raise ValueError("the joint projection has an unverified imaginary part")
        w = {i: root_n * value.real for i, value in enumerate(inverse)}
        energy = sum(phi_d[i] ** 2 for i in joint)
        overlap = sum(z_s[i] * phi_d[i] ** 2 for i in joint)
        autocorrelation = OVERLAP["convolve"](w, w, n)
        residuals += [
            sum(value * autocorrelation[i] for i, value in q_s.items())
            - overlap + (1 + tau_s) * energy,
            sum(value * w[i] for i, value in q_d.items())
            - m_d * energy + (1 + tau_d) * w[0],
            sum(value ** 2 for value in w.values()) - energy,
            autocorrelation[0] - energy,
        ]
        cap = m_d * energy / late_limit
        if not all(abs(value) < cap for value in w.values()):
            raise ValueError("the height bound for the joint projection is unverified")

    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-6"):
        raise ValueError(f"the joint-mask identities are unverified ({error})")
    return {"joint_counts": cutoff_counts, "residual_upper": str(error)}


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    witnesses = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in witnesses if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    for side in (1, -1):
        lower = PROFILE["rational_ball"](theta[side][0]) / root_n
        upper = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lower.union(upper)
        contacts = [SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
                    for offset in (arb(1) / 16, arb(1) / 2)]
        result = check_pair(sign, side, *contacts, root_n)
        print(json.dumps({"prime": prime, "sign": side, **result}), flush=True)
