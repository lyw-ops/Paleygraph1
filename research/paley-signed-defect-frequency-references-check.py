"""Replay weighted frequency reference bounds with two exact endpoint rows."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
ENDPOINT = runpy.run_path(str(HERE / "paley-signed-defect-endpoint-gram-check.py"))
OVERLAP = ENDPOINT["OVERLAP"]
PROFILE = ENDPOINT["PROFILE"]
TRANSFORM = ENDPOINT["TRANSFORM"]


def opposite_references(sign, side):
    n = len(sign)
    references = [0]
    for a in range(1, n):
        if all(sign[(a - b) % n] == -side and sign[(b - a) % n] == -side
               for b in references):
            references.append(a)
    return references


def replay(sign, side, endpoint, v, contacts, root_n):
    n = len(sign)
    (_, u_s, x_s, tau_s), (_, u_d, x_d, tau_d) = contacts
    m_s, m_d = tau_s / x_s, tau_d / x_d
    phi_s, phi_d, v_hat = [TRANSFORM(row, n, root_n) for row in (u_s, u_d, v)]
    psi = [value / endpoint for value in v_hat]
    allowed = [i for i, value in enumerate(sign) if value == side]
    z_s = {i: m_s * root_n * phi_s[i] for i in allowed}
    z_d = {i: m_d * root_n * abs(phi_d[i]) for i in allowed}
    early, low, high = arb(1) / 50, arb(1) / 5, arb(2) / 5
    for values, limits in ((z_s, (early,)), (z_d, (low, high))):
        if not all(value < limit or value > limit for value in values.values()
                   for limit in limits):
            raise ValueError("mask membership is uncertain")
    mask = [i for i in allowed if z_s[i] > early and low < z_d[i] < high]
    references = opposite_references(sign, side)
    energy = sum(phi_d[i] * phi_d[i] for i in mask)
    if not energy > 0:
        raise ValueError("the joint band has uncertified energy")
    b = {i: phi_d[i] * phi_d[i] / energy for i in mask}
    gram_total = arb(0)
    physical_total = arb(0)
    probability = {i: value / (endpoint * root_n) for i, value in v.items()}
    for a in references:
        coefficients = {i: phi_d[i] * phi_d[(i - a) % n] / energy for i in mask}
        gram_total += sum(coefficients[i] * coefficients[j] * psi[(i - j) % n]
                          for i in mask for j in mask)
        samples = acb.dft([coefficients.get(i, 0) for i in range(n)], inverse=True)
        physical_total += n * n * sum(
            probability[h] * (samples[h].real * samples[h].real +
                              samples[h].imag * samples[h].imag)
            for h in probability
        )
    residual = gram_total - physical_total
    if not residual.contains(0) or not abs(residual).upper() < arb("1e-7"):
        raise ValueError("the two multiple-reference evaluations disagree")
    if not gram_total * energy < 1:
        raise ValueError("the endpoint phase bound is unverified")

    means = [sum(weight * phi_s[(i - a) % n] for i, weight in b.items())
             for a in references]
    moment = sum(value * value for value in means)
    footprint = len({(a + i) % n for a in references for i in mask})
    if not (moment < 1 and len(references) * energy < footprint):
        raise ValueError("the reference mean or the product bound is unverified")

    squared = OVERLAP["convolve"](dict(enumerate(value * value for value in psi)),
                                  dict(enumerate(value * value for value in phi_s)), n)
    if not (squared[0] - 1).contains(0):
        raise ValueError("the full-reference equality at frequency zero is unverified")
    unresolved = [i for i, value in enumerate(squared[1:], 1) if not value < 1]
    if unresolved:
        common_sums = ({(x + y) % n for x in u_s for y in u_s} &
                       {(x + y) % n for x in v for y in v})
        for i in unresolved:
            if (not (squared[i] - 1).contains(0) or
                    any((i * h) % n != 0 for h in common_sums)):
                raise ValueError(f"the weighted reference bound has a gap at {i}: {squared[i]}")
    beta = early / (m_s * root_n)
    mask_set = set(mask)
    overlaps = [sum(b[i] for i in mask if (i - a) % n in mask_set)
                for a in references]
    relations = [sum(abs(phi_d[i] * phi_d[(i - a) % n]) for i in mask
                     if (i - a) % n in mask_set) / energy
                 for a in references]
    if not (beta ** 2 * sum(overlaps) < 1 and
            beta ** 2 * sum(value * value for value in relations) < 4):
        raise ValueError("the repeated-translate bounds are unverified")
    return {
        "joint_band": len(mask),
        "references": len(references),
        "phase_bound_used": str(gram_total * energy),
        "mean_square_sum": str(moment),
        "product_bound_used": str(len(references) * energy / footprint),
        "phase_residual_upper": str(abs(residual).upper()),
        "other_full_reference_unit_enclosures": unresolved,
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
                          **replay(sign, side, endpoint, v, contacts, root_n)}), flush=True)
