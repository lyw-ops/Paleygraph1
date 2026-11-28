"""Replay the Schur projection and the same-threshold capped tail."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PREFIX = runpy.run_path(str(HERE / "paley-delayed-capped-credit-projection-check.py"))
ORBIT = PREFIX["ORBIT"]
DAMPED = PREFIX["DAMPED"]
full = PREFIX["full"]


def replay(n, sign, eta, cap_constant):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    q = (b-a) / sqrt(n)
    kernel = ORBIT["kernel"](n, sign)
    early, at_a, credit, end, late_negative, _, _ = PREFIX["trace"](
        n, sign, scale, a, b, b-1, kernel,
    )
    early = full(early)
    credit = full(credit)
    x = np.maximum(-full(end), 0)
    d = full(late_negative[0]-at_a)
    early_positive = np.maximum(early, 0)
    original_arg = x-abs(early)-credit-eta*q
    original = np.maximum(original_arg, 0)
    original[0] = 0

    source_cap = (b-a-1) * cap_constant / sqrt(scale)
    excluded = credit > source_cap
    excluded[0] = True
    kept = ~excluded
    assert not np.any(original[excluded])
    capped_credit = np.where(kept, credit, 0)
    indices = np.flatnonzero(excluded)
    sign_full = full(sign)
    column = ifft(sign_full).real

    def apply_k(row):
        return ifft(sign_full * fft(row)).real

    def negative(row):
        return (row - row.mean() - apply_k(row)) / 2

    gram = (np.eye(len(indices)) - 1/n - column[(indices[:, None]-indices) % n]) / 2
    row_bound = np.max(np.sum(abs(2*gram - np.eye(len(indices))), axis=1))
    assert row_bound < 1 - 64*np.finfo(float).eps, "increase the cap for the row-sum test"

    def correction(negative_row):
        coefficients = np.zeros(n)
        coefficients[indices] = np.linalg.solve(gram, negative_row[indices])
        return negative(coefficients)

    def projected(row):
        neg = negative(row)
        return neg - correction(neg)

    def corrected_reflection(row):
        removed = correction(negative(row))
        return np.where(kept, apply_k(row) + 2*removed + row.mean() - row[kept].mean(), 0)

    projected_credit = projected(capped_credit)
    projection_residual = float(np.linalg.norm(projected_credit-projected(d)))
    assert projection_residual < 1e-9
    assert max(abs(projected_credit[excluded])) < 1e-9
    capped_arg = projected_credit-capped_credit-early_positive-eta*q
    capped = np.where(kept, np.maximum(capped_arg, 0), 0)
    pd = negative(d)
    positive_d = d - d.mean() - pd
    w = d - early_positive - (x-abs(early)) - positive_d
    e = -d.mean() - correction(pd)
    scaled_residual = np.linalg.norm((capped_arg-original_arg-w-e)[kept])
    assert scaled_residual < 1e-9
    union = (capped > 0) | (original > 0)
    norm_difference = np.linalg.norm(capped-original)
    error_bound = np.linalg.norm(w[kept]) + sqrt(union.sum()) * np.max(abs(e[kept]))
    assert norm_difference <= error_bound + 1e-9

    reflected = corrected_reflection(capped_credit)
    centered_credit = np.where(kept, capped_credit-capped_credit[kept].mean(), 0)
    involution_residual = float(np.linalg.norm(corrected_reflection(reflected)-centered_credit))
    hinge_from_reflection = -(capped_credit+reflected+capped_credit[kept].mean())/2-early_positive-eta*q
    reflection_residual = float(np.linalg.norm((hinge_from_reflection-capped_arg)[kept]))
    assert max(involution_residual, reflection_residual) < 1e-9
    return dict(
        T=scale, excluded=len(indices), row_bound=float(row_bound), source_cap=source_cap,
        original_energy=float(np.dot(original, original)), capped_energy=float(np.dot(capped, capped)),
        tail_difference=float(norm_difference), endpoint_error=float(np.linalg.norm(w[kept])),
        coordinate_error=float(np.max(abs(e[kept]))), support_union=int(union.sum()),
        projection_residual=projection_residual, decomposition_residual=float(scaled_residual),
        involution_residual=involution_residual, reflection_residual=reflection_residual,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--cap", type=float, default=1.0)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.eta, args.cap) <= 0:
        parser.error("use a positive threshold and cap constant")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args.eta, args.cap))), flush=True)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], args.eta, args.cap)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
