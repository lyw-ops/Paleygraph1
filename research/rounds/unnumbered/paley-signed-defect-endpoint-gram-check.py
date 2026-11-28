"""Certify both endpoint rows and replay their weighted Gram bounds."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent
PREFIX = runpy.run_path(str(HERE / "paley-signed-defect-endpoint-prefix-certificate.py"))
OVERLAP = runpy.run_path(str(HERE / "paley-signed-defect-physical-overlap-check.py"))
PROFILE = OVERLAP["PROFILE"]
TRANSFORM = OVERLAP["TRANSFORM"]


def certify_endpoint(sign, side, guess, root_n):
    n = len(sign)
    representatives = range(n // 2 + 1)
    defect, _, _, _, _ = PREFIX["TRANSPORT"]["contact"](sign, side, guess, 32768)
    support = {i for i in representatives if defect[i] > 1e-10}
    complement = [i for i in representatives if i not in support]
    opposite = [int(value == -side) for value in sign]
    if len(support) != sum(opposite[i] for i in representatives) or complement[0] != 0:
        raise ValueError("the proposed endpoint support has the wrong rank")
    kernel = [value.real for value in acb.dft(opposite, inverse=True)]

    def entry(i, j):
        return sum(kernel[(i - index) % n] for index in {j, (-j) % n})

    gram = arb_mat([[int(i == j) - entry(i, j) for j in complement] for i in complement])
    solution = gram.solve(arb_mat([[1 / root_n, int(i == 0)] for i in complement]))
    coefficient = solution[0, 0]
    if not coefficient > 0:
        raise ValueError("the endpoint mark coefficient is unverified")
    mass = 1 / coefficient
    rooted_bulk = [-sum(entry(i, j) * solution[k, 1] for k, j in enumerate(complement))
                   for i in support]
    if not all(value > 0 for value in rooted_bulk):
        raise ValueError("the matching same-sector row has uncertified positivity")

    v = {0: arb(1)}
    for k, i in enumerate(complement[1:], 1):
        value = mass * solution[k, 0]
        if not value > 0:
            raise ValueError("the opposite endpoint has uncertified positivity")
        v[i] = v[(-i) % n] = value
    if not (sum(v.values()) / root_n - mass).contains(0):
        raise ValueError("the endpoint mass has an inconsistent enclosure")
    return mass, v


def check_pair(sign, side, endpoint, v, rows, root_n):
    n = len(sign)
    (_, u_s, x_s, tau_s), (_, u_d, x_d, tau_d) = rows
    m_s, m_d = tau_s / x_s, tau_d / x_d
    phi_s, phi_d, v_hat = [TRANSFORM(row, n, root_n) for row in (u_s, u_d, v)]
    psi = [value / endpoint for value in v_hat]
    allowed = [i for i, value in enumerate(sign) if value == side]
    z_s = {i: root_n * m_s * phi_s[i] for i in allowed}
    z_d = {i: root_n * m_d * phi_d[i] for i in allowed}
    early, late = arb(1) / 50, arb(1) / 5
    if not all(z_s[i] > early or z_s[i] < early for i in allowed):
        raise ValueError("membership in the early mask is uncertain")
    if not all(abs(z_d[i]) > late or abs(z_d[i]) < late for i in allowed):
        raise ValueError("membership in the late mask is uncertain")
    mask = [i for i in allowed if z_s[i] > early and abs(z_d[i]) > late]
    weights = {i: phi_d[i] ** 2 for i in mask}
    energy_d = sum(weights.values())
    energy_s = sum(phi_s[i] ** 2 for i in mask)
    ratio_square = sum(phi_s[i] ** 2 * weights[j] * psi[(i - j) % n] ** 2
                       for i in mask for j in mask)
    if not (ratio_square < energy_s and ratio_square < energy_d):
        raise ValueError("the mixed endpoint Gram inequality is unverified")

    transform = acb.dft([weights.get(i, 0) / energy_d for i in range(n)], inverse=True)
    if not all(value.imag.contains(0) for value in transform):
        raise ValueError("the mask is not certified even")
    phase = [n * value.real for value in transform]
    samples = [sum(value * phase[(i - shift) % n] ** 2 for i, value in v.items())
               / (endpoint * root_n) for shift in range(n)]
    if not all(value * energy_d < 1 for value in samples):
        raise ValueError("a translated phase inequality is unverified")

    gap = TRANSFORM({i: value * u_d.get(i, 0) for i, value in v.items() if i != 0}, n, root_n)
    residuals = [phi_d[i] * psi[i] - int(i == 0) for i in range(n)]
    residuals += [
        sum(v_hat[(i - j) % n] * phi_d[j] for j in allowed if sign[(i - j) % n] == -side)
        - x_d + endpoint * phi_d[i] - root_n * gap[i]
        for i in allowed
    ]
    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-6"):
        raise ValueError(f"the exact endpoint Fourier identities are unverified ({error})")
    return {
        "mask_size": len(mask),
        "normalized_ratio_sample": str(ratio_square / energy_s.min(energy_d)),
        "max_scaled_phase_sample_upper": str(max((value * energy_d).upper() for value in samples)),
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
        endpoint, v = certify_endpoint(sign, side, guess, root_n)
        rows = [OVERLAP["SHIFTS"]["contact"](sign, side, endpoint - offset / root_T, root_n)
                for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side, "endpoint": str(endpoint),
                          **check_pair(sign, side, endpoint, v, rows, root_n)}), flush=True)
