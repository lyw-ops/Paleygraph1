"""Outward checks of the mixed convolution on actual R221 contacts."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
SHIFTS = runpy.run_path(str(HERE / "paley-signed-defect-complement-shifts-check.py"))
PROFILE = SHIFTS["PROFILE"]


def unitary_transform(row, n, root_n):
    transformed = acb.dft([row.get(i, 0) for i in range(n)])
    if not all(value.imag.contains(0) for value in transformed):
        raise ValueError("the transform has an unverified imaginary component")
    return [value.real / root_n for value in transformed]


def check_contact(sign, side, q, u, mark, tau, root_n):
    n = len(sign)
    f = {i: value for i, value in u.items() if i != 0}
    multiplier = tau / mark
    mixed = dict.fromkeys(range(n), arb(0))
    for i, q_value in q.items():
        for j, f_value in f.items():
            mixed[(i + j) % n] += q_value * f_value

    q_hat = unitary_transform(q, n, root_n)
    f_hat = unitary_transform(f, n, root_n)
    mixed_hat = unitary_transform(mixed, n, root_n)
    allowed = [i for i, value in enumerate(sign) if value == side]
    z = {i: root_n * multiplier * f_hat[i] for i in allowed}
    residuals = [root_n * q_hat[i] - (z[i] - 1) for i in allowed]
    residuals += [mixed_hat[i] - (z[i] - 1) * f_hat[i] for i in allowed]
    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-9"):
        raise ValueError(f"the Fourier identities are unverified, with error bound {error}")

    clipped_energy = sum(f_hat[i] ** 2 * ((z[i] - 1) ** 2).min(arb(1)) for i in allowed)
    allowed_energy = sum(f_hat[i] ** 2 for i in allowed)
    fraction = clipped_energy / allowed_energy
    if not fraction > 0:
        raise ValueError("the clipped mixed energy has no positive lower bound")
    return {
        "fourier_error_upper": str(error),
        "clipped_energy_fraction": str(fraction),
    }


def check_transport(early, late, root_n, root_T, gap):
    _, u_s, x_s, tau_s = early
    _, u_t, x_t, tau_t = late
    m_s = tau_s / x_s
    m_t = tau_t / x_t
    endpoints = (u_s.keys() | u_t.keys()) - {0}
    action = root_n * sum((m_t * u_t.get(i, 0) - m_s * u_s.get(i, 0)) ** 2
                         for i in endpoints)
    allowance = root_n * (m_t - m_s) * gap / root_T
    if not allowance > action:
        raise ValueError("the discrete transport inequality is unverified")
    return str((allowance - action).lower())


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    offsets = (arb(3) / 4, arb(1))
    for side in (1, -1):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lo.union(hi)
        contacts = [SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
                    for offset in offsets]
        results = [check_contact(sign, side, *contact, root_n) for contact in contacts]
        print(json.dumps({
            "prime": prime,
            "sign": side,
            "offsets": ["3/4", "1"],
            "contacts": results,
            "discrete_action_slack_lower": check_transport(
                *contacts, root_n, root_T, offsets[1] - offsets[0]),
        }), flush=True)
