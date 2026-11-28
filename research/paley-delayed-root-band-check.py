"""Certify the contribution near the damping width in the rooted observation."""

import argparse
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg


BASE = runpy.run_path(str(Path(__file__).with_name("paley-delayed-paired-root-check.py")))
STATIONARY, DAMPED, ORBIT = BASE["STATIONARY"], BASE["DAMPED"], BASE["ORBIT"]


def outward_band(sign, sigma, complement, trial, n, rho):
    """Bound the spectral contribution of observation eigenvalues at most h²."""
    sector = DAMPED["expand"]([int(value == sigma) for value in sign])
    h = 2 * (1 - rho)
    kappa = (2 - rho) * rho
    counts = [1] + [2] * (len(sign) - 2) + [1]

    def project(row):
        direct = acb.dft(DAMPED["expand"](row))
        inverse = acb.dft([s * x for s, x in zip(sector, direct)], inverse=True)
        return [value.real for value in inverse[:len(sign)]]

    q = project([arb(1)] + [arb(0)] * (len(sign) - 1))
    x = STATIONARY["round_arb"](trial)
    sample = [value if retain else arb(0) for value, retain in zip(project(x), complement)]
    mx = [h*h * value + 4*kappa * observed for value, observed in zip(x, project(sample))]
    variational = sum(c * value * (2 * source - image) for c, value, source, image in zip(counts, x, q, mx))
    residual_sq = sum(c * (source - image)**2 for c, source, image in zip(counts, q, mx))
    location_lower = variational.lower()
    location_upper = (variational + residual_sq / (h*h)).upper()
    error = (residual_sq.sqrt().upper() / (h*h)).upper()
    norm = sum(c * value**2 for c, value in zip(counts, x)).sqrt()
    damping_lower = (h*h * (norm - error).max(arb(0))**2).lower()
    damping_upper = (h*h * (norm + error)**2).upper()
    band_lower = (((1 + 4*kappa) * damping_lower - location_upper) / (4*kappa)).max(arb(0))
    band_upper = ((1 + 4*kappa) * damping_upper).min(location_upper)
    return dict(resolvent_lower=DAMPED["formatted"](location_lower, False),
                resolvent_upper=DAMPED["formatted"](location_upper, True),
                damping_lower=DAMPED["formatted"](damping_lower, False),
                damping_upper=DAMPED["formatted"](damping_upper, True),
                band_lower=DAMPED["formatted"](band_lower, False),
                band_upper=DAMPED["formatted"](band_upper, True))


def numeric_observation(project, complement, root, h, kappa):
    def observe(v):
        return h*h * v + 4*kappa * project(complement * project(v))

    q = project(root)
    operator = LinearOperator((len(root), len(root)), matvec=observe, dtype=float)
    y, flag = cg(operator, q, rtol=4e-12, atol=0, maxiter=10000)
    assert flag == 0 and np.linalg.norm(observe(y) - q) < 2e-9
    np.testing.assert_allclose(q @ y, h*h * (y @ y) + 4*kappa * np.linalg.norm(complement * y)**2,
                               atol=2e-9)
    return y, observe


def replay(label, n, sign, precision, stable_first):
    T = round(n ** (1 / 3))
    T += T**3 < n
    b = 4 * T
    rho = b / (b + 1)
    h = 2 * (1 - rho)
    kappa = (2 - rho) * rho
    kernel = ORBIT["kernel"](n, sign)
    w, _ = DAMPED["solve"](kernel, len(sign), b)
    weights = np.full(len(sign), np.sqrt(2))
    weights[[0, -1]] = 1
    root = np.zeros_like(w)
    root[0] = 1
    j = weights / np.sqrt(n)
    bulk_sign = np.where(w >= 0, 1, -1)
    phi = ORBIT["activation"](w)
    g = ORBIT["total"](phi) / (2 * np.sqrt(n))

    with ctx.workprec(precision):
        _, _, error = DAMPED["enclose"](sign, w, b)
        assert all(abs(value) > error for value in STATIONARY["round_arb"](w)[1:]), "stationary sign unresolved"
        if stable_first:
            first = acb.dft(DAMPED["expand"](list(map(int, sign))), inverse=True)
        for sigma in (1, -1):
            complement = bulk_sign != sigma
            complement[0] = False
            def project(v):
                return (v - j * (j @ v) + sigma * weights * kernel(v / weights)) / 2

            y, observe = numeric_observation(project, complement, root, h, kappa)
            x = project(weights * (phi + sigma * w) / 2)
            opposite_root = (phi[0] - sigma * w[0]) / 2
            constant = project(complement * j)
            rhs = 2 * h * opposite_root * project(root) - 4*rho*g * constant
            np.testing.assert_allclose(observe(x), rhs, atol=2e-8, rtol=0)
            fit = x - 2*h * opposite_root * y
            np.testing.assert_allclose(observe(fit), -4*rho*g * constant, atol=2e-8, rtol=0)
            record = outward_band(sign, sigma, complement, y / weights, n, arb(b) / (b + 1))
            print(json.dumps(dict(field=label, T=T, sign=sigma, mask="stationary", **record)), flush=True)

            if stable_first:
                early = np.array([sigma * value.real < 0 for value in first[:len(sign)]])
                early[0] = False
                retained = complement & early
                trial, _ = numeric_observation(project, retained, root, h, kappa)
                record = outward_band(sign, sigma, retained, trial / weights, n, arb(b) / (b + 1))
                print(json.dumps(dict(field=label, T=T, sign=sigma, mask="stable_first_subset", **record)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[401, 997, 1597, 4093, 8209, 22769])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 97, 151])
    parser.add_argument("--precision", type=int, default=128)
    parser.add_argument("--stable-first", action="store_true")
    args = parser.parse_args()
    if args.precision < 64:
        parser.error("expected at least 64 bits")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.precision, args.stable_first)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[:n // 2 + 1], args.precision, args.stable_first)


if __name__ == "__main__":
    main()
