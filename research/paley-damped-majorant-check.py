"""Certify delayed-window energy from a finite Abel activation average."""

import argparse
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np


CHECK = runpy.run_path(str(Path(__file__).with_name("paley-damped-window-certificate.py")))
ORBIT = CHECK["ORBIT"]


def activation_average(kernel, size, horizon, steps):
    r = 1 / (horizon + 1)
    z = np.zeros(size)
    u = np.zeros(size)
    survival = 1.0
    for _ in range(steps):
        active = ORBIT["activation"](z)
        u += (r * survival) * active
        z = (z + kernel(active)) / 2
        survival *= 1 - r
    return u + survival * ORBIT["activation"](z)


def enclose(half, sign, horizon):
    scale = 10**14
    rounded = [round(float(entry) * scale) for entry in half]
    full = CHECK["expand"](rounded)
    multiplier = CHECK["expand"]([int(s) for s in sign])
    n = len(full)
    sqrt_n = arb(n).sqrt()
    d = arb(horizon) / (horizon + 2)
    metric_weight = (1 - d*d) / 4
    u = [arb(value) / scale for value in full]
    transformed = acb.dft(full)
    ku = acb.dft([v*s for v, s in zip(transformed, multiplier)], inverse=True)
    x = [(value + (d / scale) * image.real) / 2 for value, image in zip(u, ku)]
    y = [value - left for value, left in zip(u, x)]
    if not (x[0] > 0 and y[0] > 0):
        raise ArithmeticError("root pair failed its strict positivity check")
    m = [arb(0)] + [(-left).max(-right).max(arb(0)) for left, right in zip(x[1:], y[1:])]
    mean_u = sum(u) / n
    mean_m = sum(m) / n
    normalization = sqrt_n * (mean_u / 2 + mean_m)
    if not normalization > 0:
        raise ArithmeticError("nonpositive trial normalization")
    root = (x[0] * y[0]).sqrt() / normalization
    shortfall = (1 - root).max(arb(0))
    norm_squared = sum(
        ((value - mean_u + (price - mean_m) / (2 * metric_weight)) / normalization)**2
        for value, price in zip(u, m)
    )
    norm = norm_squared.sqrt()
    energy = d*d * (norm + (norm_squared + 2 * shortfall / metric_weight).sqrt())**2
    return norm_squared, shortfall, sqrt_n * mean_m, energy


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--horizons", type=int, nargs="+", default=[1, 4])
    parser.add_argument("--precision", type=int, default=128)
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or min(args.horizons) <= 0:
        parser.error("supply field orders and positive horizon multiples")
    ctx.prec = args.precision
    cases = [(p, None) for p in args.primes] + [(h*h, h) for h in args.square_roots]
    for order, square_root in cases:
        if square_root is None:
            if not ORBIT["prime"](order):
                parser.error(f"{order} is not an eligible prime")
            n, sign = ORBIT["field"](order)
        else:
            full_sign = CHECK["square_field_sign"](square_root)
            n = len(full_sign)
            sign = full_sign[: n // 2 + 1]
        t = round(n ** (1 / 3))
        t += t**3 < n
        horizon = 4 * t
        kernel = ORBIT["kernel"](n, sign)
        for multiple in args.horizons:
            steps = multiple * horizon
            u = activation_average(kernel, len(sign), horizon, steps)
            norm, shortfall, price, energy = enclose(u, sign, horizon)
            upper = CHECK["formatted"]
            print(json.dumps(dict(
                order=order, square_root=square_root, T=t, orbit_steps=steps,
                corrected_norm_squared_upper=upper(norm, True),
                root_shortfall_upper=upper(shortfall, True),
                normalized_negative_price_upper=upper(price, True),
                damped_energy_upper=upper(energy, True),
            )), flush=True)


if __name__ == "__main__":
    main()
