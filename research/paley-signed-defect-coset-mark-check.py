"""Replay the coset projection and the wrong-sign test on R221 contacts."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
SHIFTS = runpy.run_path(str(HERE / "paley-signed-defect-complement-shifts-check.py"))
PROFILE = SHIFTS["PROFILE"]


def check(sign, side, rows, support, multiplier, depth):
    n = len(sign)
    root_n = np.sqrt(n)
    kernel = np.fft.fft(multiplier) / n

    def project(values):
        return np.fft.ifft(multiplier * np.fft.fft(values))

    projected = project(sign)
    direct_projection = sum(value * np.roll(sign, -shift)
                            for shift, value in enumerate(kernel))
    remainder = projected
    series = np.zeros(n, dtype=complex)
    for _ in range(depth):
        series += remainder
        remainder = side * project(sign * remainder)
    test = (1 - side * sign) * series
    telescoping = np.fft.fft(test - sign + remainder, norm="ortho")[support]
    projection_error = max(np.max(np.abs(projected - direct_projection)),
                           np.max(np.abs(telescoping)))

    pairing_error = 0.0
    wrong_sector_norm = 0.0
    for row in rows:
        transformed = np.fft.ifft(row, norm="ortho")
        in_cosets = np.fft.ifft(np.where(support, row, 0), norm="ortho")
        outside_cosets = transformed - in_cosets
        pairing = np.vdot(test, transformed) - np.vdot(test, outside_cosets)
        pairing += np.vdot(remainder, in_cosets)
        pairing_error = max(pairing_error, abs(np.vdot(sign, in_cosets) - pairing) / root_n)
        wrong_sector_norm = max(wrong_sector_norm, np.linalg.norm(transformed[sign == -side]))
    if max(projection_error, pairing_error, wrong_sector_norm) > 1e-9:
        raise ValueError("the projection, marked pairing or contact sector failed to replay")

    coefficients = np.fft.fft(test) / n
    outside_nonzero = ~support & (np.arange(n) != 0)
    return {
        "depth": depth,
        "multiplier_height": float(multiplier.mean()),
        "kernel_l1": float(np.abs(kernel).sum()),
        "projection_error": float(projection_error),
        "marked_pairing_error": float(pairing_error),
        "wrong_sector_norm": float(wrong_sector_norm),
        "max_scaled_nontrivial_coefficient": float(
            np.max(np.abs(coefficients[outside_nonzero])) * np.sqrt(2 * n + 1)
        ),
        "absolute_trivial_coefficient": float(abs(coefficients[0])),
    }


def progression_plateau(n):
    sites = (2 + 7 * np.arange(41)) % n
    differences = (sites[:, None] - sites[None, :]) % n
    difference_mask = np.isin(np.arange(n), differences)
    support = np.isin(np.arange(n), sites)
    multiplier = sum(np.roll(difference_mask.astype(int), site) for site in sites) / len(sites)
    if not np.all(multiplier[support] == 1):
        raise ValueError("the multiplier lacks a plateau on the progression")
    kernel_l1 = np.abs(np.fft.fft(multiplier)).sum() / n
    if kernel_l1 > np.sqrt(difference_mask.sum() / len(sites)) + 1e-12:
        raise ValueError("the multiplier exceeds the difference-set kernel bound")
    return support, multiplier


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = np.asarray(PROFILE["CAPS"]["paley_sign"](prime))
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    for side in (1, -1):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = lo.union(hi)
        rows = []
        for offset in (arb(1) / 2, arb(3) / 4):
            _, contact, _, _ = SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
            rows.append(np.array([float(contact[i].mid()) if i in contact else 0
                                  for i in range(len(sign))]))
        for order, labels in ((3, [1]), (83, [0, 3]), (166, [1, 7, 11])):
            support = np.isin(np.arange(len(sign)) % order, labels)
            for depth in (1, 3):
                diagnostics = check(sign, side, rows, support, support, depth)
                print(json.dumps({"prime": prime, "sign": side, "subgroup_order": order,
                                  "coset_labels": labels, **diagnostics}), flush=True)
        support, multiplier = progression_plateau(len(sign))
        diagnostics = check(sign, side, rows, support, multiplier, 3)
        print(json.dumps({"prime": prime, "sign": side, "progression_size": int(support.sum()),
                          **diagnostics}), flush=True)
