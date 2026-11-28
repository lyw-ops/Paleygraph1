"""Outward replay of the internal and external opposite-ratio formulas."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
ENDPOINT = runpy.run_path(str(HERE / "paley-signed-defect-endpoint-gram-check.py"))
OVERLAP = ENDPOINT["OVERLAP"]
PROFILE = ENDPOINT["PROFILE"]
TRANSFORM = ENDPOINT["TRANSFORM"]


def ratio_sum(sign, side, phi, opponent, receivers, donors):
    n = len(sign)
    return sum(phi[i] * phi[j] * opponent[(i - j) % n]
               for i in receivers for j in donors if sign[(i - j) % n] == -side)


def replay(sign, side, endpoint, v0, early, later, root_n):
    n = len(sign)
    q_s, u_s, x_s, tau_s = early
    _, u_d, x_d, tau_d = later
    m_s, m_d = tau_s / x_s, tau_d / x_d
    phi_s, phi_d = [TRANSFORM(row, n, root_n) for row in (u_s, u_d)]
    allowed = [i for i, value in enumerate(sign) if value == side]
    early_cut, late_cut = arb(1) / 50, arb(1) / 5
    z_s = {i: m_s * root_n * phi_s[i] for i in allowed}
    z_d = {i: m_d * root_n * abs(phi_d[i]) for i in allowed}
    for values, cutoff in ((z_s, early_cut), (z_d, late_cut)):
        if not all(value < cutoff or value > cutoff for value in values.values()):
            raise ValueError("a joint mask decision is uncertain")
    mask = {i for i in allowed if z_s[i] > early_cut and z_d[i] > late_cut}
    outside = set(allowed) - mask
    early_donors = {i for i in outside if abs(z_s[i]) > early_cut}
    if not all(abs(z_s[i]) < early_cut or abs(z_s[i]) > early_cut for i in outside):
        raise ValueError("an early-amplitude decision is uncertain")
    selected = acb.dft([phi_d[i] if i in mask else 0 for i in range(n)], inverse=True)
    if not all(value.imag.contains(0) for value in selected):
        raise ValueError("the selected mask is not certified even")
    w = [root_n * value.real for value in selected]
    y = [u_d.get(i, 0) - value for i, value in enumerate(w)]
    energy = sum(phi_d[i] * phi_d[i] for i in mask)
    signed_mass = sum(phi_d[i] for i in mask)

    v_s = {i: -m_s * value for i, value in u_s.items() if i != 0} | q_s | {0: arb(1)}
    q0 = {i: value for i, value in v0.items() if i != 0}
    means = (endpoint, sum(v_s.values()) / root_n)
    residuals = [root_n * w[0] - signed_mass]
    fractions = {}
    for label, mean, v, q, m, tau in (
        ("endpoint", means[0], v0, q0, arb(0), arb(0)),
        ("early", means[1], v_s, q_s, m_s, tau_s),
    ):
        opponent = TRANSFORM(v, n, root_n)
        internal = ratio_sum(sign, side, phi_d, opponent, mask, mask)
        external = ratio_sum(sign, side, phi_d, opponent, mask, outside)
        l_b = root_n * sum(value * w[i] * w[i] for i, value in q.items())
        l_out = root_n * sum(value * y[i] * y[i] for i, value in q.items())
        q_cross = root_n * sum(value * u_d.get(i, 0) * w[i] for i, value in q.items())
        root_part = (1 + tau) * root_n * w[0] * w[0]
        nonlinear_inside = m * root_n * sum(value * w[i] * w[i] for i, value in u_s.items())
        nonlinear_outside = m * root_n * sum(value * w[i] * y[i] for i, value in u_s.items())
        centered = external - (1 + tau) * x_d * signed_mass
        residuals += [
            internal - (l_b - mean * energy + root_part - nonlinear_inside),
            centered - (-l_b - root_part + q_cross - nonlinear_outside),
        ]
        if not l_out > l_b - 2 * abs(q_cross):
            raise ValueError("the complementary weighted-energy bound is unverified")
        if label == "endpoint":
            beta = early_cut / (m_s * root_n)
            early_block = ratio_sum(sign, side, phi_d, opponent, mask, early_donors)
            total_energy = sum(phi_d[i] * phi_d[i] for i in allowed)
            if not (l_b < endpoint * energy / (beta * beta) and
                    abs(early_block) < endpoint * (energy * total_energy).sqrt() /
                                       (2 * beta * beta)):
                raise ValueError("the endpoint Gram bounds are unverified")
        fractions[label] = {
            "internal_over_energy": str(internal / energy),
            "centered_external_over_energy": str(centered / energy),
        }

    maximum = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not maximum < arb("1e-6"):
        raise ValueError(f"the internal and external identities are unverified ({maximum})")
    return {"mask_size": len(mask), "samples": fractions, "residual_upper": str(maximum)}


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
        endpoint, v0 = ENDPOINT["certify_endpoint"](sign, side, guess, root_n)
        contacts = [OVERLAP["SHIFTS"]["contact"](sign, side, endpoint - offset / root_T, root_n)
                    for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side,
                          **replay(sign, side, endpoint, v0, *contacts, root_n)}), flush=True)
