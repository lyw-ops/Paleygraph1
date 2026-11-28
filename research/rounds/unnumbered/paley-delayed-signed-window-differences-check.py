"""Replay the signed difference test and its diffuse Paley model."""

import argparse
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np

SECTORS = runpy.run_path(str(Path(__file__).with_name("paley-delayed-sector-saturation-check.py")))
ORBIT = SECTORS["ORBIT"]


def replay(label, n, sign):
    plus, minus = SECTORS["sector_coefficients"](n, sign)
    _, T, _, counts, positive, m_plus, _ = plus
    _, _, _, _, negative, m_minus, _ = minus
    transform = ORBIT["evenfft"]
    kernel = ORBIT["kernel"](n, sign)
    k = transform(sign.astype(float)) / n

    def inner(left, right):
        return (counts * left) @ right

    D_plus = transform(m_plus)
    D_minus = transform(m_minus)
    assert min(D_plus.min(), D_minus.min()) >= -5e-10
    np.testing.assert_allclose([counts @ D_plus, counts @ D_minus], [n, n], rtol=5e-10)
    X = D_plus - D_minus
    U = D_plus + D_minus - 2
    A = U[0]
    leakage = counts[negative] @ np.abs(m_plus[negative]) + counts[positive] @ np.abs(m_minus[positive])
    assert np.max(np.abs(kernel(X) - U)) <= 2 * leakage + 5e-10
    assert np.max(np.abs(kernel(U) - X)) <= 2 * leakage + 5e-10
    assert abs(A - inner(k, X)) <= 2 * leakage + 5e-10

    retained = np.ones(len(X), dtype=bool)
    retained[0] = False
    pairs_to_drop = isqrt(n) // 40
    if pairs_to_drop:
        largest = np.argpartition(np.abs(X[1:]), -pairs_to_drop)[-pairs_to_drop:] + 1
        retained[largest] = False
    dropped = counts[~retained].sum()
    trim_cost = dropped * sqrt(2 * n + 1) / n * np.max(np.abs(X))
    assert abs(A - inner(k * retained, X)) <= 2 * leakage + trim_cost + 5e-10

    V = counts[positive] @ (m_plus[positive] ** 2) + counts[negative] @ (m_minus[negative] ** 2)
    max_positional = max(np.max(np.abs(m_plus[1:])), np.max(np.abs(m_minus[1:])))
    assert abs(inner(X, X) / n - V) <= 3 * max_positional * leakage + 5e-10

    beta = sqrt(T) / n
    model_plus = beta * positive.astype(float)
    model_minus = beta * negative.astype(float)
    model_plus[0] = model_minus[0] = 1
    model_D_plus = transform(model_plus)
    model_D_minus = transform(model_minus)
    assert min(model_D_plus.min(), model_D_minus.min()) > 0
    np.testing.assert_allclose(model_D_plus - model_D_minus, sqrt(T) * k, atol=5e-10)
    np.testing.assert_allclose((model_D_plus + model_D_minus)[1:], 2 - beta, atol=5e-10)
    np.testing.assert_allclose(inner(k, model_D_plus - model_D_minus), beta * (n - 1), atol=5e-10)

    outside_norm = sqrt(inner(X * retained, X)) / sqrt(T)
    outside_abs = (counts[retained] @ np.abs(X[retained])) / sqrt(n * T)
    print(f"{label:>10s} {dropped:4d} {A / sqrt(T):12.7f}  {inner(k * retained, X) / sqrt(T):12.7f}  "
          f"{outside_norm:12.7f} {outside_abs:12.7f} {n * V / T:12.7f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[53, 997, 12553, 22769, 100049, 1000033])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[31, 151, 313, 997])
    args = parser.parse_args()
    print("     field drop    A/sqrt(T)  trimmed pair   trimmed L2   scaled L1     nV/T")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign)
    for r in args.square_roots:
        full_sign = SECTORS["square_field_sign"](r)
        n = full_sign.size
        replay(f"{r}^2", n, full_sign[: n // 2 + 1])


if __name__ == "__main__":
    main()
