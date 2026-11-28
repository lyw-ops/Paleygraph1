"""Replay the paired constant response and certify the rooted observation."""

import argparse
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg, minres


STATIONARY = runpy.run_path(str(Path(__file__).with_name("paley-delayed-stationary-root-check.py")))
DAMPED, ORBIT = STATIONARY["DAMPED"], STATIONARY["ORBIT"]


def certified_observation(sign, sigma, complement, trial, n, rho):
    """Enclose the positive inverse quadratic by its variational residual."""
    full_sector = DAMPED["expand"]([int(value == sigma) for value in sign])
    h = 2 * (1 - rho)
    kappa = (2 - rho) * rho
    counts = [1] + [2] * (len(sign) - 2) + [1]

    def project(row):
        direct = acb.dft(DAMPED["expand"](row))
        inverse = acb.dft([s * x for s, x in zip(full_sector, direct)], inverse=True)
        return [value.real for value in inverse[:len(sign)]]

    q = project([arb(1)] + [arb(0)] * (len(sign) - 1))
    x = STATIONARY["round_arb"](trial)
    px = project(x)
    on_complement = [value if retain else arb(0) for value, retain in zip(px, complement)]
    mx = [h*h * value + 4*kappa * observed for value, observed in zip(x, project(on_complement))]
    lower = sum(weight * value * (2 * source - image) for weight, value, source, image in zip(counts, x, q, mx))
    residual_squared = sum(weight * (source - image)**2 for weight, source, image in zip(counts, q, mx))
    return DAMPED["formatted"](lower, False), DAMPED["formatted"](lower + residual_squared / (h*h), True)


def sign_response(n, sign, T, trial, weights, kernel, sigma, certify):
    b = 4 * T
    rho = b / (b + 1)
    alpha = 2 - rho
    h = 2 * (1 - rho)
    kappa = alpha * rho
    j = weights / np.sqrt(n)
    root = np.zeros_like(j)
    root[0] = 1
    mask = np.where(trial >= 0, 1, -1)
    mask[0] = sigma
    complement = mask != sigma

    def K(x):
        return weights * kernel(x / weights)

    def full(x):
        return alpha * (K(x) + sigma * j * (j @ x)) - rho * mask * x

    u, info = minres(LinearOperator((len(sign), len(sign)), matvec=full, dtype=float),
                     j, rtol=1e-13, maxiter=12000)
    assert info == 0 and np.linalg.norm(full(u) - j) < 2e-9
    g = sigma * (j @ u)
    J = u @ u
    np.testing.assert_allclose(g, (1 + 2*h*J) / (2*alpha), rtol=2e-8, atol=2e-8)
    u = u / (sigma * g)
    x = rho * (1 / (h * g) - 1)
    w = weights * trial
    E = w @ w
    c = rho * (np.sqrt(trial[0]**2 + 4) - sigma * trial[0])
    U = (E - (w @ u)**2 / (u @ u)) / c**2
    expected = E * (1 + x * (1 - x / E)) / (1 + x - h*x*x/(2*rho*rho))
    np.testing.assert_allclose(c*c * U, expected, atol=2e-8)

    def project(v):
        return (v - j * (j @ v) + sigma * K(v)) / 2

    def matrix(v):
        return h*h * v + 4*kappa * project(complement * project(v))

    q = project(root)
    result, info = cg(LinearOperator((len(sign), len(sign)), matvec=matrix, dtype=float),
                      q, rtol=5e-12, atol=0, maxiter=10000)
    assert info == 0 and np.linalg.norm(matrix(result) - q) < 2e-9
    Z = q @ result
    assert U - 0.25000001 <= kappa * Z <= U + 1e-8
    values = dict(x=float(x), constant_square=float(J), angle_residual=float(U), rooted_inverse=float(Z),
                  retained_energy_fraction=float(c*c * U / E),
                  identity_residual=float(abs((u @ u) - (1 + x - h*x*x/(2*rho*rho)))))
    if certify:
        lower, upper = certified_observation(sign, sigma, complement, result / weights, n, arb(b) / (b + 1))
        values.update(outward_lower=lower, outward_upper=upper)
    return u, values


def replay(label, n, sign, precision):
    T = round(n ** (1 / 3))
    T += T**3 < n
    b = 4 * T
    kernel = ORBIT["kernel"](n, sign)
    trial, _ = DAMPED["solve"](kernel, len(sign), b)
    weights = np.full(len(sign), np.sqrt(2))
    weights[[0, -1]] = 1
    with ctx.workprec(precision):
        _, _, error = DAMPED["enclose"](sign, trial, b)
        raw = STATIONARY["round_arb"](trial)
        certified = all(abs(value) > error for value in raw[1:])
        plus_u, plus = sign_response(n, sign, T, trial, weights, kernel, 1, certified)
        minus_u, minus = sign_response(n, sign, T, trial, weights, kernel, -1, certified)
    E = ORBIT["sq"](trial)
    m = ORBIT["total"](ORBIT["activation"](trial)) / np.sqrt(n)
    np.testing.assert_allclose(plus_u - minus_u, (m / 2) * weights * trial, atol=2e-8, rtol=0)
    np.testing.assert_allclose(plus["x"] + minus["x"], E, atol=2e-8, rtol=0)
    stronger = plus if plus["constant_square"] >= minus["constant_square"] else minus
    assert stronger["retained_energy_fraction"] >= 0.5 - 1e-8
    print(json.dumps(dict(field=label, T=T, stationary_energy=E, certified_signs=certified,
                          paired_norm_residual=float(np.linalg.norm(plus_u - minus_u - (m / 2) * weights * trial)),
                          plus=plus, minus=minus)), flush=True)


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
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[:n // 2 + 1], args.precision)


if __name__ == "__main__":
    main()
