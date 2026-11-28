"""Check the relative-frequency factors and cross-pair completion on prime kernels."""

import json
from itertools import product
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
ORBIT = runpy.run_path(str(HERE / "paley-220-pair-spread-census-orbit.py"))


def replay(prime):
    n, half_sign = ORBIT["field"](prime)
    sign = np.r_[half_sign, half_sign[-2:0:-1]]
    kernel = np.fft.ifft(sign).real
    grid = np.arange(n)
    phase = np.exp(2j * np.pi * grid / n)
    t, u = np.indices((n, n))
    factor_error = curve_error = moment_error = square_error = 0.0
    quartets = ((0, 1, 4, 7), (1, 3, 2, 6), (2, 9, 3, 6))
    sums = np.zeros((len(quartets), n), dtype=complex)
    for r in grid:
        z = np.stack((r + t, u, t, r + u), axis=2) % n
        signs = np.prod(sign[z], axis=2)
        pair = sign[(r + grid) % n] * sign
        differences = (grid[:, None] - grid) % n
        columns = phase[(-grid * r) % n, None] * np.fft.fft(pair)[differences]
        expected = n**2 * (n - (1 if r == 0 else 2))
        square_error = max(square_error, abs(np.sum(abs(columns)**2) - expected) / expected)
        for index, (i1, i2, i3, i4) in enumerate(quartets):
            weights = signs * phase[(z @ [-i1, -i2, i3, i4]) % n]
            direct = weights.sum()
            sums[index, r] = direct
            factored = columns[i1, i3] * columns[i4, i2].conj()
            factor_error = max(factor_error, abs(direct - factored))

            for a, b, orientation in product(range(2), range(2), (-1, 1)):
                left_slot = (2, 0)[a]
                right_slot = (1, 3)[b]
                match = (z[:, :, right_slot] - orientation * z[:, :, left_slot]) % n == 0
                direct_curve = weights[match].sum()
                u_offset = (orientation * a - b) * r
                square = sign[(a * r + grid) % n]**2
                remaining = sign[((1 - a) * r + grid) % n]
                remaining *= sign[((a + orientation * (1 - 2 * b)) * r + grid) % n]
                exponent = r * (i4 - i1) + (i4 - i2) * u_offset
                exponent += (i3 - i1 + orientation * (i4 - i2)) * grid
                completed = np.sum(square * remaining * phase[exponent % n])
                curve_error = max(curve_error, abs(direct_curve - completed))

    for row, (i1, i2, i3, i4) in zip(sums, quartets):
        for twist in (0, 1, n // 2):
            shifted = [i1 + twist, i2, i3 + twist, i4]
            spatial = n * np.prod(kernel[(grid[:, None] - shifted) % n], axis=1).sum()
            phased = np.dot(row, phase[(-twist * grid) % n]) / n**2
            moment_error = max(moment_error, abs(spatial - phased))
    assert max(factor_error, curve_error) < 1e-10
    assert max(moment_error, square_error) < 1e-12
    return {"prime": prime, "factor_error": float(factor_error), "curve_error": float(curve_error),
            "moment_error": float(moment_error), "relative_square_error": float(square_error)}


if __name__ == "__main__":
    for p in (29, 37, 41, 97, 229):
        print(json.dumps(replay(p)), flush=True)
