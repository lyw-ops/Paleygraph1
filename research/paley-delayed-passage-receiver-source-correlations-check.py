"""Replay paired spatial correlations of the signed short-block sources."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-static-diagonals-check.py"))
ORBIT, states, full, select_outputs = (BASE[key] for key in ("ORBIT", "states", "full", "select_outputs"))


def check_correlations(laws, caps, weight, negative, prime, probe):
    n = len(weight)
    spectrum = fft.fft(weight)
    coefficient = np.max(abs(spectrum[1:]))
    assert coefficient <= (2 * sqrt(prime) + 1) / n * probe.sum()**2 + 1e-12
    direct_error = variance_error = 0.0
    law_energy = []
    indices = np.arange(n)
    offsets = np.linspace(0, n - 1, 9, dtype=int)
    for j, law in enumerate(laws):
        law_spectrum = fft.fft(law)
        partners = [*laws, negative[j] / negative[j].sum()]
        for b in partners:
            for row in (b, b[-indices % n]):
                row_spectrum = fft.fft(row)
                profile = fft.ifft(law_spectrum * row_spectrum).real
                majorant = caps[j] * fft.ifft(spectrum * row_spectrum).real
                assert np.all(profile <= majorant + 1e-12)
                assert abs(profile.sum() - 1) < 1e-12
                for offset in offsets:
                    direct = np.dot(law, row[(offset - indices) % n])
                    direct_error = max(direct_error, abs(direct - profile[offset]))

                mean = caps[j] * spectrum[0].real / n
                variance = np.linalg.norm(majorant - mean)**2
                parseval = caps[j]**2 / n * np.sum(abs(spectrum[1:] * row_spectrum[1:])**2)
                variance_error = max(variance_error, abs(variance - parseval) / max(1, parseval))
                upper = n * mean**2 + caps[j]**2 * coefficient**2 * np.dot(row, row)
                assert np.dot(profile, profile) <= upper + 1e-12
                law_energy.append(n * np.dot(profile, profile))
    assert max(direct_error, variance_error) < 1e-11
    return dict(maximum_scaled_correlation_energy=float(max(law_energy)),
                direct_error=float(direct_error), normalized_variance_error=float(variance_error))


def replay(prime, args):
    n, half_sign = ORBIT["field"](prime)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, r = isqrt(T), 4 * T - 1
    apply_half = ORBIT["kernel"](n, half_sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, half_sign, T, a, r + 1, apply_half, args)
    lag = min(ceil(2 * sqrt(T)), (r - a) // 3)
    windows = (np.arange(a + 1, a + 4), np.arange(r - lag - 3, r - lag))
    queried = set(np.concatenate([*windows, *(window + lag for window in windows)]))
    rows = {t: (full(positive), full(negative))
            for t, _, positive, negative, _, _, _ in states(n, floor, apply_half, r)
            if t in queried}
    sign = full(half_sign)
    kernel = fft.ifft(sign).real
    reports = []
    for window in windows:
        plus = np.array([[rows[t + offset][0] for t in window] for offset in (0, lag)])
        minus = np.array([[rows[t + offset][1] for t in window] for offset in (0, lag)])
        differences = minus[1] - minus[0]
        f = full(receiver) * (differences[0] > 0)
        f[0] = 0
        support = np.argsort(-f * differences[0], kind="stable")[:max(1, int(0.06 * sqrt(n)))]
        support = support[f[support] > 0]
        assert len(support)
        probe = np.zeros(n)
        local = kernel[(support[:, None] - support) % n]
        probe[support] = np.linalg.solve(np.eye(len(support)) + local, f[support])
        assert np.all(probe[support] > 0)
        h = fft.ifft(sign * fft.fft(probe)).real
        weight = h**2

        mean_cut = plus.mean(axis=1).max(axis=0) <= args.height_factor / T
        mean_cut[np.r_[support, 0]] = False
        laws, caps, picked_negative, sizes = [], [], [], []
        for k, displacement in enumerate(differences):
            mask = mean_cut & (plus[:, k].max(axis=0) <= args.height_factor / T)
            mask &= (-h * displacement > 0) & (abs(h) >= args.minimum_transport / T)
            mask &= abs(displacement) >= args.relative_change * minus[:, k].max(axis=0)
            score = (-h[mask] * displacement[mask]).sum()
            if score <= 0:
                continue
            law = np.zeros(n)
            law[mask] = -h[mask] * displacement[mask] / score
            laws.append(law)
            sizes.append(int(mask.sum()))
            caps.append(np.max(law[mask] / weight[mask]))
            picked_negative.append(minus[1, k])
        assert len(laws) >= 2, f"p={prime}, start={window[0]} has fewer than two retained sources"
        report = check_correlations(laws, caps, weight, picked_negative, prime, probe)
        reports.append(dict(start=int(window[0]), masks=sizes, **report))
    return dict(prime=prime, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--height-factor", type=float, default=0.08)
    parser.add_argument("--minimum-transport", type=float, default=1e-6)
    parser.add_argument("--relative-change", type=float, default=0.005)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.height_factor, args.minimum_transport, args.relative_change) <= 0:
        parser.error("use positive finite source cutoffs")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
