"""Replay the R305 exact-sector trial comparison from the Paley checkout."""
import argparse
import json
import math
import runpy

import numpy as np
from flint import acb, arb, ctx
from scipy.fft import irfft, rfft

symbols = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
interval_symbols = runpy.run_path("research/paley-303-abel-sign-cone-check.py")
ctx.prec = 160


def certified_dyadic(value):
    numerator, denominator = float(value).as_integer_ratio()
    return arb(numerator) / denominator


def certified_multiplier(symbol, vector):
    transformed = acb.dft(vector)
    return [
        value.real
        for value in acb.dft(
            [a * b for a, b in zip(symbol, transformed)], inverse=True
        )
    ]


def propose(inverse, h, n, depth):
    column = irfft(inverse, n=n)
    root = column[0]
    initial = column / root
    multiplier = np.zeros(n)
    momentum = multiplier.copy()
    time = 1.0

    def response(weights):
        image = irfft(inverse * rfft(weights), n=n)
        return initial + image - image[0] * initial

    for _ in range(depth):
        state = response(momentum)
        proposed = np.maximum(momentum - 2 * state / h, 0)
        proposed[0] = 0
        next_time = (1 + math.sqrt(1 + 4 * time**2)) / 2
        if (momentum - proposed) @ (proposed - multiplier) > 0:
            momentum = proposed.copy()
            next_time = 1.0
        else:
            momentum = proposed + ((time - 1) / next_time) * (proposed - multiplier)
        multiplier, time = proposed, next_time

    row = response(multiplier)
    padding = max(0.0, -row.min()) + 1e-13
    repaired = (row + padding) / (1 + padding)
    mean = repaired.mean()
    upper = n * mean**2 + 2 * np.linalg.norm(repaired - mean)**2 / h
    lower = 1 / root - multiplier @ (row + initial)
    return multiplier, lower, upper


def hard_interval(signed_symbol, h, multiplier):
    n = len(signed_symbol)
    inverse = [arb(h) / 2 if sign > 0 else arb(0) for sign in signed_symbol]
    inverse[0] = arb(1)
    column = certified_multiplier(inverse, [arb(int(i == 0)) for i in range(n)])
    exact_weights = [certified_dyadic(weight) for weight in multiplier]
    assert exact_weights[0].is_zero() and all(weight >= 0 for weight in exact_weights)
    image = certified_multiplier(inverse, exact_weights)
    initial = [value / column[0] for value in column]
    row = [a + b - image[0] * a for a, b in zip(initial, image)]
    lower = 1 / column[0] - sum(
        weight * (u + v) for weight, u, v in zip(exact_weights, row, initial)
    )
    padding = max(arb(0), -min(value.lower() for value in row))
    repaired = [(value + padding) / (1 + padding) for value in row]
    mean = sum(repaired) / n
    upper = n * mean**2 + 2 * sum((value - mean)**2 for value in repaired) / h
    assert lower.lower() <= upper.upper()
    return lower, upper


def soft_capacity(signed_symbol, h, certify):
    n = len(signed_symbol)
    energy = [
        arb(2) / h if sign > 0 else arb(2 * h) if sign < 0 else arb(1)
        for sign in signed_symbol
    ]
    transform = [(1 - value) / (1 + value) for value in energy]
    symbol = np.array([float(value) for value in transform[: n // 2 + 1]])
    state = np.zeros(n)
    for _ in range(40 * h):
        activation = abs(state)
        activation[0] = math.hypot(2, state[0])
        state = irfft(symbol * rfft(activation), n=n)
    if not certify:
        return 4 / (math.hypot(2, state[0]) + state[0])**2

    trial = [certified_dyadic(value) for value in state]
    activation = [abs(value) for value in trial]
    activation[0] = (4 + trial[0]**2).sqrt()
    image = certified_multiplier(transform, activation)
    residual = sum((a - b)**2 for a, b in zip(trial, image)).sqrt().upper()
    margin = 1 - max(abs(value).upper() for value in transform)
    mark = trial[0] + arb(0, (residual / margin).upper())
    return 4 / ((4 + mark**2).sqrt() + mark)**2


def replay(base, degree, depth):
    certify = depth is None
    if certify:
        symbol = interval_symbols["field_symbol"](base, degree)
    else:
        kind = "prime" if degree == 1 else "square"
        symbol = [int(value) for value in symbols[kind + "_symbol"](base)]
    n = len(symbol)
    T = symbols["window"](n)
    L = arb(T + 2).log() / 2
    h = int((L * arb(T)**(arb(3) / 4)).ceil().unique_fmpz())
    if certify:
        depth = 1024 if h <= 6 else 2048

    rows = []
    for sign in (1, -1):
        signed = [sign * value for value in symbol]
        inverse = h / 2 * (np.array(signed[: n // 2 + 1]) > 0)
        inverse[0] = 1
        multiplier, lo, hi = propose(inverse, h, n, depth)
        if certify:
            lo, hi = hard_interval(signed, h, multiplier)
        soft = soft_capacity(signed, h, certify)
        rows.append((lo, hi, soft))
        print(json.dumps({
            "field": base**degree, "h": h, "side": sign, "iterations": depth,
            "hard_lower": str(lo), "hard_upper": str(hi), "soft": str(soft),
            "outward": certify,
        }), flush=True)

    first, second = rows
    lower, upper, soft = (a * b for a, b in zip(first, second))
    print(json.dumps({
        "field": base**degree, "h": h, "hard_product_lower": str(lower),
        "hard_product_upper": str(upper), "soft_product": str(soft),
        "outward": certify,
    }), flush=True)
    return lower, upper, soft


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--large", action="store_true", help="Run large binary64 diagnostics")
arguments = parser.parse_args()
if arguments.large:
    for case in ((100049, 1, 1024), (317, 2, 1024),
                 (1032193, 1, 2048), (1009, 2, 2048)):
        replay(*case)
else:
    for prime, base in ((1009, 31), (10193, 103)):
        a = replay(prime, 1, None)
        b = replay(base, 2, None)
        assert a[0].lower() > a[2].upper()
        assert b[0].lower() > b[2].upper()
        assert a[1].upper() < b[0].lower()
