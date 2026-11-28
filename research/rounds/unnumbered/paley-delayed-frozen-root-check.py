"""Compare full root response with the response of a frozen tangent."""

import argparse
import json
from math import isqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import dct
from scipy.sparse.linalg import LinearOperator, gmres


BASE = runpy.run_path(str(Path(__file__).with_name("paley-delayed-root-response-check.py")))
ORBIT, CERT = BASE["ORBIT"], BASE["CERT"]


def full_response(n, sign, slopes, attenuation, seed, a):
    b, size = slopes.shape
    pulses = np.zeros((size, b))
    averages = np.zeros_like(pulses)
    for t in range(b):
        if t:
            positions = dct(slopes[t, :, None] * pulses[:, :t], type=1, axis=0)
            transformed = dct(sign[:, None] * positions, type=1, axis=0) / n
            pulses[:, :t] = (pulses[:, :t] + transformed) / 2
        pulses[:, t] = attenuation[t] * seed
        if t >= a:
            averages[:, :t + 1] += pulses[:, :t + 1]
    return averages / (b - a)


def frozen_comparison(kernel, slopes, damping, seed, weights, a, ref):
    b = len(slopes)
    d = b - a
    times = np.arange(b)
    attenuation = damping[:, 0]
    frozen = lambda x: (x + kernel(slopes[ref] * x)) / 2
    power = np.empty_like(slopes)
    power[0] = seed
    for t in range(1, b):
        power[t] = frozen(power[t - 1])
    cumulative = np.vstack((np.zeros_like(seed), np.cumsum(power, axis=0)))
    response = (cumulative[b - times] - cumulative[np.maximum(a - times, 0)]).T
    response *= weights[:, None] * attenuation / d

    rho = 1 - 1 / b
    solve = LinearOperator((len(seed), len(seed)), matvec=lambda x: x - rho * frozen(x), dtype=float)
    y, flag = gmres(solve, seed, rtol=5e-11, atol=0, restart=50, maxiter=15)
    assert flag == 0
    residual = np.linalg.norm(weights * (solve @ y - seed))
    assert residual < 1e-9
    y_squared = np.linalg.norm(weights * y)**2
    coefficient = np.minimum(d, b - times)
    upper = y_squared * np.sum((attenuation * (2 + (1 - rho) * coefficient) / d)**2)
    assert np.linalg.norm(response)**2 <= upper + 1e-8

    counts = weights**2
    beta = np.minimum(1, (b - times) / d)
    power_sq = power**2
    charge = 0.0
    for t in range(1, b):
        slope_difference = slopes[t] - slopes[ref]
        inverse_square = counts / damping[t]**2
        raw = power_sq[:t] @ (inverse_square * slope_difference**2)
        mean_cost = (power[:t] @ (inverse_square * slope_difference))**2 / inverse_square.sum()
        charge += (beta[t] / 2) * ((raw - mean_cost) @ attenuation[t - 1::-1]**2)
    return response, y_squared, charge, residual


def replay(label, n, sign, freeze):
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    _, _, slopes, damping, _ = BASE["orbit"](n, sign, T)
    kernel = ORBIT["kernel"](n, sign)
    root = np.zeros(len(sign))
    root[0] = 1
    seed = kernel(root)
    weights = np.full(len(sign), np.sqrt(2))
    weights[[0, -1]] = 1
    response = weights[:, None] * full_response(n, sign, slopes, damping[:, 0], seed, a)
    ref = {"first": 1, "T": T, "mid": 2 * T}[freeze]
    comparison, y_squared, charge, residual = frozen_comparison(kernel, slopes, damping, seed, weights, a, ref)
    error = np.linalg.norm(response - comparison)**2
    assert error <= charge + 1e-9
    eigenvalues = np.linalg.eigvalsh(response.T @ response)
    coherent = np.linalg.norm(response.sum(axis=1))**2
    assert eigenvalues[-1] <= 2 + 1e-10
    print(json.dumps(dict(field=label, T=T, freezing_time=ref,
                          T_root_gain_squared=float(T * eigenvalues[-1]),
                          T_root_trace=float(T * eigenvalues.sum()),
                          coherent_fraction=float(coherent / (b * eigenvalues[-1])),
                          T_frozen_error_trace=float(T * error),
                          T_defect_charge=float(T * charge),
                          frozen_resolvent_norm_squared=float(y_squared),
                          linear_solve_residual=float(residual))), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[401, 997, 1597, 4093, 8209, 22769])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 97, 151])
    parser.add_argument("--freeze", choices=["first", "T", "mid"], default="mid")
    args = parser.parse_args()
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.freeze)
    for root in args.square_roots:
        sign = CERT["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[: n // 2 + 1], args.freeze)


if __name__ == "__main__":
    main()
