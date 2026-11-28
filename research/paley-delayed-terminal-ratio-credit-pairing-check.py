"""Replay the full-credit pairing against an actual early or late mean."""

import json
from itertools import combinations
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
ORBIT = runpy.run_path(str(HERE / "paley-220-pair-spread-census-orbit.py"))


def ratio_profile(prime, sign):
    n = len(sign)
    i1, i2, i3, i4 = 0, 1, 4, 7
    kernel = fft.ifft(sign).real
    grid = np.arange(n)
    columns = [kernel[(grid - i) % n] for i in (i1, i2, i3, i4)]
    ratios = n**2 * fft.fft(columns[0] * columns[2]) * fft.fft(columns[3] * columns[1]).conj()
    if n <= 48:
        t, u = np.indices((n, n))
        for r in range(n):
            z = np.stack((r + t, u, t, r + u), axis=-1) % n
            keep = np.logical_and.reduce([
                (z[:, :, a] != z[:, :, b]) & ((z[:, :, a] + z[:, :, b]) % n != 0)
                for a, b in combinations(range(4), 2)
            ])
            selected = z[keep]
            phase = np.exp(2j * np.pi * (selected @ [-i1, -i2, i3, i4]) / n)
            ratios[r] = np.dot(np.prod(sign[selected], axis=1), phase)
    ratios[[0, n // 2]] = 0
    ratios *= sqrt(prime) / n**2
    profile = fft.fft(ratios)
    assert np.max(abs(profile.imag)) < 1e-12 and abs(np.sum(profile)) < 1e-10
    return ratios, profile.real


def replay(prime):
    n, half_sign = ORBIT["field"](prime)
    sign = np.r_[half_sign, half_sign[-2:0:-1]]
    ratios, q = ratio_profile(prime, sign)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    floor = np.full(n, 1 / (T * n))
    floor[0] = 1
    states, phis = np.empty((b + 1, n)), np.empty((b, n))
    states[0] = 0
    for t in range(b):
        phis[t] = np.sqrt(states[t]**2 + 4 * floor)
        states[t + 1] = (states[t] + fft.ifft(sign * fft.fft(phis[t])).real) / 2
    start = a + 1
    mean_phi = phis[start:b].mean(axis=0)
    mean_state = states[start:b].mean(axis=0)
    U = (mean_phi + mean_state) / 2
    negative_credit_mean_at_mark = (mean_phi[0] - mean_state[0]) / 2
    U_spectrum = fft.fft(U) / sqrt(n)
    P_U = fft.ifft(sqrt(n) * U_spectrum * (sign == 1)).real
    velocity_U = (states[b] - states[start]) / (b - start)
    sector_error = np.linalg.norm(fft.ifft((sign == -1) * fft.fft(U + velocity_U)))
    L = max(1, b // 3)
    for left, right in ((start, b), (0, L), (b - L, b)):
        phi = phis[left:right].mean(axis=0)
        state = states[left:right].mean(axis=0)
        N = (phi - state) / 2
        N_spectrum = fft.fft(N) / sqrt(n)
        P_N = fft.ifft(sqrt(n) * N_spectrum * (sign == -1)).real
        velocity_N = (states[right] - states[left]) / (right - left)
        error = np.linalg.norm(fft.ifft((sign == 1) * fft.fft(N - velocity_N)))
        sector_error = max(sector_error, error)

        loss = mean_phi * phi - mean_state * state - 4 * floor
        positive_interval_mean_at_mark = (phi[0] + state[0]) / 2
        mixed_root = U[0] * N[0] + positive_interval_mean_at_mark * negative_credit_mean_at_mark
        root_error = abs(loss[0] - 2 * (mixed_root - 2))
        assert np.all(loss >= -1e-12) and root_error < 1e-12
        if left == start and right == b:
            assert abs(np.abs(U * N - (np.arange(n) == 0)).sum()
                       - ((1 - 1/n) / T + loss.sum() / 4)) < 1e-12
        spectral_product = fft.ifft(fft.fft(U_spectrum * (sign == 1))
                                   * fft.fft(N_spectrum * (sign == -1)))
        phase_error = abs(np.dot(q, P_U * P_N) - np.dot(ratios, spectral_product))
        assert sector_error < 1e-12 and phase_error < 1e-12
        print(json.dumps({"prime": prime, "interval": [left, right],
                          "sector_error": float(sector_error), "phase_error": float(phase_error),
                          "root_error": float(root_error),
                          "weighted_pairing": float(np.dot(q, P_U * P_N))}), flush=True)


if __name__ == "__main__":
    for p in (97, 997, 12553):
        replay(p)
