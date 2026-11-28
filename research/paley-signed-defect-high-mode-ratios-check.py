"""Replay the pointwise opposite-ratio formula and its root-free comparison."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
OVERLAP = runpy.run_path(str(HERE / "paley-signed-defect-physical-overlap-check.py"))
SHIFTS = OVERLAP["SHIFTS"]
PROFILE = OVERLAP["PROFILE"]
TRANSFORM = OVERLAP["TRANSFORM"]


def compare(sign, side, first, late, root_n, root_T):
    n = len(sign)
    q_s, u_s, x_s, tau_s = first
    _, u_d, x_d, tau_d = late
    m_s, m_d = tau_s / x_s, tau_d / x_d
    v_s = {i: -m_s * value for i, value in u_s.items() if i != 0}
    v_s.update(q_s)
    v_s[0] = arb(1)
    mean = sum(v_s.values()) / root_n
    phi_s, phi_d, v_hat = [TRANSFORM(row, n, root_n) for row in (u_s, u_d, v_s)]
    allowed = [i for i, value in enumerate(sign) if value == side]

    opposite_sum = {
        i: sum(v_hat[(i - l) % n] * phi_d[l]
               for l in allowed if sign[(i - l) % n] == -side)
        for i in allowed
    }
    q_product = {i: value * u_d.get(i, 0) for i, value in q_s.items()}
    u_product = {i: value * u_d.get(i, 0) for i, value in u_s.items()}
    q_hat, u_hat = [TRANSFORM(row, n, root_n) for row in (q_product, u_product)]
    error = {i: root_n * (q_hat[i] - m_s * u_hat[i]) for i in allowed}
    center = (1 + tau_s) * x_d
    residuals = [opposite_sum[i] - center + mean * phi_d[i] - error[i] for i in allowed]
    overlap_cap = (1 - m_s / m_d) * (arb(7) / 16) / root_T
    if not sum(q_product.values()) < overlap_cap:
        raise ValueError("the cross-contact overlap allowance is unverified")

    early_limit, late_limit = arb(1) / 50, arb(1) / 5
    z_s = {i: root_n * m_s * phi_s[i] for i in allowed}
    z_d = {i: root_n * m_d * phi_d[i] for i in allowed}
    if not all(z_s[i] > early_limit or z_s[i] < early_limit for i in allowed):
        raise ValueError("early mask membership is uncertain")
    if not all(abs(z_d[i]) > late_limit or abs(z_d[i]) < late_limit for i in allowed):
        raise ValueError("late mask membership is uncertain")
    high = {i for i in allowed if z_s[i] > early_limit and abs(z_d[i]) > late_limit}
    if not high or {(-i) % n for i in high} != high:
        raise ValueError("a nonempty even receiver mask is required")
    quiet = set()
    for i in allowed:
        j = (-i) % n
        if i < j and abs(z_d[i]) < late_limit / 2 and abs(z_d[j]) < late_limit / 2:
            quiet.update((i, j))
            if len(quiet) >= len(high):
                break
    if len(quiet) < len(high):
        raise ValueError("too few quiet modes for the root-free comparison")

    average = sum(phi_d[i] for i in high) / len(quiet)
    c = {i: phi_d[i] for i in high} | dict.fromkeys(quiet, -average)
    paired = sum(value * phi_d[i] for i, value in c.items())
    energy = sum(phi_d[i] ** 2 for i in high)
    ratio_sum = sum(value * opposite_sum[i] for i, value in c.items())
    residuals += [
        sum(c.values()),
        ratio_sum + mean * paired - sum(value * error[i] for i, value in c.items()),
    ]
    if not abs(paired - energy) < energy / 2:
        raise ValueError("the quiet-mode allowance is unverified")
    if not sum(abs(value) for value in c.values()) < 2 * root_n * m_d * energy / late_limit:
        raise ValueError("the first-norm allowance is unverified")
    maximum = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not maximum < arb("1e-6"):
        raise ValueError(f"the opposite-ratio identities are unverified ({maximum})")
    return {
        "receiver_count": len(high),
        "comparison_count": len(quiet),
        "ratio_sum_over_energy": str(ratio_sum / energy),
        "residual_upper": str(maximum),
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
    for side in (1, -1):
        lower = PROFILE["rational_ball"](theta[side][0]) / root_n
        upper = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lower.union(upper)
        rows = [SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
                for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side,
                          **compare(sign, side, *rows, root_n, root_T)}), flush=True)
