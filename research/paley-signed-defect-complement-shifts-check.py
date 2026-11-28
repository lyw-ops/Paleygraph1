"""Outward checks of the translated positive-complement escape."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
SUPPORT = runpy.run_path(str(HERE / "paley-signed-defect-support-exit-certificate.py"))
PROFILE = SUPPORT["PROFILE"]


def contact(sign, side, mean, root_n):
    defect, q, _ = SUPPORT["certify_contact"](sign, side, mean)
    total_defect = sum(defect.values())
    squared_defect = sum(value * value for value in defect.values())
    tau = (squared_defect + mean * total_defect / root_n) / (1 - mean / root_n)
    m = (tau + total_defect) / root_n
    x = tau / m
    u = {i: value / m for i, value in defect.items()}
    u[0] = x
    return q, u, x, tau


def check(n, early_mean, early_contact, late_contact):
    q, _, _, tau = early_contact
    late_q, u, x, _ = late_contact
    sampled = set(late_q)
    escape = [
        sum((value for i, value in q.items() if (i - shift) % n not in sampled), arb(0))
        for shift in range(n)
    ]
    slack = [
        x * escape[shift] - early_mean + (1 + tau) * u.get(shift, 0)
        for shift in range(n)
    ]
    if not all(value > 0 for value in slack):
        raise ValueError("the lower escape comparison is not strictly certified")
    if not all(value > arb("0.5") for value in escape[1:]):
        raise ValueError("a nonzero shift with small escape was not excluded")
    return {
        "zero_shift_escape": str(escape[0]),
        "nonzero_escape_lower": str(min(value.lower() for value in escape[1:])),
        "escape_comparison_slack_lower": str(min(value.lower() for value in slack)),
    }


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    for side in (1, -1):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lo.union(hi)
        offsets = (arb(1) / 2, arb(3) / 4)
        means = [endpoint - offset / root_T for offset in offsets]
        contacts = [contact(sign, side, mean, root_n) for mean in means]
        for first, second in ((0, 0), (0, 1), (1, 0), (1, 1)):
            result = check(len(sign), means[first], contacts[first], contacts[second])
            print(json.dumps({
                "prime": prime,
                "sign": side,
                "offsets": [float(offsets[first].mid()), float(offsets[second].mid())],
                **result,
            }))
