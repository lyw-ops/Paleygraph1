"""Localization experiment for the first gate (binary64, diagnostic only).

Question: when the cold orbit of a genuine prime stops gaining energy and the
orbit of a square order does not, which quantity carries the difference?

Three probes, all on the original zero-start cold midpoint orbit with unit soft
mark, x_{t+1} = (x_t + K phi_t)/2, b = 4T:

  split    energy on the frequencies of one subgroup (period-d functions) versus
           the rest, along the orbit;
  unplant  a square order whose subfield frequencies get a fresh random symmetric
           +-1 symbol (is the subfield the whole difference?);
  plant    a genuine prime whose symbol is overwritten by a constant sign on the
           frequencies of one subgroup of order d (how large must a coherent
           subgroup be before the energy runs away?).

The planted and unplanted operators are synthetic reflections. They are not
Paley operators of any field; they are used only to locate a threshold.
"""
import argparse
import json
import sys
from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "python"))
CONTROL = run_path(str(HERE / "round-296-square-order-control-check.py"))
prime_symbol, square_symbol, window = CONTROL["prime_symbol"], CONTROL["square_symbol"], CONTROL["window"]


def is_prime(x):
    return x > 1 and all(x % k for k in range(2, isqrt(x) + 1))


def find_prime(target_n, ratio):
    """A prime p = 1 mod 4 with n = (p-1)/2 = d*m, n near target_n, d near ratio*sqrt(n)."""
    d0 = max(2, round(ratio * sqrt(target_n)))
    for spread in range(0, 400):
        for d in {d0 + spread, max(2, d0 - spread)}:
            m0 = round(target_n / d)
            for shift in range(0, 60):
                for m in {m0 + shift, max(2, m0 - shift)}:
                    n = d * m
                    if n % 2 == 0 and is_prime(2 * n + 1):
                        return 2 * n + 1, d, m
    raise ValueError((target_n, ratio))


