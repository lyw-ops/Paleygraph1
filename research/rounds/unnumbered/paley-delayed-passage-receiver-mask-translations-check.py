"""Check the translated common receiver mask on the positive-floor orbit."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-common-sector-mask-check.py"))
ORBIT, states, full, select_outputs = (BASE[key] for key in ("ORBIT", "states", "full", "select_outputs"))


def translations(sign, f, mask, prime):
    n = len(f)
    density = mask.mean()
    multiplier = sign.copy()
    multiplier[0] = 1
    qf = fft.ifft(multiplier * fft.fft(f)).real
    weight = qf**2
    spectrum = fft.fft(weight)
    mask_spectrum = fft.fft(mask.astype(float))
    profile = fft.ifft(spectrum * mask_spectrum.conj()).real
    center = density * np.dot(f, f)
    numerical_error = abs(profile.mean() - center)
    variance = np.mean((profile - center)**2)
    fourier_variance = np.sum(abs(spectrum[1:] * mask_spectrum[1:] / n)**2)
    tolerance = 1e-11 * max(1, np.dot(f, f))
    assert abs(variance - fourier_variance) < tolerance
    assert variance <= density * (1 - density) * np.max(abs(spectrum[1:]))**2 + tolerance

    autocorrelation = fft.ifft(abs(mask_spectrum)**2).real
    symmetric_difference = np.rint(2 * (mask.sum() - autocorrelation)).astype(int)
    shift_budget = np.linalg.norm(weight) * np.sqrt(symmetric_difference)
    assert np.all(abs(profile - profile[0]) <= shift_budget + tolerance)
    offsets = np.linspace(0, n - 1, 11, dtype=int)
    for offset in offsets:
        shifted = np.roll(mask, offset)
        numerical_error = max(numerical_error, abs(profile[offset] - weight[shifted].sum()))
        assert symmetric_difference[offset] == np.count_nonzero(mask ^ shifted)

    # Compare two translated kernel columns against their complete sign product.
    indices = np.arange(n)
    kernel = fft.ifft(multiplier).real
    kernel_error = 0.0
    first = int(np.flatnonzero(f)[0])
    second = int(np.flatnonzero(f)[-1])
    column_transform = fft.fft(np.roll(kernel, first) * np.roll(kernel, second))
    offset_phase = np.exp(2j * np.pi * ((second - first) * indices % n) / n)
    for frequency in offsets[1:]:
        diagonal = np.dot(multiplier * multiplier[(frequency - indices) % n], offset_phase) / n
        phase = np.exp(-2j * np.pi * (second * frequency % n) / n)
        kernel_error = max(kernel_error, abs(column_transform[frequency] - phase * diagonal))

    weil_ratio = n * np.max(abs(spectrum[1:])) / (sqrt(prime) * f.sum()**2)
    assert weil_ratio <= 4 + 2 / sqrt(prime) + 1e-10
    assert max(numerical_error, kernel_error) < tolerance
    return dict(mask_size=int(mask.sum()), relative_zero_transfer=float(profile[0] / np.dot(f, f)),
                normalized_weil_ratio=float(weil_ratio), numerical_error=float(numerical_error),
                diagonal_error=float(kernel_error), variance_error=float(abs(variance - fourier_variance)))


def replay(prime, args):
    n, half_sign = ORBIT["field"](prime)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, r = isqrt(T), 4 * T - 1
    apply_k = ORBIT["kernel"](n, half_sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, half_sign, T, a, r + 1, apply_k, args)
    actual = [(row[2], row[3]) for row in states(n, floor, apply_k, r + 1)]
    positive, negative = (np.stack(column) for column in zip(*actual))
    lag = min(ceil(2 * sqrt(T)), (r - a) // 3)
    length = max(2, int(args.width_factor * sqrt(T)))
    reports = []
    for start, direction in ((a + 1, 1), (r - lag - 1, -1)):
        room = r - lag - start + 1 if direction == 1 else start - a + 1
        times = start + direction * np.arange(min(room, length))
        pair = (times, times + lag)
        peak_positive = np.maximum(*(full(positive[t].mean(axis=0)) for t in pair))
        peak_negative = np.maximum(*(full(negative[t].mean(axis=0)) for t in pair))
        f = full(np.where(negative[start + lag] > negative[start], receiver, 0))
        f[0] = 0
        assert f.any()
        mask = (f > 0) | ((peak_positive <= args.positive_factor / sqrt(T)) &
                         (peak_negative >= args.negative_factor / T))
        mask[0] = False
        reports.append(translations(full(half_sign), f, mask, prime))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--width-factor", type=float, default=0.8)
    parser.add_argument("--positive-factor", type=float, default=0.06)
    parser.add_argument("--negative-factor", type=float, default=0.2)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.width_factor, args.positive_factor, args.negative_factor) <= 0:
        parser.error("use positive window and height factors")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
