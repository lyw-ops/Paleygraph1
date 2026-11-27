"""Floating checks of the zero-floor transport identities on finite fields."""

from math import isqrt, log, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from smoothing import kernel_action
from square_control import square_field_sign
from theta import paley_sign


def orbit(apply_kernel, n, tau, stop):
    weight = np.full(n, 4 * tau)
    weight[0] = 4 * n
    states = [np.zeros(n)]
    activations = []
    for _ in range(stop + 1):
        y = states[-1]
        psi = np.sqrt(y * y + weight)
        activations.append(psi)
        states.append((y + apply_kernel(psi)) / 2)
    return np.array(states), np.array(activations)


def squared(x):
    return float(np.dot(x, x))


def check(sign, apply_kernel, lag_count):
    n = len(sign)
    steps = max(1, round(n ** (1 / 3)))
    if steps**3 < n:
        steps += 1
    assert (steps - 1)**3 < n <= steps**3
    tau = 1 / steps
    a, b = isqrt(steps), 4 * steps
    width = b - a
    y, psi = orbit(apply_kernel, n, tau, b)
    cold, cold_psi = orbit(apply_kernel, n, 0, b)
    max_residual = 0.0
    occupation = (psi + y[:-1]) / 2
    future_negative = np.zeros_like(occupation)

    for lag in range(lag_count + 1):
        spent = 0.0
        current = -cold[lag]
        for t in range(min(b, b - lag + 1)):
            value = psi[t] * cold_psi[t + lag] - y[t] * cold[t + lag]
            value[0] -= 4 * n
            cost = value.sum() / n
            assert cost >= -1e-11
            spent += cost
            following = y[t + 1] - cold[t + lag + 1]
            mean_delta = (psi[t] - cold_psi[t + lag]).mean()
            residual = (
                (squared(following) + squared(following - current) - squared(current)) / n
                + cost + mean_delta**2 / 2 - 2 * tau * (1 - 1 / n)
            )
            max_residual = max(max_residual, abs(residual))
            current = following
        assert spent <= 2 * lag + 2 * b * tau + 1e-11
        future_negative[: b - lag + 1] += np.maximum(-cold[lag : b + 1], 0)
    future_negative /= lag_count + 1
    assert max_residual < 1e-10

    x = np.maximum(-cold[b], 0)
    lam = steps ** (-1 / 8)
    retained = np.abs(cold[a]) + occupation[a + 1 : b].sum(axis=0)
    erased = (occupation[a + 1 : b] * (
        (x > 0) & (future_negative[a + 1 : b] >= lam * x)
    )).sum(axis=0)
    erased[0] = 0
    cost_bound = n * (lag_count + 2 * b * tau) / (lam * width**2)
    assert 2 * np.dot(x, erased) / width**2 <= cost_bound + 1e-11

    cap = sqrt(steps) / log(2 + steps)**2
    source = np.maximum(np.abs(cold[b]) - cap, 0)
    source[0] = 0
    transported = apply_kernel(source)
    positive_raw = occupation[a:b].mean(axis=0)
    projected = (positive_raw + apply_kernel(positive_raw) + positive_raw.mean()) / 2
    r = [apply_kernel(y[t]) - (psi[t] - psi[t].mean()) for t in (a, b)]
    exact_terminal = (
        (psi[b] - y[b]) / 2
        - psi[a]
        - occupation[a + 1 : b].sum(axis=0)
        - (psi[b].mean() - psi[a].mean()) / 2
        + (r[1] - r[0]) / 2
    ) / width
    np.testing.assert_allclose(-projected, exact_terminal, atol=1e-10, rtol=1e-12)
    reconstructed = -(transported + retained - erased) / width
    for eta in (0.005, 0.025, 0.1):
        before = np.maximum((x - retained) / width - eta, 0)
        after = np.maximum((x - retained + erased) / width - eta, 0)
        increase = squared(after[1:]) - squared(before[1:])
        assert -1e-11 <= increase <= cost_bound + 1e-11
        v = np.maximum(reconstructed - eta, 0)
        v[0] = 0
        rhs = width * (squared(v) + eta * v.sum()) + np.dot(v, retained - erased)
        np.testing.assert_allclose(-np.dot(v, transported), rhs, atol=1e-10, rtol=1e-12)
    return max_residual, max(0, -projected[1:].min()), max(0, reconstructed[1:].max())


def main():
    print("field,lookahead,lag_identity_error,original_max_bulk_deficit,transported_max_deficit")
    for q, sign in (
        (13, paley_sign(13)), (101, paley_sign(101)), (9413, paley_sign(9413)),
        (37253, paley_sign(37253)), (47**2, square_field_sign(47)),
        (97**2, square_field_sign(97)),
    ):
        n = len(sign)
        if n <= 50:
            # Independent dense Fourier evaluation for the small cases.
            angles = 2 * np.pi * np.arange(n) / n
            column = np.cos(np.outer(np.arange(n), angles)) @ sign / n
            shifts = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n
            matrix = column[shifts]
            np.testing.assert_allclose(matrix @ matrix, np.eye(n) - 1 / n, atol=1e-13)
            apply_kernel = matrix.__matmul__
        else:
            def apply_kernel(vector):
                return kernel_action(sign, vector)
        for lag in (0, 3):
            result = check(sign, apply_kernel, lag)
            print(f"{q},{lag}," + ",".join(f"{value:.10g}" for value in result))


if __name__ == "__main__":
    main()