def orbit(symbol, d, record):
    """Cold orbit to b = 4T; energies on the period-d frequencies (constant mode excluded)."""
    n = len(symbol)
    assert symbol[0] == 0 and np.array_equal(symbol[1:], symbol[:0:-1]) and np.all(np.abs(symbol[1:]) == 1)
    half = symbol[: n // 2 + 1]
    T = window(n)
    b = 4 * T
    x = np.zeros(n)
    rows, sum_g, positive = {}, 0.0, 0
    k = irfft(half, n=n)                       # K e_0
    # Comb-mean recursion. If the symbol equals one sign eps on every nonzero
    # multiple of m = n/d, then K commutes with the average over i = c mod d and
    #   y_{t+1} = (y_t + eps*(a_t - 2 mu_t/sqrt n))/2,
    # y_t, a_t the means of x_t, phi_t over the comb i = 0 mod d. Jensen gives
    # a_t >= |y_t| + delta_t/m, delta_t = phi_t(0) - |x_t(0)|, hence
    #   eps*y_b >= sum_{t<b} (delta_t/(2m) - mu_t/sqrt n).
    comb = {"lower_bound_times_m": 0.0, "identity_residual": 0.0, "sum_abs_mark": 0.0, "sum_mu": 0.0}
    eps = None
    if d:
        values = symbol[np.arange(1, d) * (n // d)]
        if np.all(values == values[0]):
            eps = float(values[0])
    y_next = None
    for t in range(b + 1):
        phi = np.abs(x)
        phi[0] = sqrt(4 + x[0] ** 2)
        if d and eps is not None and y_next is not None:
            comb["identity_residual"] = max(comb["identity_residual"], abs(float(x[::d].mean()) - y_next))
        if t < b:
            g = float(k @ x - phi.sum() / sqrt(n))
            if g > 0:
                sum_g += g
                positive += 1
            if d:
                m = n // d
                mu = float(phi.sum() / (2 * sqrt(n)))
                comb["lower_bound_times_m"] += float(phi[0] - abs(x[0])) / 2 - mu * m / sqrt(n)
                comb["sum_abs_mark"] += abs(float(x[0]))
                comb["sum_mu"] += mu
                if eps is not None:
                    y_next = (float(x[::d].mean()) + eps * (float(phi[::d].mean()) - 2 * mu / sqrt(n))) / 2
        if t in record:
            row = {"E": float(x @ x)}
            if d:
                power = np.abs(rfft(x)) ** 2 / n
                step = n // d
                idx = np.arange(step, n // 2 + 1, step)
                weight = np.where(2 * idx == n, 1.0, 2.0)
                row["E_subgroup"] = float((power[idx] * weight).sum())
                row["comb_mean"] = float(x[::d].mean())       # mean over the comb i = 0 mod d
                row["comb_mean_times_m"] = float(x[::d].mean() * (n // d))
            rows[t] = row
        if t == b:
            break
        x = (x + irfft(half * rfft(phi), n=n)) / 2
    comb["coherent_sign"] = eps
    return T, b, rows, sum_g, positive, comb


def subgroup_mask(n, d):
    mask = np.zeros(n, dtype=bool)
    mask[np.arange(1, d) * (n // d)] = True
    return mask


def report(tag, symbol, d, extra):
    n = len(symbol)
    T = window(n)
    record = sorted({T, 2 * T, 3 * T, 4 * T})
    T, b, rows, sum_g, positive, comb = orbit(symbol, d, record)
    out = {"case": tag, "n": n, "T": T, "d": d, "m": n // d if d else None,
           "d_over_sqrt_n": d / sqrt(n) if d else None, "sum_g": sum_g,
           "positive_times": positive, "E_b_over_sqrt_T": rows[b]["E"] / sqrt(T)}
    out.update(extra)
    out["rows"] = {str(t): rows[t] for t in record}
    if d:
        m = n // d
        out["comb"] = comb
        out["model"] = {"slope_factor": 1 - m / sqrt(n),
                        "comb_mean_times_m": b * (1 - m / sqrt(n)),
                        "E_subgroup": b * b / m * max(0.0, 1 - m / sqrt(n)) ** 2}
        out["E_rest_b"] = rows[b]["E"] - rows[b]["E_subgroup"]
        out["growth_2T_to_4T"] = rows[b]["E_subgroup"] / max(rows[2 * T]["E_subgroup"], 1e-300)
    print(json.dumps(out), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target-n", type=int, nargs="*", default=[])
    parser.add_argument("--ratios", type=float, nargs="*", default=[0.35, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.41, 2.0])
    parser.add_argument("--coherence", type=float, nargs="*", default=[1.0])
    parser.add_argument("--sign", type=int, nargs="*", default=[1])
    parser.add_argument("--unplant", type=int, nargs="*", default=[])
    parser.add_argument("--seed", type=int, default=309)
    parser.add_argument("--skip-genuine", action="store_true")
    args = parser.parse_args()
    rng = np.random.default_rng(args.seed)

    for r in args.unplant:
        symbol = square_symbol(r)
        n, d = len(symbol), r - 1
        mask = subgroup_mask(n, d)
        report("square genuine", symbol, d, {"base": r, "subgroup_mean_symbol": float(symbol[mask].mean())})
        fresh = symbol.copy()
        idx = np.nonzero(mask)[0]
        lower = idx[idx <= n // 2]
        signs = rng.choice([-1.0, 1.0], size=len(lower))
        fresh[lower] = signs
        fresh[(n - lower) % n] = signs
        report("square unplanted", fresh, d, {"base": r, "subgroup_mean_symbol": float(fresh[mask].mean())})

    for target in args.target_n:
        for ratio in args.ratios:
            p, d, m = find_prime(target, ratio)
            symbol = prime_symbol(p)
            n = len(symbol)
            mask = subgroup_mask(n, d)
            genuine_mean = float(symbol[mask].mean())
            if not args.skip_genuine:
                report("prime genuine", symbol, d, {"base": p, "subgroup_mean_symbol": genuine_mean})
            for sign in args.sign:
                for level in args.coherence:
                    planted = symbol.copy()
                    idx = np.nonzero(mask)[0]
                    lower = idx[idx <= n // 2]
                    chosen = lower[rng.random(len(lower)) < level] if level < 1 else lower
                    planted[chosen] = sign
                    planted[(n - chosen) % n] = sign
                    report("prime planted", planted, d,
                           {"base": p, "planted_sign": sign, "planted_level": level,
                            "subgroup_mean_symbol": float(planted[mask].mean()),
                            "genuine_subgroup_mean_symbol": genuine_mean})


if __name__ == "__main__":
    main()
