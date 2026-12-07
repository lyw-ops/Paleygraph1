"""Binary64 diagnostics for the signed incoming work on bulk arrival sites."""

import json
import sys
from math import sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft

ROOT = Path(__file__).resolve().parents[1]
CONTROL = run_path(str(ROOT / "coordination/drafts/round-296-square-order-control-check.py"))


def measure(kind, base):
    symbol = CONTROL[kind + "_symbol"](base)
    n = len(symbol)
    T = CONTROL["window"](n)
    b = 4 * T
    x = np.zeros(n)
    work = {s: 0.0 for s in (1, -1)}
    error = {s: 0.0 for s in (1, -1)}
    mark_sum = 0.0
    mu_sum = 0.0
    # The reversed orbit is -x, so both controls use their own arrival sites.
    for _ in range(b):
        phi = np.abs(x)
        phi[0] = np.hypot(2.0, x[0])
        mark_sum += abs(x[0])
        mu_sum += phi.sum() / (2 * sqrt(n))
        h = irfft(rfft(phi) * symbol[: n // 2 + 1], n=n)
        y = (x + h) / 2
        for side in (1, -1):
            old = side * x[1:]
            new = side * y[1:]
            neg = np.maximum(-new, 0.0)
            prev = np.maximum(-old, 0.0)
            incoming = np.dot(neg, old - side * h[1:])
            movement = neg - prev
            loss = np.dot(movement, movement) + 2 * np.dot(neg, np.maximum(old, 0.0))
            residual = np.dot(neg, neg) - np.dot(prev, prev) - incoming + loss
            error[side] = max(error[side], abs(float(residual)))
            work[side] += max(float(incoming), 0.0)
        x = y
    for side in (1, -1):
        neg = np.maximum(-side * x[1:], 0.0)
        row = dict(kind=kind, base=base, n=n, T=T, side=side,
                   N_scaled=float(np.dot(neg, neg)) / sqrt(T),
                   positive_work_scaled=work[side] / sqrt(T),
                   max_balance_error=error[side])
        if kind == "square":
            d = base - 1
            m = n // d
            row.update(ordinary_comb_sum_per_step=float(x[::d].sum()) / b,
                       sufficient_comb_margin=1 - mark_sum / (2 * b)
                       - m / sqrt(n) * mu_sum / b - abs(float(x[0])) / b)
        print(json.dumps(row), flush=True)


if __name__ == "__main__":
    for arg in sys.argv[1:]:
        kind, base = arg.split("=")
        measure(kind, int(base))
