"""Outward replay of the negative exterior sample and the repair bound."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
ENDPOINT = runpy.run_path(str(HERE / "paley-signed-defect-endpoint-gram-check.py"))
OVERLAP = ENDPOINT["OVERLAP"]
PROFILE = ENDPOINT["PROFILE"]
TRANSFORM = ENDPOINT["TRANSFORM"]


def replay(sign, side, endpoint, v0, early, later, root_n):
    n = len(sign)
    q_s, u_s, x_s, tau_s = early
    _, u_d, x_d, tau_d = later
    m_s, m_d = tau_s / x_s, tau_d / x_d
    phi_s, phi_d = [TRANSFORM(row, n, root_n) for row in (u_s, u_d)]
    allowed = [i for i, value in enumerate(sign) if value == side]
    z_s = {i: m_s * root_n * phi_s[i] for i in allowed}
    z_d = {i: m_d * root_n * abs(phi_d[i]) for i in allowed}
    early_cut, late_cut = arb(1) / 50, arb(1) / 5
    for values, cutoff in ((z_s, early_cut), (z_d, late_cut)):
        if not all(value < cutoff or value > cutoff for value in values.values()):
            raise ValueError("a joint mask decision is uncertain")
    mask = {i for i in allowed if z_s[i] > early_cut and z_d[i] > late_cut}
    inverse = acb.dft([phi_d[i] if i in mask else 0 for i in range(n)], inverse=True)
    if not all(value.imag.contains(0) for value in inverse):
        raise ValueError("the selected projection is not certified even")
    w = [root_n * value.real for value in inverse]
    y = [u_d.get(i, 0) - value for i, value in enumerate(w)]
    energy = sum(phi_d[i] * phi_d[i] for i in mask)
    bulk = sum(value * value for i, value in u_d.items() if i != 0)
    root_gap = m_d * bulk
    cap = m_d * energy / late_cut
    if not all(abs(value) < cap for value in w):
        raise ValueError("the finite height allowance is unverified")

    q0 = {i: value for i, value in v0.items() if i != 0}
    residuals = []
    fractions = {}
    for label, q, m, tau in (("endpoint", q0, 0, 0), ("early", q_s, m_s, tau_s)):
        plus = sum(value * y[i].max(arb(0)) for i, value in q.items())
        minus = sum(value * (-y[i]).max(arb(0)) for i, value in q.items())
        mean = sum(value * y[i] for i, value in q.items())
        before = sum(value * u_d.get(i, 0) for i, value in q.items())
        residuals += [
            mean - plus + minus,
            before - mean - m * sum(value * w[i] for i, value in u_s.items())
            + (1 + tau) * w[0],
        ]
        sampled = root_n * sum(value * w[i] * w[i] for i, value in q.items())
        if not sampled < root_n * cap * (2 * minus + abs(mean) + before):
            raise ValueError("the exterior negative-sample upper bound is unverified")
        if label == "endpoint":
            added_mass = root_n * cap
            repaired = [(value + cap) / (1 + added_mass) for value in y]
            if not all(value > 0 for value in repaired):
                raise ValueError("the constant repair did not certify positivity")
            repaired_gap = endpoint - repaired[0]
            residuals.append(repaired_gap - sum(value * repaired[i] for i, value in q.items()))
            if not repaired_gap > plus / (1 + added_mass):
                raise ValueError("the finite one-sided repair bound is unverified")
        fractions[label] = {
            "negative_mass_over_root_gap": str(minus / root_gap),
            "positive_mass_over_root_gap": str(plus / root_gap),
        }

    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-6"):
        raise ValueError(f"the exterior identities are unverified ({error})")
    return {"mask_size": len(mask), "samples": fractions, "residual_upper": str(error)}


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
