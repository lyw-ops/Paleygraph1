"""Binary64 screen for a two-frequency comparison on the full credited hinge."""

import json
from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft


ROOT = Path(__file__).resolve().parents[1]
CONTROL = run_path(str(ROOT / "coordination/drafts/round-296-square-order-control-check.py"))
WARM_POSITIVE = CONTROL["R296"]["warm_positive"]
ETAS = (1 / 800, 1 / 200, 1 / 50)


def measure(kind, base):
    symbol = CONTROL[kind + "_symbol"](base)
    n = len(symbol)
    T = CONTROL["window"](n)
    a, b = isqrt(T), 4 * T
    half = symbol[: n // 2 + 1]
    floor = np.full(n, 1 / (n * T))
    floor[0] = 1
    scale = 2 * np.sqrt(floor)
    x, y = np.zeros(n), np.zeros(n)
    # Under reversal x and y change sign, while the warm activation is even.
    banks = {}
    root = np.arange(1, n // 2)
    opposite = n // 2 - root
    doubled = np.minimum(2 * root, n - 2 * root)
    for t in range(b + 1):
        if t == a:
            banks = {side: abs(x) for side in (1, -1)}
        if t == b:
            for side, bank in banks.items():
                for eta in ETAS:
                    f = np.maximum(-side * x - bank - eta * (t - a) / sqrt(n), 0)
                    f[0] = 0
                    power = abs(rfft(f)) ** 2 / n
                    diff = power[root] - power[opposite]
                    best = float(2 * np.minimum(power[root], power[opposite]).sum())
                    common = float(2 * np.minimum.reduce(
                        [power[root], power[opposite], power[doubled]]).sum())
                    energy = float(f @ f)
                    # Interior frequencies have two conjugate copies. The two
                    # exceptional frequencies exchange with one another.
                    cap = 2 * energy / n
                    contrast = 2 * float(np.minimum(abs(diff) / 2, cap).sum())
                    contrast += 2 * min(abs(power[0] - power[-1]) / 2, cap)
                    tol = 1e-11 * max(1, energy)
                    assert common <= best + tol and best + contrast <= energy + tol
                    yield dict(kind=kind, base=base, side=side, n=n, T=T, a=a, b=b,
                               eta=eta, energy=energy, common=common, pair_min=best,
                               clipped_contrast=contrast, receivers=int(np.count_nonzero(f)))
        if t < b:
            phi = abs(x)
            phi[0] = np.hypot(x[0], 2)
            warm = np.hypot(y, scale)
            if t > a:
                for side, bank in banks.items():
                    bank += WARM_POSITIVE(side * y, warm, floor)
            x = (x + irfft(half * rfft(phi), n=n)) / 2
            y = (y + irfft(half * rfft(warm), n=n)) / 2


if __name__ == "__main__":
    for kind, bases in (("prime", (10009, 10037, 100049, 100069, 1032193)),
                        ("square", (103, 317, 1009))):
        for base in bases:
            for row in measure(kind, base):
                print(json.dumps(row, sort_keys=True, allow_nan=False), flush=True)
