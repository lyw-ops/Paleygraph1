"""Check the centered root resolvent on the damped zero-floor sign partition."""

import argparse
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np
from scipy.sparse.linalg import LinearOperator, minres


DAMPED = runpy.run_path(str(Path(__file__).with_name("paley-damped-window-certificate.py")))
ORBIT = DAMPED["ORBIT"]
SCALE = 10**14


def round_arb(values):
    return [arb(round(float(x) * SCALE)) / SCALE for x in values]


def outward_inverse(trial, full_sign, mask, sigma, rho, forcing):
    n = len(full_sign)
    raw = round_arb(trial)
    full = DAMPED["expand"](raw)
    mean = sum(full) / n
    frequencies = acb.dft(full)
    transformed = acb.dft([s * x for s, x in zip(full_sign, frequencies)], inverse=True)
    h = 2 * (1 - rho)
    errors = [rhs - (2 - rho) * (value.real + sigma * mean) + rho * int(d) * x
              for rhs, value, d, x in zip(forcing, transformed, mask, raw)]
    error = sum((1 if i in (0, n // 2) else 2) * value**2 for i, value in enumerate(errors))
    return raw, (error.sqrt().upper() / h).upper()


def scalar_bounds(root, constant, root_error, constant_error):
    counts = [1] + [2] * (len(root) - 2) + [1]
    root_norm = sum(count * x**2 for count, x in zip(counts, root)).sqrt()
    constant_norm = sum(count * x**2 for count, x in zip(counts, constant)).sqrt()
    root_square = (root_norm + arb(0, root_error))**2
    constant_square = (constant_norm + arb(0, constant_error))**2
    product_error = root_norm * constant_error + constant_norm * root_error + root_error * constant_error
    product = sum(count * x * y for count, x, y in zip(counts, root, constant))
    return root_square, constant_square, product + arb(0, product_error.upper())


def sign_report(n, sign, T, trial, minus_mark, stationary_bounds, kernel, sigma):
    b = 4 * T
    rho = b / (b + 1)
    alpha = 2 - rho
    h = 2 * (1 - rho)
    weights = np.full(len(sign), np.sqrt(2))
    weights[[0, -1]] = 1
    j = weights / np.sqrt(n)
    root = np.zeros_like(j)
    root[0] = 1
    mask = np.where(trial >= 0, 1, -1)
    mask[0] = sigma

    def matrix(x):
        return alpha * (weights * kernel(x / weights) + sigma * j * (j @ x)) - rho * mask * x

    operator = LinearOperator((len(sign), len(sign)), matvec=matrix, dtype=float)
    r, root_info = minres(operator, root, rtol=1e-13, maxiter=12000)
    c, constant_info = minres(operator, j, rtol=1e-13, maxiter=12000)
    assert root_info == constant_info == 0
    residual = max(np.linalg.norm(matrix(r) - root), np.linalg.norm(matrix(c) - j))
    assert residual < 2e-9
    first, second, cross = r @ r, c @ c, r @ c
    ratio = (1 - h * h * second) / (1 + 2 * h * second)
    unexplained = first - cross**2 / second
    const_remainder = ratio**2 * cross**2 / second
    energy = unexplained + const_remainder
    outside_constant = (1 - h*h*second) / (4 * alpha * rho)
    removed_mean = 2 * alpha * h * cross / (1 + 2 * h * second)
    assert 0 <= outside_constant <= 1 / (4 * alpha * rho)
    np.testing.assert_allclose(energy, np.linalg.norm(r - removed_mean * c)**2, atol=1e-8, rtol=0)
    mark = np.sqrt(trial[0]**2 + 4) - sigma * trial[0]
    gap = abs(energy - ORBIT["sq"](trial) / (rho * mark)**2)
    assert gap < 1e-6
    values = dict(unprojected_square=float(first), constant_h2_square=float(h*h*second),
                  angle_residual=float(unexplained), constant_remainder=float(const_remainder),
                  centered_square=float(energy), identity_residual=gap)

    if minus_mark is not None:
        rho_ball = arb(b) / (b + 1)
        h_ball = 2 * (1 - rho_ball)
        full_sign = DAMPED["expand"](list(map(int, sign)))
        j_arb = [1 / arb(n).sqrt()] * len(sign)
        root_arb = [arb(int(i == 0)) for i in range(len(sign))]
        root_trial, root_error = outward_inverse(r / weights, full_sign, mask, sigma, rho_ball, root_arb)
        const_trial, const_error = outward_inverse(c / weights, full_sign, mask, sigma, rho_ball, j_arb)
        R, J, B = scalar_bounds(root_trial, const_trial, root_error, const_error)
        U = R - B**2 / J
        V = ((1 - h_ball**2 * J) / (1 + 2 * h_ball * J))**2 * B**2 / J
        removed_mean_ball = 2 * (2 - rho_ball) * h_ball * B / (1 + 2 * h_ball * J)
        outside_ball = (1 - h_ball**2 * J) / (4 * (2 - rho_ball) * rho_ball)
        mark_ball = minus_mark if sigma == 1 else 4 / minus_mark
        assert ((U + V) * (rho_ball * mark_ball)**2).overlaps(stationary_bounds)
        values.update(R_lower=DAMPED["formatted"](R, False),
                      centered_upper=DAMPED["formatted"](U + V, True),
                      angle_residual_upper=DAMPED["formatted"](U, True),
                      const_remainder_upper=DAMPED["formatted"](V, True),
                      outside_contribution_upper=DAMPED["formatted"](removed_mean_ball**2 * outside_ball, True))
    return values


def replay(label, n, sign, precision):
    kernel = ORBIT["kernel"](n, sign)
    T = round(n ** (1 / 3))
    T += T**3 < n
    b = 4 * T
    trial, _ = DAMPED["solve"](kernel, len(sign), b)
    with ctx.workprec(precision):
        lo, hi, error = DAMPED["enclose"](sign, trial, b)
        assert error.is_finite()
        raw = round_arb(trial)
        fixed_mark = raw[0] + arb(0, error)
        lower_mark = (fixed_mark**2 + 4).sqrt() - fixed_mark
        stationary_bounds = lo.union(hi)
        certified = all(abs(value) > error for value in raw[1:])
        for sigma in (1, -1):
            point_report = sign_report(n, sign, T, trial, lower_mark if certified else None,
                                       stationary_bounds, kernel, sigma)
            print(json.dumps(dict(field=label, T=T, root_sign=sigma, certified_signs=certified,
                                  stationary_energy=ORBIT["sq"](trial), **point_report)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[97, 401, 997, 1597, 4093, 8209, 22769])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 97, 151])
    parser.add_argument("--precision", type=int, default=128)
    args = parser.parse_args()
    if args.precision < 64:
        parser.error("expected at least 64 bits")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.precision)
    for r in args.square_roots:
        sign = DAMPED["square_field_sign"](r)
        n = len(sign)
        replay(f"{r}^2", n, sign[: n // 2 + 1], args.precision)


if __name__ == "__main__":
    main()
