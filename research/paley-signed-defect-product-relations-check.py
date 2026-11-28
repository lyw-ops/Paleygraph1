"""Replay the weighted product and ratio tests on outward contact intervals."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
OVERLAP = runpy.run_path(str(HERE / "paley-signed-defect-physical-overlap-check.py"))
SHIFTS = OVERLAP["SHIFTS"]
PROFILE = OVERLAP["PROFILE"]
TRANSFORM = OVERLAP["TRANSFORM"]
CONVOLVE = OVERLAP["convolve"]


def collision(weights, n, degree):
    current = weights
    for _ in range(degree - 1):
        current = dict(enumerate(CONVOLVE(current, weights, n)))
    return sum(value ** 2 for value in current.values())


def inverse_real(weights, n, factor):
    inverse = acb.dft([weights.get(i, 0) for i in range(n)], inverse=True)
    if not all(value.imag.contains(0) for value in inverse):
        raise ValueError("an inverse moment expression has uncertain symmetry")
    return [factor * value.real for value in inverse]


def check_pair(sign, side, early, late, root_n):
    n = len(sign)
    q_s, u_s, x_s, tau_s = early
    _, u_d, _, tau_d = late
    m_s = tau_s / x_s
    m_d = tau_d / u_d[0]
    phi_s, phi_d = [TRANSFORM(row, n, root_n) for row in (u_s, u_d)]
    allowed = [i for i, value in enumerate(sign) if value == side]
    z_s = {i: root_n * m_s * phi_s[i] for i in allowed}
    z_d = {i: root_n * m_d * phi_d[i] for i in allowed}
    early_limit, late_limit = arb(1) / 50, arb(1) / 5
    if not all(z_s[i] > early_limit or z_s[i] < early_limit for i in allowed):
        raise ValueError("the early assignment to the joint mask is uncertain")
    if not all(abs(z_d[i]) > late_limit or abs(z_d[i]) < late_limit for i in allowed):
        raise ValueError("the late assignment to the joint mask is uncertain")
    mask = [i for i in allowed if z_s[i] > early_limit and abs(z_d[i]) > late_limit]
    signed = {i: phi_d[i] for i in mask}
    a = {i: abs(phi_d[i]) for i in mask}
    b = {i: value ** 2 for i, value in a.items()}
    energy = sum(b.values())
    j = sum(z_s[i] * b[i] for i in mask)
    w = inverse_real(signed, n, root_n)
    autocorrelation = inverse_real(b, n, n)
    norm_s, norm_d = (sum(value ** 2 for value in row.values()) for row in (u_s, u_d))
    residuals = [sum(value * autocorrelation[i] for i, value in q_s.items())
                 - j + (1 + tau_s) * energy]

    counts = {}
    for k in (2, 3):
        signed_count = collision(signed, n, k)
        absolute_count = collision(a, n, k)
        squared_count = collision(b, n, k)
        residuals += [
            (sum(value ** (2 * k) for value in w) * n ** (k - 1) - signed_count)
            / (1 + signed_count),
            (sum(value ** (2 * k) for value in autocorrelation) / n - squared_count)
            / (1 + squared_count),
        ]
        if not energy ** (2 * k) < norm_d * absolute_count:
            raise ValueError("the late Hölder bound is unverified")
        if not (j / (m_s * root_n)) ** (2 * k) < norm_s * squared_count:
            raise ValueError("the early Hölder bound is unverified")
        counts[str(k)] = str(absolute_count / energy ** k)

    gram_d = arb(0)
    gram_both = arb(0)
    for i in mask:
        for l in mask:
            ratio = (i - l) % n
            term = phi_d[i] * phi_d[l] * phi_d[ratio]
            gram_d += term
            gram_both += term * phi_s[ratio]
    contact_overlap = CONVOLVE(u_s, u_d, n)
    residuals += [
        root_n * sum(value * w[i] ** 2 for i, value in u_d.items()) - gram_d,
        sum(value * w[i] ** 2 for i, value in enumerate(contact_overlap)) - gram_both,
    ]
    if not (energy ** 2 < gram_d and (j / (m_s * root_n)) ** 2 < gram_both):
        raise ValueError("the ratio Jensen inequalities are unverified")
    error = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not error < arb("1e-6"):
        raise ValueError(f"the product or ratio identity is unverified ({error})")
    return {"size": len(mask), "relations": counts, "normalized_residual_upper": str(error)}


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
        print(json.dumps({"prime": prime, "sign": side,
                          **check_pair(sign, side, *contacts, root_n)}), flush=True)
