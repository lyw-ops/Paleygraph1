"""Binary64 control for the R315 signed estimate and its first crossing."""

import json
from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft


ROOT = Path(__file__).resolve().parents[1]
CONTROL = run_path(str(ROOT / "coordination/drafts/round-296-square-order-control-check.py"))
R296 = CONTROL["R296"]
ETA = 1 / 200


def measure(kind, base, symbol, side):
    n = len(symbol)
    T = CONTROL["window"](n)
    a, b = isqrt(T), 4 * T
    half = side * symbol[: n // 2 + 1]
    weights = np.full(half.shape, 2.0 / n)
    weights[[0, -1]] = 1.0 / n
    plus_weights = weights * (half > 0)
    root = np.arange(1, n // 2)
    opposite = n // 2 - root
    square = np.minimum(2 * root, n - 2 * root)

    def K(field):
        return irfft(half * rfft(field), n=n)

    def common_mass(spectrum):
        power = abs(spectrum) ** 2 / n
        return float(2 * np.minimum(np.minimum(power[root], power[opposite]), power[square]).sum())

    floor = np.full(n, 1 / (n * T))
    floor[0] = 1
    floor_scale = 2 * np.sqrt(floor)
    x, y, credit = (np.zeros(n) for _ in range(3))
    first_factor = first_violation = first_quarter = previous = None
    max_identity_error = 0.0
    max_excess = float("-inf")
    for t in range(b + 1):
        positive, negative = R296["cold_factors"](x)
        dx = (K(positive + negative) - x) / 2
        activation = np.hypot(y, floor_scale)
        factor_spectrum = rfft(negative)
        factor_scaled = common_mass(factor_spectrum) / sqrt(T)
        if first_factor is None and factor_scaled > 0.25:
            first_factor = t
        if t == a:
            credit = abs(x)
        if t > a:
            price = credit + ETA * (t - a) / sqrt(n)
            f = np.maximum(-x - price, 0)
            f[0] = 0
            h = negative - f
            spectrum = rfft(f)
            mass = common_mass(spectrum)
            debit = float(f @ price)
            pairing = float(f @ K(h))
            mean = float(f.sum() * h.mean())
            score = mass / 4 + debit + pairing - mean
            rhs = float(plus_weights @ (abs(rfft(dx)) ** 2))
            excess = score - rhs

            # Independent frequency-side expression for the physical price and pairing.
            cross = float(2 * (plus_weights @ (spectrum.conj() * (factor_spectrum - spectrum)).real))
            max_identity_error = max(max_identity_error, abs(cross - debit - pairing + mean))
            max_excess = max(max_excess, excess)
            current = {"t": t, "score": score, "rhs": rhs, "excess": excess}
            if first_violation is None and excess > 0:
                first_violation = {"previous": previous, "current": current}
            if first_quarter is None and score / sqrt(T) > 0.25:
                first_quarter = t
            previous = current
            if t < b:
                credit += R296["warm_positive"](y, activation, floor)
        if t < b:
            x = x + dx
            y = (y + K(activation)) / 2

    return {"kind": kind, "base": base, "side": side, "n": n, "T": T, "a": a, "b": b,
            "eta": ETA, "tested_prefixes": b - a, "first_factor_above_quarter": first_factor,
            "first_score_above_rhs": first_violation, "first_scaled_score_above_quarter": first_quarter,
            "max_excess": max_excess, "max_identity_error": max_identity_error,
            "endpoint": {**current, "common_mass": mass, "full_price": debit, "kernel_pair": pairing,
                         "mean_pair": mean, "hinge_squared": float(f @ f),
                         "factor_scaled_common_mass": factor_scaled,
                         "receivers": int(np.count_nonzero(f))}}


if __name__ == "__main__":
    for prime, square_base in ((10009, 103), (100049, 317), (1032193, 1009)):
        for kind, base in (("prime", prime), ("square", square_base)):
            symbol = CONTROL[kind + "_symbol"](base)
            for side in (1, -1):
                print(json.dumps(measure(kind, base, symbol, side), sort_keys=True, allow_nan=False),
                      flush=True)
