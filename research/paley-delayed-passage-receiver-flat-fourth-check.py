"""Replay the flat receiver and source level sets on two actual short blocks."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy
from types import SimpleNamespace

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-unaveraged-cubic-check.py"))
ORBIT, states, full, select_outputs = (BASE[key] for key in ("ORBIT", "states", "full", "select_outputs"))


def level_sets(values, scores):
    active = np.flatnonzero(values > 0)
    if not active.size:
        return active, 0.0, 0.0
    order = active[np.argsort(-values[active], kind="stable")]
    heights = values[order]
    widths = heights - np.r_[heights[1:], 0]
    prefix_scores = np.cumsum(scores[order])
    endpoints = np.flatnonzero(widths > 0)
    best = endpoints[np.argmax(prefix_scores[endpoints])]
    integral = np.dot(widths, prefix_scores)
    error = abs(integral - np.dot(values, scores))
    return order[:best + 1], float(prefix_scores[best]), float(error)


def replay(prime):
    n, half_sign = ORBIT["field"](prime)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, stop = isqrt(T), 4 * T - 1
    apply_half = ORBIT["kernel"](n, half_sign)
    params = SimpleNamespace(eta=.001, level=0, credit_cap=.35, relative_credit=4,
                             comparability=.01, band_factor=512, block=1)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(
        n, half_sign, T, a, stop + 1, apply_half, params
    )
    lag = min(ceil(2 * sqrt(T)), (stop - a) // 3)
    starts = np.arange(a + 1, a + 4)
    selected_times = set(np.r_[starts, starts + lag])
    rows = {t: (full(u), full(v)) for t, _, u, v, _, _, _ in states(n, floor, apply_half, stop)
            if t in selected_times}
    plus = [np.mean([rows[t + shift][0] for t in starts], axis=0) for shift in (0, lag)]
    minus = [np.mean([rows[t + shift][1] for t in starts], axis=0) for shift in (0, lag)]
    Y = minus[1] - minus[0]
    f = full(receiver) * (Y > 0)
    f[0] = 0
    support = np.argsort(-f * Y, kind="stable")[:max(1, int(.06 * sqrt(n)))]
    support = support[f[support] > 0]
    sign = full(half_sign)
    kernel = fft.ifft(sign).real
    g = np.zeros(n)
    local = kernel[(support[:, None] - support) % n]
    g[support] = np.linalg.solve(np.eye(len(support)) + local, f[support])
    assert support.size and np.all(g >= 0)

    h = fft.ifft(sign * fft.fft(g)).real
    beta = f[support].sum() / T
    peak = np.maximum(*minus)
    mask = (np.maximum(*plus) <= .08 / T) & (abs(h) >= 1e-6 / T)
    mask &= (abs(h) <= 8192 * beta**2 / sqrt(T))
    mask &= (abs(h) >= .001 * peak) & (peak >= .001 * abs(h))
    mask[np.r_[support, 0]] = False
    b = mask * Y
    transport = fft.ifft(sign * fft.fft(b)).real
    S, flat_score, input_error = level_sets(g, -transport)
    assert flat_score > 0 and input_error < 1e-12
    indicator = np.zeros(n)
    indicator[S] = 1
    v = fft.ifft(sign * fft.fft(indicator)).real
    pos = level_sets(np.maximum(b, 0), -v)
    neg = level_sets(np.maximum(-b, 0), v)
    D, score, _ = max((pos, neg), key=lambda item: item[1])
    assert score > 0 and max(pos[2], neg[2]) < 1e-12
    sigma = -np.sign(b[D[0]])
    direct = np.sum(kernel[(D[:, None] - S) % n])
    assert abs(sigma * direct - score) < 1e-11
    assert abs(np.dot(v, b) + flat_score) < 1e-12
    indicator_spectrum = fft.fft(indicator)
    p2, p3, p4 = [fft.ifft(indicator_spectrum * fft.fft(kernel**power)).real
                  for power in (2, 3, 4)]
    distinct = np.sum(v**4 - 6 * v**2 * p2 + 3 * p2**2 + 8 * v * p3 - 6 * p4)
    return {
        "prime": prime, "input_size": len(S), "output_size": len(D),
        "input_layer_error": input_error, "output_layer_error": max(pos[2], neg[2]),
        "rectangle_error": float(abs(sigma * direct - score)),
        "rectangle_scaled": float(score / T**1.75),
        "fourth_scaled": float(np.sum(v**4) * sqrt(T)),
        "distinct_mean_scaled": float(sqrt(prime) * n * distinct / len(S)**4),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", default=[997, 12553, 100049])
    for p in parser.parse_args().primes:
        print(json.dumps(replay(p)), flush=True)
