import argparse
import json
import math
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import irfft, rfft

domain = runpy.run_path(str(Path(__file__).with_name("replay.py")))["domain"]


def replay(kind, base):
    symbol = domain["square_symbol" if kind == "square" else "prime_symbol"](base)
    n = len(symbol)
    T = domain["window"](n)
    a, b = math.isqrt(T), 4 * T
    half = symbol[: n // 2 + 1]
    alpha = (2 * b - 1) / (2 * b + 1)
    floor = np.full(n, 1.0 / (n * T))
    floor[0] = 1.0

    def activation(image):
        row = np.abs(image)
        row[0] = math.hypot(2, image[0])
        return row

    def apply(row):
        return irfft(half * rfft(row), n=n)

    cold = np.zeros(n)
    warm = np.zeros(n)
    credit = {1: np.zeros(n), -1: np.zeros(n)}
    for s in range(b):
        warm_activation = np.hypot(warm, 2 * np.sqrt(floor))
        if s == a:
            for side in credit:
                credit[side] += np.abs(cold)
        if s > a:
            for side in credit:
                credit[side] += domain["R296"]["warm_positive"](side * warm, warm_activation, floor)
        cold = (cold + apply(activation(cold))) / 2
        warm = (warm + apply(warm_activation)) / 2
    fixed = cold.copy()
    for step in range(40 * b):
        image = alpha * apply(activation(fixed))
        if step % 32 == 0 and np.linalg.norm(image - fixed) < 2e-12:
            break
        fixed = image
    residual = float(np.linalg.norm(alpha * apply(activation(fixed)) - fixed))

    threshold = (b - a) / (200 * math.sqrt(n))
    data = {}
    for side in (1, -1):
        terminal_negative = np.maximum(0, -side * cold[1:])
        damped_signed = side * fixed[1:]
        hinge = np.maximum(0, terminal_negative - credit[side][1:] - threshold)
        hinge_energy = float(hinge @ hinge)
        measurement = {
            "credited_norm_div_T_quarter": math.sqrt(hinge_energy) / T**0.25,
            "receivers": int((hinge > 0).sum()),
        }
        if hinge_energy > 0:
            for gamma in (0.25, 0.5, 1.0):
                comparable = np.abs(damped_signed) >= gamma * terminal_negative
                weak = hinge[~comparable]
                opposite = hinge[comparable & (damped_signed > 0)]
                measurement[f"weak_and_opposite_energy_fraction_gamma_{gamma}"] = [
                    float(weak @ weak) / hinge_energy,
                    float(opposite @ opposite) / hinge_energy,
                ]
        data[side] = measurement
    result = {"kind": kind, "base": base, "T": T, "b": b, "residual": residual, "sides": data}
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("fields", nargs="+")
    for field in parser.parse_args().fields:
        kind, base = field.split(":")
        replay(kind, int(base))
