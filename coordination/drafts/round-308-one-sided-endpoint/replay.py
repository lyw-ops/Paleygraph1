import argparse
import json
import math
import runpy

import numpy as np
from scipy.fft import irfft, rfft

domain = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")


def replay(kind, base):
    symbol = domain["square_symbol" if kind == "square" else "prime_symbol"](base)
    n = len(symbol)
    T = domain["window"](n)
    b = 4 * T
    half = symbol[: n // 2 + 1]
    alpha = (2 * b - 1) / (2 * b + 1)

    def activation(image):
        row = np.abs(image)
        row[0] = math.hypot(2, image[0])
        return row

    def apply(row):
        return irfft(half * rfft(row), n=n)

    scales = {}
    for side in (-1, 1):
        scales[side] = (b - math.isqrt(T)) / math.sqrt(n)

    energy_max = 0.0
    trajectory = np.zeros(n)
    for _ in range(b):
        trajectory = (trajectory + apply(activation(trajectory))) / 2
        energy_max = max(energy_max, float(trajectory @ trajectory))
    fixed = trajectory.copy()
    residual = math.inf
    for step in range(40 * b):
        image = alpha * apply(activation(fixed))
        if step % 32 == 0:
            residual = float(np.linalg.norm(image - fixed))
            if residual < 2e-12:
                break
        fixed = image
    residual = float(np.linalg.norm(alpha * apply(activation(fixed)) - fixed))

    def stats(vector, side):
        part = np.maximum(0, -side * vector[1:])
        hinge = np.maximum(0, part - 0.04 * scales[side])
        return [float(part @ part / math.sqrt(T)), float(hinge @ hinge / math.sqrt(T))]

    output = {
        "kind": kind,
        "base": base,
        "n": n,
        "T": T,
        "steps": step,
        "residual": residual,
        "norm_error_from_contraction": residual / (1 - alpha),
        "max_prefix_div_sqrt_T": energy_max / math.sqrt(T),
        "negative_energy_and_hinge_div_sqrt_T": {
            str(side): {
                "terminal": stats(trajectory, side),
                "damped": stats(fixed, side),
            }
            for side in (1, -1)
        },
    }
    print(json.dumps(output), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("fields", nargs="+")
    for field in parser.parse_args().fields:
        kind, base = field.split(":")
        replay(kind, int(base))
