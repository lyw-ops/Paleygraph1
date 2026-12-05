import argparse
import json
import math
import runpy

import numpy as np
from scipy.fft import irfft, rfft

domain = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
warm_positive = domain["R296"]["warm_positive"]
eta_values = (1 / 200, 1 / 1000)


def evaluate(kind, base):
    symbol = domain["square_symbol" if kind == "square" else "prime_symbol"](base)
    n = len(symbol)
    T = domain["window"](n)
    a, b = math.isqrt(T), 4 * T
    alpha = (2 * b - 1) / (2 * b + 1)
    half = symbol[: n // 2 + 1]
    standard_floor = np.full(n, 1 / (n * T))
    standard_floor[0] = 1
    floor_scale = 2 * np.sqrt(standard_floor)

    def cold_activation(z):
        result = np.abs(z)
        result[0] = math.hypot(2, z[0])
        return result

    def apply(z):
        return irfft(half * rfft(z), n=n)

    cold = np.zeros(n)
    warm = np.zeros(n)
    credit = {-1: np.zeros(n), 1: np.zeros(n)}
    for s in range(b):
        activation = np.hypot(warm, floor_scale)
        if s == a:
            for side in credit:
                credit[side] += np.abs(cold)
        if s > a:
            for side in credit:
                credit[side] += warm_positive(side * warm, activation, standard_floor)
        cold = (cold + apply(cold_activation(cold))) / 2
        warm = (warm + apply(activation)) / 2

    fixed = cold.copy()
    for step in range(40 * b):
        image = alpha * apply(cold_activation(fixed))
        if step % 32 == 0 and np.linalg.norm(image - fixed) < 2e-11:
            break
        fixed = image
    error = float(np.linalg.norm(alpha * apply(cold_activation(fixed)) - fixed) / (1 - alpha))
    records = []
    for side in (1, -1):
        signed_fixed = side * fixed
        negative_part = np.maximum(0, -side * cold)
        surplus = negative_part - credit[side]
        surplus[0] = 0
        for eta in eta_values:
            hinge = np.maximum(0, surplus - eta * (b - a) / math.sqrt(n))
            active = hinge > 0
            if not active.any():
                continue
            locations = np.flatnonzero(active)
            ratios = -signed_fixed[active] / hinge[active]
            best = int(np.argmin(ratios))
            site = int(locations[best])
            weaker = hinge[active][ratios < 0.25]
            all_energy = float(hinge @ hinge)
            records.append({
                "side": side,
                "eta": eta,
                "active": int(active.sum()),
                "minimum_signed_ratio": float(ratios[best]),
                "site": site,
                "signed_fixed": float(signed_fixed[site]),
                "hinge": float(hinge[site]),
                "weak_mass_fraction": float(weaker @ weaker / all_energy),
                "weak_mass_over_scale": float(weaker @ weaker / math.sqrt(T)),
            })
    print(json.dumps({"kind": kind, "base": base, "T": T,
                      "pointwise_picard_error_float": error, "records": records}), flush=True)


def prime(k):
    return k >= 2 and all(k % d for d in range(2, math.isqrt(k) + 1))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=4000)
    args = parser.parse_args()
    fields = [("prime", k) for k in range(5, args.limit + 1, 4) if prime(k)]
    fields += [("square", k) for k in range(3, 1 + math.isqrt(args.limit), 2) if prime(k)]
    for kind, base in fields:
        evaluate(kind, base)
