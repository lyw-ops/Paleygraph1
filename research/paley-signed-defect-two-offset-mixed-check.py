"""Outward checks of the fixed-receiver test and corrected convolution powers."""

import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
MIXED = runpy.run_path(str(HERE / "paley-signed-defect-mixed-convolution-check.py"))
SHIFTS = MIXED["SHIFTS"]
PROFILE = MIXED["PROFILE"]
TRANSFORM = MIXED["unitary_transform"]


def check_pair(sign, side, endpoint, early, late, root_n, root_T):
    n = len(sign)
    q_s, u_s, x_s, tau_s = SHIFTS["contact"](sign, side, endpoint - early / root_T, root_n)
    q_d, u_d, x_d, tau_d = SHIFTS["contact"](sign, side, endpoint - late / root_T, root_n)
    f = {i: value for i, value in u_d.items() if i != 0}
    b_s = {i: (tau_s / x_s) * value for i, value in u_s.items() if i != 0}
    b_d = {i: (tau_d / x_d) * value for i, value in f.items()}
    defect_ratio = sum(value**2 for value in b_s.values()) / sum(
        value**2 for value in b_d.values()
    )
    allowed = [i for i, value in enumerate(sign) if value == side]
    q_s_hat, q_d_hat, f_hat, b_s_hat, b_d_hat = [
        TRANSFORM(row, n, root_n) for row in (q_s, q_d, f, b_s, b_d)
    ]

    mixed = dict.fromkeys(range(n), arb(0))
    for i, q_value in q_s.items():
        for j, f_value in f.items():
            mixed[(i + j) % n] += q_value * f_value
    direct_hat = TRANSFORM(mixed, n, root_n)
    residuals = [direct_hat[i] - (root_n * b_s_hat[i] - 1) * f_hat[i] for i in allowed]
    residuals += [root_n * (q_d_hat[i] - q_s_hat[i] - b_d_hat[i] + b_s_hat[i])
                  for i in allowed]
    discrepancy = max(abs(value).upper() for value in residuals)
    if not all(value.contains(0) for value in residuals) or not discrepancy < arb("1e-8"):
        raise ValueError("the cross-offset Fourier normalization is unverified")

    def recorded(multipliers):
        return sum(f_hat[i]**2 * ((root_n * multipliers[i])**2).min(arb(1))
                   for i in allowed)

    early_energy = recorded(q_s_hat)
    late_energy = recorded(q_d_hat)
    diff_energy = recorded([later - earlier for later, earlier in zip(q_d_hat, q_s_hat)])
    full_energy = sum(value**2 for value in f.values())
    allowed_energy = sum(f_hat[i]**2 for i in allowed)
    for second in (early_energy, diff_energy):
        upper = 9 * (late_energy + second) + 16 * defect_ratio * full_energy
        if not allowed_energy < upper:
            raise ValueError("the finite two-offset inequality is unverified")
        if early == late / 8 and not allowed_energy - full_energy / 4 < 9 * (late_energy + second):
            raise ValueError("the finite absorption at the early offset is unverified")

    p_hat = TRANSFORM({0: arb(1), **q_d}, n, root_n)
    power_slacks = []
    for degree in (2, 4):
        floor = sum(value**degree for value in b_d_hat)
        powered = [positive**degree - defect**degree
                   for positive, defect in zip(p_hat, b_d_hat)]
        powered[0] += floor
        if not all(powered[i].contains(0) for i in allowed):
            raise ValueError("the forbidden coefficients of a corrected power did not enclose zero")
        rounded = [root_n * value.real for value in acb.dft(powered, inverse=True)]
        if not all(value > 0 for value in rounded):
            raise ValueError("a corrected convolution power has uncertified positivity")
        slack = powered[0] / endpoint - rounded[0]
        if not slack > 0:
            raise ValueError("the corrected moment endpoint comparison is unverified")
        power_slacks.append(str(slack.lower()))

    return {
        "sign": side,
        "offsets": [str(early), str(late)],
        "discrepancy_upper": str(discrepancy),
        "early_clipped_fraction": str(early_energy / allowed_energy),
        "difference_clipped_fraction": str(diff_energy / allowed_energy),
        "moment_mark_slack_lower": power_slacks,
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
    for side, early, late in ((1, arb(1)/16, arb(1)/2),
                              (-1, arb(1)/16, arb(1)/2)):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        diagnostics = check_pair(sign, side, lo.union(hi), early, late, root_n, root_T)
        print(json.dumps({"prime": prime, **diagnostics}), flush=True)
