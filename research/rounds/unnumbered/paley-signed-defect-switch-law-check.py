"""Certify that the actual rooted inverse can increase with offset at p=997."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
SUPPORT = runpy.run_path(str(HERE / "paley-signed-defect-support-exit-certificate.py"))
PROFILE = SUPPORT["PROFILE"]


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    cases = (
        (1, 860, 862, {72, 426}, "0.0014"),
        (-1, 960, 963, {21, 477}, "0.0115"),
    )
    for side, early_offset, late_offset, removed, lower_bound in cases:
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lo.union(hi)
        early, _, early_rooted = SUPPORT["certify_contact"](
            sign, side, endpoint - arb(early_offset) / (1000 * root_T)
        )
        late, _, late_rooted = SUPPORT["certify_contact"](
            sign, side, endpoint - arb(late_offset) / (1000 * root_T)
        )
        if set(late) != early.keys() - removed or not removed <= early.keys():
            raise ValueError("the expected strict support inclusion is unverified")
        early_inverse = sum(value * value for value in early_rooted.values())
        late_inverse = sum(value * value for value in late_rooted.values())
        increase = late_inverse - early_inverse
        if not increase > arb(lower_bound):
            raise ValueError("the claimed increase is unverified")
        print(json.dumps({
            "prime": prime,
            "sign": side,
            "offsets": [f"{early_offset}/1000", f"{late_offset}/1000"],
            "removed": sorted(removed),
            "rooted_inverse_increase": str(increase),
            "claimed_lower_bound": lower_bound,
        }))
