import json
import math

import numpy as np


def prime_powers(p):
    for generator in range(2, p):
        powers = [pow(generator, i, p) for i in range(p - 1)]
        if len(set(powers)) == p - 1:
            return np.array(powers, dtype=np.int64)
    raise ValueError(p)


def late_weight(matrix):
    n = len(matrix)
    T = math.ceil(n ** (1 / 3))
    while (T - 1) ** 3 >= n:
        T -= 1
    b, tail = 4 * T, math.isqrt(T)
    kappa = (2 * b + 1) / (2 * b - 1)
    scale = np.full(n, 2 / math.sqrt(n * T))
    scale[0] = 2
    cold_scale = np.zeros(n)
    cold_scale[0] = 2
    cold = np.zeros(n)
    warm = np.zeros(n)
    warm_tail = np.zeros(n)
    for s in range(b):
        active = np.hypot(warm, scale)
        if s >= b - tail:
            warm_tail += active / tail
        cold = (cold + matrix @ np.hypot(cold, cold_scale)) / 2
        warm = (warm + matrix @ active) / 2
    w = cold
    for _ in range(35 * b):
        w = matrix @ np.hypot(w, cold_scale) / kappa
    cold_final = np.hypot(w, cold_scale)
    damped_residual = np.linalg.norm(matrix @ cold_final / kappa - w)
    return np.abs(warm_tail - cold_final), damped_residual


def check(p):
    size, n = p - 1, (p - 1) // 2
    powers = prime_powers(p)
    chi = np.zeros(p, dtype=np.int64)
    chi[powers] = 1 - 2 * (np.arange(size) % 2)
    arguments = (1 - powers[None, :]) * (powers[None, :] - powers[:, None]) % p
    raw = chi[arguments]
    T = np.fft.fft(raw, axis=1).T / np.sqrt(p)

    # Mellin coefficients multiply by rho, so the inverse FFT has the needed sign.
    mellin = size * np.fft.ifft(T, axis=1)
    gauss = size * np.fft.ifft(np.exp(2j * np.pi * powers / p))
    lift = np.arange(size)[:, None]
    rho = np.arange(size)[None, :]
    result = (gauss[(rho - lift + n) % size] * gauss[rho]
              * np.conj(gauss[(rho - lift) % size] * gauss[(rho + n) % size])
              / p ** 1.5)
    mellin_error = np.max(np.abs(mellin - result))
    assert mellin_error < 2e-11

    inner = np.sqrt(p) * (T[:n, ::2] + T[n:, ::2]) / 2
    singular_error = np.max(np.abs(inner[1:, 0] + 1))
    assert singular_error < 2e-11

    symbol = chi[(1 - powers[::2]) % p]
    k = np.fft.ifft(symbol).real
    indices = np.arange(n)
    d = (indices[:, None] - indices[None, :]) % n
    matrix = k[d]
    a, residual = late_weight(matrix)
    assert residual < 3e-12
    direct = matrix.T @ (a[:, None] * matrix)
    hat = np.fft.fft(a) / np.sqrt(n)
    predictions = np.fft.fft(np.conj(hat)[None, :] * inner, axis=1) / n ** 1.5
    weighted_error = np.max(np.abs(direct - predictions[d, indices[None, :]]))
    assert weighted_error < 3e-12

    diag_cap = p * a.sum() / n**2
    assert direct.diagonal().max() <= diag_cap + 1e-14
    print(json.dumps({"p": p, "mellin_pairs": size**2, "column_pairs": n**2,
                      "mellin_max_error": mellin_error,
                      "weighted_column_max_error": weighted_error,
                      "u_one_max_error": singular_error,
                      "damped_residual": residual, "weight_l1": a.sum()}))


for p in (13, 29, 101, 173):
    check(p)
