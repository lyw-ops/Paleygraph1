"""Replay the marked and bulk contributions to the opposite-sector pairing."""

import json
from math import isqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-terminal-ratio-credit-pairing-check.py"))


def replay(prime):
    n, half_sign = BASE["ORBIT"]["field"](prime)
    sign = np.r_[half_sign, half_sign[-2:0:-1]]
    _, q = BASE["ratio_profile"](prime, sign)
    grid = np.arange(n)
    offsets = (grid[:, None] - grid) % n
    columns = {side: fft.ifft(sign == side).real for side in (1, -1)}
    positive, negative = (columns[side][offsets] for side in (1, -1))
    projected = positive @ (q[:, None] * negative)
    squared_norm = np.sum(projected**2)
    kernel = fft.ifft(sign).real
    expanded = ((1 - 2 / n) * np.dot(q, q) - q @ ((kernel**2)[offsets] @ q)) / 4
    convolution = fft.ifft(fft.fft(sign) ** 2).real
    expected = (n - 2 + (grid == 0) - convolution) / (4 * n)
    sign_error = np.max(abs(fft.fft(columns[1] * columns[-1]) - expected))
    norm_error = abs(squared_norm - expanded)

    T = round(n**(1 / 3))
    T += T**3 < n
    start, stop = isqrt(T) + 1, 4 * T
    floor = np.full(n, 1 / (T * n))
    floor[0] = 1
    state = np.zeros(n)
    total_positive = np.zeros(n)
    total_negative = np.zeros(n)
    for t in range(stop):
        phi = np.sqrt(state**2 + 4 * floor)
        if t >= start:
            total_positive += (phi + state) / 2
            total_negative += (phi - state) / 2
        state = (state + fft.ifft(sign * fft.fft(phi)).real) / 2
    U = total_positive / (stop - start)
    N = total_negative / (stop - start)
    A, B = positive @ U, negative @ N
    marked_A, marked_B = U[0] * columns[1], N[0] * columns[-1]
    bulk_A, bulk_B = A - marked_A, B - marked_B
    pieces, root_coefficients = [], []
    for first in (marked_A, bulk_A):
        for second in (marked_B, bulk_B):
            pieces.append(float(np.dot(q, first * second)))
            root_coefficients.append(float(first[0] * second[0]))
    pairing_error = abs(sum(pieces) - np.dot(q, A * B))
    zero_A, zero_B = (row - row[0] / anchor[0] * anchor
                      for row, anchor in ((A, columns[1]), (B, columns[-1])))
    assert max(norm_error, sign_error, pairing_error) < 1e-11
    assert abs(zero_A[0]) + abs(zero_B[0]) < 1e-14
    return {"prime": prime, "q_at_mark": float(q[0]), "pieces": pieces,
            "root_coefficients": root_coefficients,
            "root_zero_pairing": float(np.dot(q, zero_A * zero_B)),
            "sign_count_error": float(sign_error), "norm_error": float(norm_error),
            "pairing_error": float(pairing_error)}


if __name__ == "__main__":
    for p in (97, 229, 997):
        print(json.dumps(replay(p)), flush=True)
