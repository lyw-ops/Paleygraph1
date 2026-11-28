"""Check the cross-offset and disjoint-transport identities on numerical contacts."""

import argparse
import json
from math import sqrt
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
PROFILE = runpy.run_path(str(HERE / "paley-signed-defect-profile.py"))


def contact(sign, side, mean, steps):
    n = len(sign)
    _, _, _, diagonal, column, _ = PROFILE["ANCHOR"]["anchored_tools"](sign, side)
    seed = mean + (sqrt(n) - mean) * column / diagonal
    correction, raw = PROFILE["propose"](sign, side, mean, steps)
    bulk = (seed + correction) / sqrt(n)
    bulk[0] = 0
    negative = np.maximum(-bulk, 0)
    positive = np.maximum(bulk, 0)
    u = sqrt(n) * raw / raw.sum()
    f = u.copy()
    f[0] = 0
    energy = float(np.dot(f, f))
    m = (u[0] - mean) / energy
    return negative, positive, u, f, m


def check(prime, sign, side, endpoint, steps):
    n = len(sign)
    scale = PROFILE["cube_ceiling"](n)
    a_d, a_e = (endpoint - offset / sqrt(scale) for offset in (.25, .5))
    b_d, q_d, u_d, f_d, m_d = contact(sign, side, a_d, steps)
    b_e, q_e, u_e, f_e, m_e = contact(sign, side, a_e, steps)
    delta = b_e - b_d
    cross = m_e * np.dot(q_d, u_e) + m_d * np.dot(q_e, u_d)
    difference = (m_e - m_d) * (a_d - a_e)
    offset_error = abs(np.dot(delta, delta) + cross - difference)

    def kernel_apply(row):
        return fft.ifft(sign * fft.fft(row)).real

    indices = np.arange(n)
    mirror = -indices % n
    kernel = fft.ifft(sign).real
    mark = np.zeros(n)
    mark[0] = u_d[0]
    transport = side * kernel_apply(f_d) - f_d
    expected = mark - 1 / sqrt(n) - side * u_d[0] * kernel
    transport_error = np.linalg.norm(transport - expected)
    # Remove five cyclic diagonals and the reflected diagonal.
    reflected = (2 * indices + 2) % n > 4

    def retained(row):
        result = kernel_apply(row)
        for shift in range(-2, 3):
            result -= kernel[shift] * np.roll(row, shift)
        result[reflected] -= kernel[(2 * indices[reflected]) % n] * row[mirror[reflected]]
        return side * result

    rng = np.random.default_rng(221)
    signs = rng.choice((-1, 1), size=n)[np.minimum(indices, mirror)]
    first = f_d * (signs == 1)
    second = f_d * (signs == -1)
    split = np.dot(retained(first), second)
    noisy = signs * f_d
    split_expected = (np.dot(retained(f_d), f_d) - np.dot(retained(noisy), noisy)) / 4
    split_error = abs(split - split_expected)
    proportionality = max(np.linalg.norm(b_d - m_d * f_d) / np.linalg.norm(b_d),
                          np.linalg.norm(b_e - m_e * f_e) / np.linalg.norm(b_e))
    assert offset_error < 1e-8 and transport_error < 1e-10 and split_error < 1e-10
    return {
        "prime": prime, "side": side, "offset_error": float(offset_error),
        "transport_error": float(transport_error), "split_error": float(split_error),
        "proportionality_error": float(proportionality),
        "scaled_change": float(sqrt(n) * np.dot(delta, delta)),
        "scaled_cross": float(sqrt(n) * cross), "scaled_budget": float(sqrt(n) * difference),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--steps", type=int, default=8192)
    args = parser.parse_args()
    ctx.prec = 192
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    for prime in (997, 22769):
        witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
        theta, _, _ = PROFILE["CAPS"]["check"](witness)
        sign = PROFILE["CAPS"]["paley_sign"](prime)
        root_n = arb(len(sign)).sqrt()
        for side in (1, -1):
            lo = PROFILE["rational_ball"](theta[side][0]) / root_n
            hi = root_n / PROFILE["rational_ball"](theta[-side][0])
            result = check(prime, sign, side, float(lo.union(hi).mid()), args.steps)
            print(json.dumps(result), flush=True)
