"""Enclose the damped zero-floor energy at the prescribed window scale."""

import argparse
from decimal import Decimal
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np


RESEARCH = Path(__file__).resolve().parent
ORBIT = runpy.run_path(str(RESEARCH / "paley-220-pair-spread-census-orbit.py"))
from square_control import square_field_sign


def solve(kernel, size, horizon):
    damping = horizon / (horizon + 2)
    z = np.zeros(size)
    limit = 24 * horizon
    for step in range(1, limit + 1):
        update = damping * kernel(ORBIT["activation"](z))
        if ORBIT["sq"](update - z) < 1e-22:
            return z, step
        z = update
    return z, limit


def undamped_diagnostics(kernel, size, horizon):
    z = np.zeros(size)
    average = np.zeros_like(z)
    peak = 0.0
    for _ in range(horizon):
        z = (z + kernel(ORBIT["activation"](z))) / 2
        average += z
        peak = max(peak, ORBIT["sq"](z))
    return ORBIT["sq"](z), peak, ORBIT["sq"](average / horizon)


def expand(half):
    return half + half[-2:0:-1]


def enclose(sign, trial, horizon):
    scale = 10**14
    half = [round(float(x) * scale) for x in trial]
    n = 2 * (len(half) - 1)
    full = expand(half)
    active = list(map(abs, full))
    active[0] = arb(half[0] ** 2 + 4 * scale**2).sqrt()
    trial_dft = acb.dft(full)
    active_dft = acb.dft(active)
    damping = arb(horizon) / (horizon + 2)
    residual_sq = sum(
        (1 if i in (0, n // 2) else 2) * abs(damping * int(s) * a - x)**2
        for i, (s, a, x) in enumerate(zip(sign, active_dft, trial_dft))
    ) / (n * scale**2)
    error = residual_sq.sqrt().upper() * (horizon + 2) / 2
    trial_norm = arb(sum(x*x for x in full)).sqrt() / scale
    return (trial_norm - error).max(arb(0))**2, (trial_norm + error)**2, error


def formatted(value, upward):
    scale = 10**9
    scaled = value * scale
    rounded = scaled.upper().ceil() if upward else scaled.lower().floor()
    return str(Decimal(int(rounded.unique_fmpz())) / scale)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--precision", type=int, default=128)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if args.precision < 64:
        parser.error("use at least 64 bits of precision")
    ctx.prec = args.precision
    cases = [(p, None) for p in args.primes] + [(h*h, h) for h in args.square_roots]
    for order, square_root in cases:
        if square_root is None:
            n, sign = ORBIT["field"](order)
        else:
            full_sign = square_field_sign(square_root)
            n = len(full_sign)
            sign = full_sign[: n // 2 + 1]
        t = round(n ** (1 / 3))
        t += t**3 < n
        horizon = 4 * t
        kernel = ORBIT["kernel"](n, sign)
        trial, steps = solve(kernel, len(sign), horizon)
        lo, hi, error = enclose(sign, trial, horizon)
        endpoint, peak, average = undamped_diagnostics(kernel, len(sign), horizon)
        print(json.dumps(dict(
            order=order, square_root=square_root, n=n, T=t, horizon=horizon, steps=steps,
            damped_energy_lower=formatted(lo, False), damped_energy_upper=formatted(hi, True),
            trial_distance_upper=formatted(error, True),
            damped_energy_over_sqrt_T_upper=formatted(hi / arb(t).sqrt(), True),
            undamped_endpoint=endpoint, undamped_maximum=peak, undamped_average_energy=average,
        )), flush=True)


if __name__ == "__main__":
    main()
