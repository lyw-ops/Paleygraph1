"""Replay the unaveraged signed cubic on the actual two block means."""

import argparse
from itertools import combinations
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-cubic-twists-check.py"))
ORBIT, states, full, select_outputs = (BASE[key] for key in ("ORBIT", "states", "full", "select_outputs"))
twist_bound = BASE["twist_bound"]


def height_cut(h, displacement, mask, T):
    indices = np.flatnonzero(mask)
    indices = indices[np.argsort(abs(h[indices]), kind="stable")]
    radii = T * abs(h[indices])
    prefix = np.cumsum(-h[indices]**3 * displacement[indices])
    inverse_square = radii**-2
    weights = np.r_[inverse_square[:-1] - inverse_square[1:], inverse_square[-1]]
    linear = -np.dot(h[indices], displacement[indices])
    weighted = T**2 * np.dot(weights, prefix)
    error = abs(linear - weighted)
    valid = np.flatnonzero(np.r_[radii[:-1] < radii[1:], True])
    best = valid[np.argmax(prefix[valid])]
    assert prefix[best] >= inverse_square[0]**-1 * linear / T**2 - 1e-13
    assert error < 1e-11 * max(abs(linear), 1e-12)
    retained = mask & (T * abs(h) <= radii[best])
    return retained, float(error), float(linear)


def verify_arithmetic(prime, h, g, b, kernel, support):
    n = len(h)
    indices = np.arange(n)
    repeated = 3 * h * fft.ifft(fft.fft(g**2) * fft.fft(kernel**2)).real
    repeated -= 2 * fft.ifft(fft.fft(g**3) * fft.fft(kernel**3)).real

    short = np.zeros(n)
    for i, j, k in combinations(support, 3):
        if 0 in ((2 * i - j - k) % n, (2 * j - i - k) % n, (2 * k - i - j) % n):
            columns = kernel[(indices - i) % n] * kernel[(indices - j) % n]
            short += 6 * g[i] * g[j] * g[k] * columns * kernel[(indices - k) % n]
    cubic = h**3 - repeated - short
    triple_error = None
    if len(support) <= 16:
        triple_error = 0.0
        for x in np.linspace(0, n - 1, 9, dtype=int):
            columns = g[support] * kernel[(x - support) % n]
            distinct = sum(6 * columns[i] * columns[j] * columns[k]
                           for i, j, k in combinations(range(len(support)), 3))
            triple_error = max(triple_error, abs(distinct - (h[x]**3 - repeated[x])))
        assert triple_error < 1e-12 * max(np.max(abs(h))**3, 1e-20)
        triple_error = float(triple_error)

    omega = b / sqrt(n)
    spectrum = fft.fft(omega)
    coefficient = fft.fft(cubic)
    envelope = twist_bound(prime, n) * np.linalg.norm(g, 1)**3 / sqrt(n)
    assert np.max(abs(coefficient)) <= envelope + 1e-15
    correlation = fft.ifft(abs(spectrum)**2).real
    fourth = np.sum(abs(spectrum)**4)
    variance_error = abs(fourth - n * np.dot(correlation, correlation))
    weight = h**2
    active = b != 0
    constant = np.max(abs(omega[active]) / weight[active])
    majorant = constant * fft.ifft(fft.fft(weight) * fft.fft(abs(omega)).conj()).real
    assert np.all(abs(correlation) <= majorant + 1e-12)

    phase = coefficient * spectrum.conj() / n
    strong = abs(spectrum) > 0.5 * np.max(abs(spectrum))
    erased = phase[strong].sum()
    retained = phase[~strong].sum()
    phase_error = abs(np.dot(cubic, omega) - erased - retained)
    assert abs(erased) <= np.max(abs(coefficient)) * np.sum(abs(spectrum[strong])) / n + 1e-16
    assert variance_error < 1e-11 and phase_error < 1e-15
    return dict(triple_error=triple_error, variance_error=float(variance_error),
                phase_error=float(phase_error), modal_count=int(strong.sum()),
                original_cubic=float(-np.dot(h**3, b)), distinct_cubic=float(-np.dot(cubic, b)))


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, r = isqrt(T), 4 * T - 1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r + 1, apply_half, args)
    lag = min(ceil(2 * sqrt(T)), (r - a) // 3)
    starts = np.arange(a + 1, a + 4)
    selected_times = set(np.r_[starts, starts + lag])
    rows = {t: (full(u), full(v)) for t, _, u, v, _, _, _ in states(n, floor, apply_half, r)
            if t in selected_times}
    plus = np.array([np.mean([rows[t + shift][0] for t in starts], axis=0) for shift in (0, lag)])
    minus = np.array([np.mean([rows[t + shift][1] for t in starts], axis=0) for shift in (0, lag)])
    Y = minus[1] - minus[0]
    f = full(receiver) * (Y > 0)
    f[0] = 0
    support = np.argsort(-f * Y, kind="stable")[:max(1, int(0.06 * sqrt(n)))]
    support = support[f[support] > 0]
    assert len(support)
    sign = full(sign)
    kernel = fft.ifft(sign).real
    g = np.zeros(n)
    local = kernel[(support[:, None] - support) % n]
    g[support] = np.linalg.solve(np.eye(len(support)) + local, f[support])
    beta = f[support].sum() / T
    h = fft.ifft(sign * fft.fft(g)).real

    mask = (plus.max(axis=0) <= args.height_factor / T) & (abs(h) >= args.lower_factor / T)
    mask &= (abs(h) <= args.upper_factor * beta**2 / sqrt(T))
    peak = minus.max(axis=0)
    mask &= (abs(h) >= args.relative_factor * peak) & (peak >= args.relative_factor * abs(h))
    mask[np.r_[support, 0]] = False
    assert mask.any()
    chosen, identity_error, linear = height_cut(h, Y, mask, T)
    b = chosen * Y
    assert np.any(b)
    return dict(prime=prime, mask_size=int(mask.sum()), cubic_mask_size=int(chosen.sum()),
                coarea_error=identity_error, linear_score=linear,
                **verify_arithmetic(prime, h, g, b, kernel, support))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--height-factor", type=float, default=.08)
    parser.add_argument("--lower-factor", type=float, default=1e-6)
    parser.add_argument("--upper-factor", type=float, default=8192)
    parser.add_argument("--relative-factor", type=float, default=.001)
    parser.add_argument("--eta", type=float, default=.001)
    parser.add_argument("--level", type=float, default=0)
    parser.add_argument("--credit-cap", type=float, default=.35)
    parser.add_argument("--relative-credit", type=float, default=4)
    parser.add_argument("--comparability", type=float, default=.01)
    parser.add_argument("--band-factor", type=float, default=512)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.height_factor, args.lower_factor, args.upper_factor, args.relative_factor) <= 0:
        parser.error("use positive finite height factors")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
