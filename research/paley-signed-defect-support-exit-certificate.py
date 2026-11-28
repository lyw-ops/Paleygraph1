"""Certify nonnested optimal defect supports for both signs at p=997."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, arb_mat, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
TRANSPORT = runpy.run_path(str(HERE / "paley-signed-defect-contact-transport-check.py"))
PROFILE = TRANSPORT["PROFILE"]


def certify_contact(sign, side, mean):
    n = len(sign)
    # The numerical row only proposes a support. All sign tests are outward.
    negative, _, _, _, _ = TRANSPORT["contact"](sign, side, float(mean.mid()), 8192)
    support = [int(i) for i in np.flatnonzero(negative > 1e-10)]
    complement = [int(i) for i in np.flatnonzero(negative <= 1e-10)]
    if complement[0] != 0:
        raise ValueError("the proposed support contains the mark")

    kernel = [entry.real for entry in acb.dft([int(value == -side) for value in sign], inverse=True)]
    gram = arb_mat([[int(i == j) - kernel[(i - j) % n] for j in complement]
                    for i in complement])
    j_height = 1 / arb(n).sqrt()
    rhs = arb_mat([[j_height, int(i == 0)] for i in complement])
    solved = gram.solve(rhs)
    rooted = solved[0, 1] - 1
    marked = (1 - mean * solved[0, 0]) / rooted
    if not (rooted > 0 and marked > 0):
        raise ValueError("the rooted inverse or contact mark is unverified")

    positive = [mean * solved[k, 0] + marked * solved[k, 1] for k in range(len(complement))]
    if not all(value > 0 for value in positive[1:]):
        raise ValueError("the complementary positive row is unverified")
    defect = {}
    for i in support:
        response = sum(kernel[(i - j) % n] * value for j, value in zip(complement, positive))
        defect[i] = -response - mean * j_height
    if not all(value > 0 for value in defect.values()):
        raise ValueError("the proposed negative support is unverified")
    positive_bulk = dict(zip(complement[1:], positive[1:]))
    rooted_response = {
        i: -sum(kernel[(i - j) % n] * solved[k, 1] for k, j in enumerate(complement))
        for i in support
    }
    return defect, positive_bulk, rooted_response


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
        early, _, early_rooted = certify_contact(sign, side, endpoint - (arb(3)/4)/root_T)
        late, positive_late, late_rooted = certify_contact(sign, side, endpoint - 1/root_T)
        exits = sorted(early.keys() & positive_late.keys())
        if not exits:
            raise ValueError("no certified support exit")
        rooted_exits = [i for i in exits if early_rooted[i] < 0]
        print(json.dumps({
            "prime": prime, "side": side, "offsets": ["3/4", "1"],
            "early_support": len(early), "late_support": len(late),
            "exited_sites": exits,
            "minimum_early_defect_on_exits": str(min(early[i].lower() for i in exits)),
            "minimum_late_positive_on_exits": str(min(positive_late[i].lower() for i in exits)),
            "rooted_negative_counts_lower": [
                sum(value < 0 for value in row.values()) for row in (early_rooted, late_rooted)
            ],
            "exits_with_negative_rooted_response": rooted_exits,
            "overlap_lower": str(sum((-early_rooted[i] * positive_late[i]).lower()
                                     for i in rooted_exits)),
        }), flush=True)
