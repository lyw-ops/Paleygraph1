"""Certify the rooted ridge column and its negative part on high opposite sites."""

import argparse
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np
from scipy.sparse.linalg import LinearOperator, cg


BASE = runpy.run_path(str(Path(__file__).with_name("paley-delayed-paired-root-check.py")))
STATIONARY, DAMPED, ORBIT = BASE["STATIONARY"], BASE["DAMPED"], BASE["ORBIT"]


def enclosure(n, sign, sigma, complement, rounded_w, state_error, trial, T, thresholds):
    counts = [1] + [2] * (len(sign) - 2) + [1]
    damping = 1 / arb(T).sqrt()
    rho = arb(4 * T) / (4 * T + 1)
    kappa = (2 - rho) * rho
    frequencies = DAMPED["expand"]([int(value == sigma) for value in sign])

    def project(row):
        spectral = acb.dft(DAMPED["expand"](row))
        applied = acb.dft([freq * value for freq, value in zip(frequencies, spectral)], inverse=True)
        return [value.real for value in applied[:len(sign)]]

    q = project([arb(1)] + [arb(0)] * (len(sign) - 1))
    rounded_v = STATIONARY["round_arb"](trial)
    sample = [value if retain else arb(0) for value, retain in zip(project(rounded_v), complement)]
    image = [damping * value + 4*kappa * sampled for value, sampled in zip(rounded_v, project(sample))]
    residual_sq = sum(c * (damping * source - target)**2 for c, source, target in zip(counts, q, image))
    inverse_error = (residual_sq.sqrt().upper() / damping).upper()
    root_lower = sum(c * value * (2*damping * source - target)
                     for c, value, source, target in zip(counts, rounded_v, q, image)) / damping
    root_upper = root_lower + residual_sq / damping**2
    negative_fourth = sum((c * (-value).max(arb(0))**4 for c, value, observed in zip(counts, rounded_v, complement)
                           if observed), arb(0))
    fourth_root = negative_fourth.sqrt().sqrt()
    fourth_factor_lower = n * (fourth_root - inverse_error).max(arb(0))**4 / damping
    fourth_factor_upper = n * (fourth_root + inverse_error)**4 / damping
    high = []
    for denominator in thresholds:
        cutoff = 1 / (denominator * damping * arb(n).sqrt())
        counts_lower, counts_upper = 0, 0
        trial_lower, trial_upper = arb(0), arb(0)
        for c, signed_w, signed_v, on_complement in zip(counts, rounded_w, rounded_v, complement):
            if not on_complement:
                continue
            value = abs(signed_w) - cutoff
            negative_square = (-signed_v).max(arb(0))**2
            if value > state_error:
                counts_lower += c
                trial_lower += c * negative_square
            if not value <= -state_error:
                counts_upper += c
                trial_upper += c * negative_square
        lower = (trial_lower.sqrt() - inverse_error).max(arb(0)) / damping.sqrt()
        upper = (trial_upper.sqrt() + inverse_error) / damping.sqrt()
        high.append(dict(epsilon=f"1/{denominator}", size_lower=counts_lower, size_upper=counts_upper,
                         scaled_negative_lower=DAMPED["formatted"](lower, False),
                         scaled_negative_upper=DAMPED["formatted"](upper, True)))
    return dict(root_lower=DAMPED["formatted"](root_lower, False),
                root_upper=DAMPED["formatted"](root_upper, True),
                negative_fourth_factor_lower=DAMPED["formatted"](fourth_factor_lower, False),
                negative_fourth_factor_upper=DAMPED["formatted"](fourth_factor_upper, True),
                high=high)


def replay(label, n, sign, precision, thresholds):
    T = round(n ** (1 / 3))
    T += T**3 < n
    b = 4 * T
    rho = b / (b + 1)
    kappa = (2 - rho) * rho
    damping = 1 / np.sqrt(T)
    kernel = ORBIT["kernel"](n, sign)
    w, _ = DAMPED["solve"](kernel, len(sign), b)
    phi = ORBIT["activation"](w)
    bulk_sign = np.where(w >= 0, 1, -1)
    weights = np.full(len(sign), np.sqrt(2))
    weights[[0, -1]] = 1
    j = weights / np.sqrt(n)
    root = np.zeros_like(w)
    root[0] = 1
    with ctx.workprec(precision):
        _, _, state_error = DAMPED["enclose"](sign, w, b)
        rounded_w = STATIONARY["round_arb"](w)
        assert all(abs(value) > state_error for value in rounded_w[1:]), "stationary sign unresolved"
        for sigma in (1, -1):
            complement = bulk_sign != sigma
            complement[0] = False

            def project(v):
                return (v - j * (j @ v) + sigma * weights * kernel(v / weights)) / 2

            def observe(v):
                return damping * v + 4*kappa * project(complement * project(v))

            q = project(root)
            operator = LinearOperator((len(root), len(root)), matvec=observe, dtype=float)
            v, info = cg(operator, damping * q, rtol=4e-12, atol=0, maxiter=10000)
            assert info == 0 and np.linalg.norm(observe(v) - damping * q) < 2e-9
            activity = weights * (phi - sigma * w) / 2
            x = project(weights * (phi + sigma * w) / 2)
            np.testing.assert_allclose(activity[0] * (q @ v),
                                       (1 - rho) * (x @ v) - (activity * complement) @ v,
                                       atol=2e-8, rtol=0)
            record = enclosure(n, sign, sigma, complement, rounded_w, state_error, v / weights, T, thresholds)
            print(json.dumps(dict(field=label, T=T, sign=sigma, **record)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[997, 8209, 22769, 100049])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 97, 313])
    parser.add_argument("--threshold-denominators", nargs="+", type=int, default=[1, 2, 4])
    parser.add_argument("--precision", type=int, default=128)
    args = parser.parse_args()
    if args.precision < 64 or min(args.threshold_denominators) <= 0:
        parser.error("expected positive denominators and at least 64 bits of precision")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.precision, args.threshold_denominators)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[: n // 2 + 1], args.precision, args.threshold_denominators)


if __name__ == "__main__":
    main()
