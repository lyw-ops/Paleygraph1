"""Replay the centered Jacobi cubic and the compensated energy certificate."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PREFIX = runpy.run_path(str(HERE / "paley-delayed-capped-credit-projection-check.py"))
ORBIT, DAMPED = PREFIX["ORBIT"], PREFIX["DAMPED"]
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
    early, credit = full(early), full(credit)
    d = full(late_negative[0]-at_a)
    excluded = np.flatnonzero((credit > (b-a-1)*cap_constant/sqrt(scale)) | (np.arange(n) == 0))
    kept = np.ones(n, dtype=bool)
    kept[excluded] = False
    original = np.maximum(np.maximum(-full(end), 0)-abs(early)-credit-eta*q, 0)
    original[0] = 0
    assert not np.any(original[excluded])
    source = np.where(kept, credit, 0)

    sign_full = full(sign)
    column = ifft(sign_full).real
    size = len(excluded)
    identity = np.eye(size)
    k_block = column[(excluded[:, None]-excluded) % n]
    mean_projection = np.full((size, size), 1/size)
    inverse_sqrt = identity + (1/sqrt(1-size/n)-1)*mean_projection
    h = inverse_sqrt @ k_block @ inverse_sqrt
    rho = np.linalg.norm(h, 2)
    assert rho < 1-64*np.finfo(float).eps, "increase the cap for the compression test"

    def apply_k(row):
        return ifft(sign_full*fft(row)).real

    def center_kept(row):
        return np.where(kept, row-row[kept].mean(), 0)

    def centered_compression(row):
        return center_kept(apply_k(row))

    def eliminated_coordinates(row):
        return inverse_sqrt @ (row[excluded]-row.mean())

    def coupling(coordinates):
        row = np.zeros(n)
        row[excluded] = inverse_sqrt @ coordinates
        return center_kept(apply_k(row))

    def negative(row):
        return (row-row.mean()-apply_k(row))/2

    p_ee = (identity-1/n-k_block)/2
    p_source = negative(source)
    correction = np.zeros(n)
    correction[excluded] = np.linalg.solve(p_ee, p_source[excluded])
    exact = p_source-negative(correction)
    x = center_kept(source)
    y = eliminated_coordinates(apply_k(x))
    eliminated_residual = np.linalg.norm(
        y - (identity-h) @ eliminated_coordinates(credit) + 2*eliminated_coordinates(negative(d)),
    )
    intertwining_residual = np.linalg.norm(centered_compression(coupling(y))+coupling(h @ y))
    spectrum_residual = np.linalg.norm(centered_compression(exact)+exact)

    ax = centered_compression(x)
    a2x = centered_compression(ax)
    a3x = centered_compression(a2x)
    cubic = (a2x-a3x)/2
    middle = np.linalg.solve(identity-h @ h, y)
    predicted_error = coupling((identity+h) @ (h @ (h @ middle))/2)
    cubic_residual = np.linalg.norm(cubic-exact-predicted_error)
    assert max(eliminated_residual, intertwining_residual, spectrum_residual, cubic_residual) < 1e-8

    d1 = np.dot(h @ y, h @ y)
    contraction_residual = abs(d1-np.dot(ax, ax)+np.dot(a2x, a2x))
    energy = np.dot(exact, exact)
    s1 = np.dot(ax, ax-a2x)/2
    compensated = np.dot(a2x, a2x-ax)/2
    tolerance = 1e-10*max(1, np.dot(ax, ax))
    assert contraction_residual <= tolerance
    assert s1-d1/(2*(1-rho))-tolerance <= energy <= s1-d1/(2*(1+rho))+tolerance
    assert abs(compensated-energy) <= rho*d1/(2*(1-rho))+tolerance

    debit = source+np.maximum(early, 0)+eta*q
    exact_tail = np.where(kept, np.maximum(exact-debit, 0), 0)
    cubic_tail = np.where(kept, np.maximum(cubic-debit, 0), 0)
    return dict(
        T=scale, excluded=size, rho=float(rho), energy=float(energy),
        compensated_energy=float(compensated), norm_drop=float(d1),
        original_tail_energy=float(np.dot(original, original)),
        exact_tail_energy=float(np.dot(exact_tail, exact_tail)),
        cubic_tail_difference=float(np.linalg.norm(cubic_tail-exact_tail)),
        eliminated_residual=float(eliminated_residual), intertwining_residual=float(intertwining_residual),
        spectrum_residual=float(spectrum_residual), cubic_residual=float(cubic_residual),
        contraction_residual=float(contraction_residual),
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
        parser.error("use positive thresholds")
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
