"""Floating diagnostics for the R227 primal and KKT dual at chosen finite orders."""

import argparse
import json

import numpy as np
from scipy.optimize import minimize
from square_control import square_field_sign
from theta import paley_sign


def solve(order, sign):
    n = len(sign)
    half = np.arange(n // 2 + 1)
    j = np.ones(n) / np.sqrt(n)
    width = 1
    while width**3 < n:
        width += 1
    delta = 4 * width / (4 * width + 2)

    def apply_k(rows):
        return np.fft.ifft(sign.reshape((n,) + (1,) * (rows.ndim - 1))
                           * np.fft.fft(rows, axis=0), axis=0).real

    even = np.zeros((n, len(half)))
    orbit_sizes = np.ones(len(half))
    for column, root in enumerate(half):
        orbit = {root, (-root) % n}
        orbit_sizes[column] = len(orbit)
        even[list(orbit), column] = 1 / np.sqrt(len(orbit))
    k_even = apply_k(even)
    plus = (even + delta * k_even) / 2
    minus = (even - delta * k_even) / 2
    bulk = np.concatenate((plus[half[1:]], minus[half[1:]]))
    mass = j @ even
    constant = even.T @ (2 * j)

    def root(z):
        return even[0] @ z - np.hypot(delta * (k_even[0] @ z), 2)

    def grad_root(z):
        marked = delta * (k_even[0] @ z)
        return even[0] - (marked / np.hypot(marked, 2)) * delta * k_even[0]

    w = np.zeros(n)
    for _ in range(120 * width):
        activation = np.abs(w)
        activation[0] = np.hypot(w[0], 2)
        w = delta * apply_k(activation)
    activation = np.abs(w)
    activation[0] = np.hypot(w[0], 2)
    start = even.T @ (2 * activation / (j @ activation))

    fit = minimize(
        lambda z: 0.5 * np.dot(z - constant, z - constant),
        start, jac=lambda z: z - constant, method="SLSQP",
        constraints=[
            {"type": "eq", "fun": lambda z: mass @ z - 2, "jac": lambda z: mass},
            {"type": "ineq", "fun": root, "jac": grad_root},
            {"type": "ineq", "fun": lambda z: bulk @ z, "jac": lambda z: bulk},
        ],
        options={"ftol": 1e-12, "maxiter": 500},
    )
    if not fit.success:
        raise ValueError(f"{order}: {fit.message}")
    plus_row, minus_row = plus @ fit.x, minus @ fit.x
    h = even @ (fit.x - constant)
    scale = 2 * fit.multipliers[1] / (plus_row[0] + minus_row[0])
    f_plus, f_minus = np.zeros(n), np.zeros(n)
    for row, primal, multipliers in zip(
        (f_plus, f_minus), (plus_row, minus_row), np.split(fit.multipliers[2:], 2)
    ):
        row[0] = 1 / primal[0]
        for k, site in enumerate(half[1:]):
            row[site] = row[(-site) % n] = multipliers[k] / (scale * orbit_sizes[k + 1])

    mu_plus, mu_minus = float(j @ f_plus), float(j @ f_minus)
    deficit = 1 - (mu_plus + mu_minus) / 2
    U_plus = f_plus - mu_plus * j + delta * apply_k(f_plus)
    U_minus = f_minus - mu_minus * j - delta * apply_k(f_minus)
    W = U_plus + U_minus
    norm = np.linalg.norm(W)
    rho = np.dot(U_plus, U_minus) / norm**2
    largest_secondary = [float(np.max(f[1:]) / f[0]) for f in (f_plus, f_minus)]
    near_root = [int(np.sum(f[1:] / f[0] >= 1 - deficit)) for f in (f_plus, f_minus)]
    return dict(
        order=order, T=width, C=float(np.linalg.norm(h)), Delta=deficit,
        individual_deficit=[1-mu_plus, 1-mu_minus], rho=float(rho),
        largest_secondary_ratio=largest_secondary, near_root_counts=near_root,
        gap=float(abs(np.linalg.norm(h)-4*deficit/norm)),
        root_residual=float(abs(plus_row[0]*minus_row[0]-1)),
        positivity_violation=float(max(0, -min(plus_row.min(), minus_row.min()))),
        stationarity_residual=float(np.linalg.norm(h-(scale/2)*W)),
        complementarity_residual=float(max(abs(plus_row @ f_plus-1), abs(minus_row @ f_minus-1))),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or one prime square root")
    for p in args.primes:
        print(json.dumps(solve(p, paley_sign(p))), flush=True)
    for root in args.square_roots:
        print(json.dumps(solve(root**2, square_field_sign(root))), flush=True)


if __name__ == "__main__":
    main()
