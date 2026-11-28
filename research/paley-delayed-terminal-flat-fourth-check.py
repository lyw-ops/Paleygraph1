"""Check the terminal pairing and the four-slot frequency collision completion."""

from itertools import combinations
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
ORBIT = runpy.run_path(str(HERE / "paley-220-pair-spread-census-orbit.py"))


def terminal_pairing(prime):
    n, half_sign = ORBIT["field"](prime)
    kernel = ORBIT["kernel"](n, half_sign)
    total = ORBIT["total"]
    T = round(n**(1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    floors = np.full_like(half_sign, 1 / (T * n), dtype=float)
    floors[0] = 1
    state = np.zeros_like(floors)
    credit = np.zeros_like(floors)
    for t in range(b):
        phi = np.sqrt(state**2 + 4 * floors)
        if t == a:
            early = state.copy()
        if t > a:
            credit += (phi + state) / 2
        state = (state + kernel(phi)) / 2
    phi = np.sqrt(state**2 + 4 * floors)
    velocity = (kernel(phi) - state) / 2
    negative = (phi - state) / 2
    tail = np.maximum(-state, 0) - abs(early) - credit - .005 * (b - a) / sqrt(n)
    tail[0] = 0
    indicator = (tail > 0).astype(float)
    plus_velocity_twice = velocity - total(velocity) / n + kernel(velocity)
    expected = total(indicator * (negative - total(negative) / n - plus_velocity_twice))
    measured = -total(kernel(indicator) * negative)
    error = abs(measured - expected)
    assert total(indicator) and error < 1e-11
    return {"prime": prime, "terminal_error": float(error),
            "credited_size": int(total(indicator)),
            "band_size": int(total((tail >= .01 * T**-.25).astype(float)))}


def frequency_completion(prime):
    n, half_sign = ORBIT["field"](prime)
    sign = np.r_[half_sign, half_sign[-2:0:-1]]
    modes = np.indices((n, n, n)).reshape(3, -1).T
    z = np.column_stack((modes, (modes[:, 0] + modes[:, 1] - modes[:, 2]) % n))
    epsilon = np.array([1, 1, -1, -1])
    phase = np.exp(2j * np.pi * np.arange(n) / n)
    u, v = np.arange(n)[:, None], np.arange(n)[None, :]
    matches = tuple(combinations(range(4), 2))
    collision = np.logical_or.reduce([
        (z[:, a] == z[:, b]) | ((z[:, a] + z[:, b]) % n == 0) for a, b in matches
    ])
    kernel = np.fft.ifft(sign).real
    error = full_error = removed = 0.0
    for centers in ((0, 1, 2, 3), (1, 3, 6, 8), (0, 2, 4, 6), (0, 2, 5, 9)):
        phase_exponents = -epsilon * centers
        weights = np.prod(sign[z], axis=1) * phase[(z @ phase_exponents) % n]
        spatial = np.prod(kernel[(np.arange(n)[:, None] - centers) % n], axis=1).sum() * n
        full_error = max(full_error, abs(weights.sum() / n**2 - spatial))
        removed = max(removed, abs(weights[collision].sum()) / n)
        for a, b in matches:
            c, d = sorted(set(range(4)) - {a, b})
            for orientation in (1, -1):
                direct = weights[(z[:, b] - orientation * z[:, a]) % n == 0].sum()
                exponent = epsilon[a] + orientation * epsilon[b]
                if exponent == 0:
                    completed = 1
                else:
                    t = (-(epsilon[c] * u + epsilon[d] * v) * (exponent // 2)) % n
                    root_character = phase_exponents[a] + orientation * phase_exponents[b]
                    root_sum = np.zeros_like(t, dtype=complex)
                    if root_character % 2 == 0:
                        root_sum = (1 + (-1)**t) * phase[(t * (root_character // 2)) % n]
                    root_sum -= t == 0
                    completed = (root_sum * sign[u] * sign[v]
                                 * phase[(phase_exponents[c] * u + phase_exponents[d] * v) % n]).sum()
                error = max(error, abs(direct - completed))
    assert error < 1e-10 and full_error < 1e-12
    return {"prime": prime, "edge_error": float(error),
            "full_error": float(full_error), "removed_over_n": float(removed)}


if __name__ == "__main__":
    for p in (29, 37, 41, 97):
        print(json.dumps(frequency_completion(p)), flush=True)
    for p in (997, 12553, 100049):
        print(json.dumps(terminal_pairing(p)), flush=True)
