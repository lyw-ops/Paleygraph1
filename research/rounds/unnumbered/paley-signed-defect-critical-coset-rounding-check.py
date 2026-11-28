"""Replay the exact-sector rounding of a concentrated frequency coset."""

import json
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np


HERE = Path(__file__).resolve().parent
SHIFTS = runpy.run_path(str(HERE / "paley-signed-defect-complement-shifts-check.py"))
PROFILE = SHIFTS["PROFILE"]


def check_fixture(prime, side, order, residue, mode, amplitude):
    sign = np.asarray(PROFILE["CAPS"]["paley_sign"](prime))
    n = len(sign)
    root_n = np.sqrt(n)
    coset_size = n // order
    indices = residue + order * np.arange(coset_size)
    support = np.zeros(n, dtype=bool)
    support[indices] = True
    signs_by_coset = sign.reshape(order, coset_size)
    favorable = ~np.any(signs_by_coset == -side, axis=0)
    number = int(favorable.sum())
    if not favorable[0] or not number * order**2 <= n + order:
        raise ValueError("the exact favorable coset count failed")
    if order * 2 * (order * 2 - 1) > n and number != 1:
        raise ValueError("a second favorable coset survived the clique bound")
    if int(np.sum(signs_by_coset.sum(axis=0)**2)) > prime - 2 * order:
        raise ValueError("the integer sign moment exceeds the full-field moment")
    allowed = np.tile(favorable, order)

    model = np.zeros(n)
    model[indices] = (
        order / root_n * (1 + amplitude * np.cos(2 * np.pi * mode
                                                  * np.arange(coset_size) / coset_size))
    )
    positive = np.maximum(model, 0)
    u = 0.999 * root_n * positive / positive.sum() + 0.001 / root_n
    phi = np.fft.ifft(u, norm="ortho")
    wrong_norm = np.linalg.norm(phi[sign == -side])
    epsilon = u[~support].sum() / root_n
    if not 2 * epsilon + wrong_norm < 1:
        raise ValueError("the fixture misses the rounding hypothesis")

    phi_coset = np.fft.ifft(np.where(support, u, 0), norm="ortho")
    restricted = np.where(allowed, phi_coset, 0)
    inverse = np.fft.fft(restricted, norm="ortho")
    if max(np.max(np.abs(inverse[~support])), np.max(np.abs(inverse.imag))) > 1e-12:
        raise ValueError("the rounded sector projection left the frequency coset")
    v = inverse.real
    marked_formula = order / root_n * np.sum(
        phi_coset[np.flatnonzero(favorable)]
        * np.exp(-2j * np.pi * residue * np.flatnonzero(favorable) / n)
    )
    if abs(marked_formula - v[residue]) > 1e-12:
        raise ValueError("the sparse inverse Fourier formula failed")
    correction = max(0.0, -v[support].min())
    w = v + correction * support
    w *= root_n / w.sum()
    w_hat = np.fft.ifft(w, norm="ortho")
    if max(np.linalg.norm(w_hat[sign == -side]), abs(w.sum() - root_n)) > 1e-12:
        raise ValueError("the positivity correction left the normalized Paley sector")
    if w.min() < -1e-12:
        raise ValueError("the corrected model has negative entries")
    return {
        "prime": prime,
        "sign": side,
        "subgroup_order": order,
        "coset_residue": residue,
        "favorable_cosets": number,
        "outside_mass": float(epsilon),
        "wrong_sign_norm": float(wrong_norm),
        "positivity_correction": float(correction),
        "original_mark": float(u[0]),
        "rounded_mark": float(w[0]),
    }


def check_actual_positive_rows():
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
        for offset in (arb(1) / 2, arb(3) / 4):
            q, _, _, _ = SHIFTS["contact"](sign, side, endpoint - offset / root_T, root_n)
            upper = max(value.upper() for value in q.values())
            if not upper < 1:
                raise ValueError("the cap on the positive part did not certify")
            print(json.dumps({
                "prime": prime, "sign": side, "offset": str(offset),
                "actual_positive_cap_upper": str(upper),
            }), flush=True)


if __name__ == "__main__":
    for case in ((193, 1, 3, 0, 1, 1.05),
                 (193, 1, 3, 1, 1, 1.05),
                 (13, -1, 2, 0, 0, 0)):
        print(json.dumps(check_fixture(*case)), flush=True)
    ctx.prec = 192
    check_actual_positive_rows()
