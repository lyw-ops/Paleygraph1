"""Screen a predetermined prime-aspect window without solving an LP.

For T = ceil(n**(1/3)), average the prescribed positive raw rows over
isqrt(T) <= t < 4*T at floor 1/T. Project onto the chosen Fourier sector,
pin the mean and mark, then use the translated Jacobi witness for repair.
The exact formula uses R = sqrt(n) times the projected average, with
g = mean(R) and m = R[0]/sqrt(n). The pinned spectrum is R/m + (1-g/m)B,
where B is the nonnegative sector row of mean one and mark zero below.
Its inverse transform has support, diagonal and mark by construction.
The upper estimate for the average added by repair follows by bounding
the top-h mean of the projection defect by its counting L2 norm/sqrt(h).
The endpoints, means and repair diagnostics use floating-point arithmetic.
The lower bound and reroot inequality refer to the rationalized repaired row.
"""

import csv
from math import floor, isqrt, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from iterate_majorants import averaged_targets, basic_witness
from smoothing import certify_spectrum, kernel_action
from square_control import square_field_sign
from theta import paley_sign, prime_field_generator


def next_prime(start, residue):
    for p in range(start + (residue - start) % 8, start + 4096, 8):
        try:
            prime_field_generator(p)
        except ValueError:
            continue
        return p
    raise ValueError(f"no prime found near {start} in class {residue} modulo 8")


def exact_lower_ticks(bound, n):
    scale = 10**12
    upper_root = isqrt(n * scale**2) + 1
    return floor(bound * scale * 10**9 / upper_root)


def screen(sign, side, prime=None):
    n = len(sign)
    root = sqrt(n)
    steps = round(n ** (1 / 3))
    if steps**3 < n:
        steps += 1
    assert (steps - 1)**3 < n <= steps**3
    start, stop = isqrt(steps), 4 * steps
    (start_state, first), (stop_state, last) = [
        (endpoint, (activation + side * state) / 2)
        for _, endpoint, activation, state in averaged_targets(sign, 1 / steps, (start, stop))
    ]
    raw = (last - first) / (stop - start)
    projected = root * (raw + side * kernel_action(sign, raw) + raw.mean()) / 2
    mean, mark = projected.mean(), projected[0] / root
    assert mark > 0

    # This vector is P_s e_0, where P_s projects onto the mean-zero sector.
    leverage = np.fft.fft(sign == side).real / n
    padding = 1 - leverage / leverage[0]
    pinned = projected / mark + (1 - mean / mark) * padding
    assert abs(pinned.mean() - 1) < 1e-10 and abs(pinned[0] - root) < 1e-10
    position = np.fft.irfft(pinned[:n // 2 + 1], n)
    forbidden = (sign != side) & (np.arange(n) != 0)
    assert np.max(np.abs(position[forbidden])) < 1e-10

    deficit = np.maximum(-pinned, 0)
    height, witness_transform = basic_witness(sign, side)
    index = max(0, n - 1 - floor(height))
    threshold = np.partition(deficit, index)[index]
    excess = np.maximum(deficit - threshold, 0)
    repair_mean = threshold + excess.sum() / height
    endpoint_bound = sqrt(n / height) * np.linalg.norm(stop_state - start_state) / ((stop - start) * mark)
    endpoint_bound += max(0, mean / mark - 1) * padding.max()
    assert repair_mean <= endpoint_bound + 1e-10
    translated = np.fft.irfft(witness_transform * np.fft.rfft(excess), n) / height
    repaired = pinned + threshold + translated
    assert abs(repaired.mean() - (1 + repair_mean)) < 1e-10
    assert repaired.min() > -1e-10
    certified_mark = certify_spectrum(sign, side, repaired)
    assert certified_mark > 1
    lower_ticks = exact_lower_ticks(certified_mark, n)

    reroot_numerator_difference = ""
    if prime is not None:
        generator = pow(prime_field_generator(prime), 2, prime)
        indices = {pow(generator, j, prime): j for j in range(n)}
        repaired_position = np.fft.irfft(repaired[: n // 2 + 1], n)
        # Match the numerical proposal that certify_spectrum checks exactly.
        rounded = [
            round(10**12 * float(repaired_position[j] / repaired_position[0]))
            for j in range(n // 2 + 1)
        ]
        reroot_pairs = (
            (j, indices[(1 - t) % prime])
            for t, j in indices.items() if sign[j] == 1
        )
        reroot_numerator_difference = max(
            abs(rounded[min(j, n - j)] - rounded[min(k, n - k)])
            for j, k in reroot_pairs
        )
        assert reroot_numerator_difference > 0
    return (
        steps, start, stop, mean, mark, deficit.max(), repair_mean,
        endpoint_bound, lower_ticks, reroot_numerator_difference,
    )


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow([
        "q", "sign", "T", "start", "stop", "pre_pin_mean", "pre_pin_normalized_mark",
        "pinned_linf_defect", "translated_repair_mean", "endpoint_upper_estimate", "certified_lower_times_1e9",
        "rounded_reroot_numerator_difference",
    ])
    for exponent in (3, 4, 5, 6):
        for residue in (1, 5):
            prime = next_prime(10**exponent, residue)
            writer.writerow((prime, 1, *screen(paley_sign(prime), 1, prime)))
            sys.stdout.flush()
    for root in (97, 193):
        sign = square_field_sign(root)
        for side in (1, -1):
            writer.writerow((root**2, side, *screen(sign, side)))
            sys.stdout.flush()


if __name__ == "__main__":
    main()
