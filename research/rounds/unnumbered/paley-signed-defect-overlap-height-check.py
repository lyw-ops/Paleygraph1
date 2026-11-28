"""Replay the pointwise dip allowance and the signed early Fourier mask."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
OVERLAP = runpy.run_path(str(HERE / "paley-signed-defect-physical-overlap-check.py"))
SHIFTS = OVERLAP["SHIFTS"]
PROFILE = OVERLAP["PROFILE"]
TRANSFORM = OVERLAP["TRANSFORM"]


def check_pair(sign, side, first, second, root_n):
    n = len(sign)
    q_s, u_s, x_s, tau_s = first
    _, u_d, x_d, _ = second
    m_s = tau_s / x_s
    norm_s = sum(value ** 2 for value in u_s.values())
    norm_d = sum(value ** 2 for value in u_d.values())
    overlap_cap = m_s * (norm_s * norm_d).sqrt()
    height = [(u_d.get(i, arb(0)) - 1 / root_n).max(arb(0)) for i in range(n)]
    q_mean = sum(q_s.values()) / root_n
    dip = [q_mean - value for value in OVERLAP["convolve"](q_s, u_d, n)]
    energy = sum(value ** 2 for value in height)
    dip_energy = sum(value * l.max(arb(0)).min(value) for value, l in zip(height, dip))
    pointwise_bound = sum(value * (value - overlap_cap).max(arb(0)) for value in height)
    if not dip_energy > pointwise_bound > energy - overlap_cap * sum(height):
        raise ValueError("the pointwise and mass lower bounds did not certify")

    deep = [i for i in range(1, n) if height[i] > 2 * overlap_cap]
    if not all(dip[i] > height[i] / 2 for i in deep):
        raise ValueError("the certified tall sites did not have the predicted dips")

    hat_s = TRANSFORM(u_s, n, root_n)
    hat_d = TRANSFORM(u_d, n, root_n)
    allowed = [i for i in range(n) if sign[i] == side]
    z = {i: m_s * root_n * hat_s[i] for i in allowed}
    masks = {}
    for threshold in (arb(1) / 4, arb(1) / 50):
        if not all(value > threshold or value < threshold for value in z.values()):
            raise ValueError("a mask membership is uncertain")
        high = [i for i in allowed if z[i] > threshold]
        low = [i for i in allowed if z[i] < threshold]
        low_sum = sum(z[i] * hat_d[i] ** 2 for i in low)
        low_bound = threshold * sum(hat_d[i] ** 2 for i in allowed)
        norm_bound = n * m_s ** 2 * norm_s / threshold ** 2
        if not low_sum < low_bound or not len(high) < norm_bound:
            raise ValueError("the low-multiplier or mask cardinality bound is unverified")
        masks[str(threshold)] = {
            "high_count": len(high),
            "low_sum_upper": str(low_sum.upper()),
        }

    return {
        "contact_bulk_energy": str(norm_d - x_d ** 2),
        "pointwise_lower_fraction": str(pointwise_bound / energy),
        "dip_fraction": str(dip_energy / energy),
        "deep_unmarked_sites": len(deep),
        "masks": masks,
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
        contacts = [SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
                    for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side,
                          **check_pair(sign, side, *contacts, root_n)}), flush=True)
