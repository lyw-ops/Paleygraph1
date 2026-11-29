"""Enclose the actual damped root drift at matched positive and zero floors."""

import argparse
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np


SOURCE = runpy.run_path(str(Path(__file__).with_name("paley-damped-window-certificate.py")))
ORBIT = SOURCE["ORBIT"]


def propose(kernel, size, n, damping, tau, limit):
    row = np.zeros(size)
    floor = np.full(size, 2 * np.sqrt(tau / n))
    floor[0] = 2
    for _ in range(limit):
        update = damping * kernel(np.hypot(row, floor))
        if ORBIT["sq"](update - row) < 1e-24:
            break
        row = update
    return row


def enclose(sign, proposal, n, damping, tau):
    scale = 10**15
    half = [arb(round(float(value) * scale)) / scale for value in proposal]
    row = SOURCE["expand"](half)
    omega = [arb(1)] + [tau / n] * (n - 1)
    square = [(x*x + 4*a).sqrt() for x, a in zip(row, omega)]
    active_dft, trial_dft = acb.dft(square), acb.dft(row)
    residual_sq = sum(
        (1 if i in (0, n // 2) else 2) * abs(damping * int(s) * a - x).upper()**2
        for i, (s, a, x) in enumerate(zip(sign, active_dft, trial_dft))
    ) / n
    error = (residual_sq.upper().sqrt() / (1 - damping)).upper()
    root_log = (half[0] / 2).asinh()
    root_radius = (error / 2).upper()
    root = root_log + arb(0, root_radius)
    if tau.is_zero():
        total = root
    else:
        bulk_scale = 2 * (tau / n).sqrt()
        bulk_log = sum((x / bulk_scale).asinh() for x in row[1:]) * tau / n
        total_radius = (error * (1 + (1 - arb(1) / n) * tau).sqrt() / 2).upper()
        total = root_log + bulk_log + arb(0, total_radius)
    return root, total, error


def interval(value):
    return [SOURCE["formatted"](value, False), SOURCE["formatted"](value, True)]


def replay(order, square_root, n, sign):
    T = round(n ** (1/3))
    T += T**3 < n
    width_ratios = ((4*T + 1) * (-arb(1) / 4).exp(), arb(4*T + 1))
    dampings = [(ratio - 1) / (ratio + 1) for ratio in width_ratios]
    kernel = ORBIT["kernel"](n, sign)
    multiplier = arb(T).sqrt()
    for label, tau in [("zero", arb(0)), ("original", 1 / arb(T)),
                       ("wide", 1 / arb(T**3).sqrt().sqrt())]:
        roots, totals, errors = [], [], []
        for damping in dampings:
            proposal = propose(kernel, len(sign), n, float(damping), float(tau), 96*T)
            root, total, error = enclose(sign, proposal, n, damping, tau)
            roots.append(root)
            totals.append(total)
            errors.append(SOURCE["formatted"](error, True))
        print(json.dumps(dict(
            order=order, square_root=square_root, T=T, floor=label,
            scaled_mark_drift=interval(multiplier * (roots[1] - roots[0])),
            scaled_weighted_drift=interval(multiplier * (totals[1] - totals[0])),
            endpoint_state_error_upper=errors,
        )), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[997, 4093, 22769, 100049])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 97])
    args = parser.parse_args()
    ctx.prec = 128
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"{p} is not an eligible prime")
        n, sign = ORBIT["field"](p)
        replay(p, None, n, sign)
    for root in args.square_roots:
        sign = SOURCE["square_field_sign"](root)
        n = len(sign)
        replay(root**2, root, n, sign[:n // 2 + 1])


if __name__ == "__main__":
    main()
