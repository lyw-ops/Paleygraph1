"""Binary64 four-way prefix screen for the R316 full-price return."""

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


def screen(kind, base, symbol, side):
    n = len(symbol)
    T = CONTROL["window"](n)
    a, b = isqrt(T), 4 * T
    L = 2 * T ** (1 / 8)
    half = side * symbol[: n // 2 + 1]
    weights = np.full(len(half), 2.0 / n)
    weights[[0, -1]] = 1.0 / n
    positive_weights = weights * (half > 0)
    roots = np.arange(1, n // 2)
    opposites = n // 2 - roots
    squares = np.minimum(2 * roots, n - 2 * roots)

    def convolve(row):
        return irfft(half * rfft(row), n=n)

    floor = np.full(n, 1 / (n * T))
    floor[0] = 1
    floor_scale = 2 * np.sqrt(floor)
    x, y = np.zeros(n), np.zeros(n)
    envelope = np.zeros(len(half))
    previous = first_crossing = None
    largest_excess = -np.inf
    largest_price_error = 0.0
    for t in range(b + 1):
        positive, A = R296["cold_factors"](x)
        activation = np.hypot(y, floor_scale)
        if t == a:
            credit = abs(x)
        if t >= a:
            A_hat = rfft(A)
            np.maximum(envelope, abs(A_hat), out=envelope)
        if t > a:
            price = credit + ETA * (t - a) / sqrt(n)
            f = np.maximum(-x - price, 0)
            f[0] = 0
            h = A - f
            F = rfft(f)
            power = abs(F) ** 2 / n
            mass = float(2 * np.minimum.reduce(
                (power[roots], power[opposites], power[squares])).sum())
            squared = float(f @ f)
            persistent = abs(F) > L * envelope
            signed = -2 * positive_weights * (F.conj() * (A_hat - F)).real
            restricted = float(signed[persistent].sum())
            visible_budget = float(positive_weights @ (envelope ** 2))
            rhs = L * L * visible_budget + restricted / (2 * (1 - 1 / L))
            excess = mass / 4 - rhs
            largest_excess = max(largest_excess, excess)
            debit = float(f @ price)
            kernel_pair = float(f @ convolve(h))
            mean_pair = float(f.sum() * h.mean())
            full_return = mean_pair - kernel_pair - debit
            largest_price_error = max(largest_price_error, abs(full_return - signed.sum()))
            record = {"t": t, "common_mass": mass, "hinge_squared": squared,
                      "high_branch": bool(mass >= squared / 2), "positive_envelope_squared": visible_budget,
                      "restricted_return": restricted, "rhs": rhs, "excess": excess,
                      "full_price": debit, "kernel_pair": kernel_pair, "mean_pair": mean_pair,
                      "full_return": full_return, "cap_excess": full_return - squared / 16}
            if first_crossing is None and excess > 0:
                first_crossing = {"previous": previous, "current": record}
            previous = record
            if t < b:
                credit += R296["warm_positive"](y, activation, floor)
        if t < b:
            x += (convolve(positive + A) - x) / 2
            y = (y + convolve(activation)) / 2

    return {"kind": kind, "base": base, "side": side, "n": n, "T": T, "a": a,
            "b": b, "L": L, "eta": ETA, "prefixes": b - a, "endpoint": previous,
            "first_crossing": first_crossing, "max_excess": largest_excess,
            "max_price_error": largest_price_error}


if __name__ == "__main__":
    for prime, square in ((10009, 103), (100049, 317), (1032193, 1009)):
        for kind, base in (("prime", prime), ("square", square)):
            symbol = CONTROL[kind + "_symbol"](base)
            for side in (1, -1):
                print(json.dumps(screen(kind, base, symbol, side), sort_keys=True,
                                 allow_nan=False), flush=True)
