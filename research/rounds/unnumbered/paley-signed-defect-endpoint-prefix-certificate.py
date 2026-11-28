"""Certify the first fixed-support interval of the actual contact at p=997."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, arb_mat, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
TRANSPORT = runpy.run_path(str(HERE / "paley-signed-defect-contact-transport-check.py"))
PROFILE = TRANSPORT["PROFILE"]


def certify_prefix(sign, side, mean_guess, root_n, root_T):
    n = len(sign)
    reps = range(n // 2 + 1)
    # Use the iterative solution only to propose the even support.
    defect, _, _, _, _ = TRANSPORT["contact"](sign, side, mean_guess, 32768)
    support = [i for i in reps if defect[i] > 1e-10]
    support_set = set(support)
    complement = [i for i in reps if i not in support_set]
    mask = [int(value == -side) for value in sign]
    rank = sum(mask[i] for i in reps)
    if len(support) != rank or complement[0] != 0:
        raise ValueError("the proposed even support has the wrong size or contains the mark")

    kernel = [value.real for value in acb.dft(mask, inverse=True)]

    def projection_entry(i, j):
        return sum(kernel[(i - index) % n] for index in {j, (-j) % n})

    gram = arb_mat([[int(i == j) - projection_entry(i, j) for j in complement]
                    for i in complement])
    solved = gram.solve(arb_mat([[1 / root_n, int(i == 0)] for i in complement]))
    rooted_bulk = [
        -sum(projection_entry(i, j) * solved[k, 1] for k, j in enumerate(complement))
        for i in support
    ]
    inverse = solved[0, 1] - 1
    root_mass = solved[0, 0]
    if not (inverse > 0 and root_mass > 0 and all(value > 0 for value in rooted_bulk)):
        raise ValueError("the proposed rooted row is unverified")

    endpoint = 1 / root_mass
    intercept = [endpoint * solved[k, 0] for k in range(1, len(complement))]
    slope = [(-solved[k, 0] + root_mass * solved[k, 1] / inverse) / root_T
             for k in range(1, len(complement))]
    if not all(value > 0 for value in intercept):
        raise ValueError("the endpoint opposite row is unverified")

    crossings = [
        (value / (-change), k) for k, (value, change) in enumerate(zip(intercept, slope))
        if change < 0
    ]
    if not crossings:
        raise ValueError("no first crossing found")
    crossing, index = min(crossings, key=lambda item: float(item[0].mid()))
    if not crossing < endpoint * root_T:
        raise ValueError("the first crossing is not certified before mean zero")
    if not all(value + crossing * change > 0
               for k, (value, change) in enumerate(zip(intercept, slope)) if k != index):
        raise ValueError("the other complement rows at the first crossing are unverified")

    return {
        "sign": side,
        "even_bulk_support": len(support),
        "endpoint": str(endpoint),
        "endpoint_rooted_inverse": str(inverse),
        "endpoint_bulk_energy": str(endpoint * endpoint * inverse),
        "first_support_boundary": str(crossing),
        "first_zero_orbit_representative": complement[index + 1],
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
    for side, denominator in ((1, 4096), (-1, 1024)):
        guess = float(theta[side][0]) / float(root_n) - 1 / (denominator * float(root_T))
        print(json.dumps({"prime": prime, **certify_prefix(sign, side, guess, root_n, root_T)}))
