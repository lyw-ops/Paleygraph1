"""Replay the finite Jacobi path expansion on the actual charged window."""

import argparse
from itertools import permutations
import json
from math import comb, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PREFIX = runpy.run_path(str(HERE / "paley-delayed-capped-credit-projection-check.py"))
ORBIT, DAMPED = PREFIX["ORBIT"], PREFIX["DAMPED"]
full = PREFIX["full"]


def simple_paths(block):
    edge = block.copy()
    np.fill_diagonal(edge, 0)
    square = edge @ edge
    diagonal = np.diag(square)
    two = square.copy()
    np.fill_diagonal(two, 0)
    three = square @ edge - (diagonal[:, None]+diagonal) * edge + edge**3
    np.fill_diagonal(three, 0)
    return (np.eye(len(edge)), edge, two, three)


def enumeration_residual(block, matrices):
    if len(block) > 8:
        return None
    residual = 0.0
    for length, matrix in enumerate(matrices, 1):
        counted = np.zeros_like(block)
        for vertices in permutations(range(len(block)), length):
            weight = 1.0
            for first, second in zip(vertices, vertices[1:]):
                weight *= block[first, second]
            counted[vertices[0], vertices[-1]] += weight
        residual = max(residual, float(np.linalg.norm(counted-matrix)))
    assert residual < 1e-9
    return residual


def replay(n, sign, eta, cap):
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
    cap_value = (b-a-1)*cap/sqrt(scale)
    excluded = np.flatnonzero((credit > cap_value) | (np.arange(n) == 0))
    bulk = excluded[1:]
    kept = np.ones(n, dtype=bool)
    kept[excluded] = False
    original_tail = np.maximum(np.maximum(-full(end), 0)-abs(early)-credit-eta*q, 0)
    original_tail[0] = 0
    assert not np.any(original_tail[excluded])
    source = np.where(kept, credit, 0)

    sign_full = full(sign)
    k_column = ifft(sign_full).real
    h = k_column[(excluded[:, None]-excluded) % n]+1/n
    rho_actual = np.max(np.sum(abs(h), axis=1))
    assert rho_actual < 1-64*np.finfo(float).eps, "increase the cap for the row-sum test"

    def apply_k(row):
        return ifft(sign_full*fft(row)).real

    def apply_b(row):
        return apply_k(row)+row.mean()

    rhs = apply_b(source)[excluded]
    exact_matrix = np.eye(len(excluded))-h
    exact_extension = np.zeros(n)
    exact_extension[excluded] = np.linalg.solve(exact_matrix, rhs)
    exact = apply_b(source+exact_extension)
    endpoint_residual = np.max(abs(exact_matrix @ credit[excluded]-rhs-(d-apply_b(d))[excluded]))
    assert endpoint_residual < 1e-9

    b_paths = simple_paths(h[1:, 1:])
    k_paths = simple_paths(h[1:, 1:]-1/n)
    enumerated = enumeration_residual(h[1:, 1:], b_paths)
    mu = np.max(abs(k_column+1/n))
    rho_count = len(excluded)*mu
    base = -source/2 - np.maximum(early, 0) - eta*q
    exact_tail = np.where(kept, np.maximum(base-exact/2, 0), 0)
    result = dict(
        T=scale, removed=len(excluded), row_bound=float(rho_actual),
        endpoint_residual=float(endpoint_residual), enumeration_residual=enumerated,
        original_energy=float(np.dot(original_tail, original_tail)),
        capped_energy=float(np.dot(exact_tail, exact_tail)),
        marked_coefficient_error=float(abs(rhs[0]-credit[0])),
    )

    k_rhs = apply_k(source)[bulk]
    result["minimum_bulk_coefficient"] = float(k_rhs.min()) if len(k_rhs) else None
    for length in (1, 2, 3, 4):
        finite_extension = np.zeros(n)
        finite_extension[0] = rhs[0]
        finite_extension[bulk] = sum(matrix @ rhs[1:] for matrix in b_paths[:length])
        finite = apply_b(source+finite_extension)
        finite_error = np.max(abs((finite-exact)[kept]))
        deleted_bound = mu**2 * sum(
            (r+comb(r, 2))*rho_count**(r-1) for r in range(2, length+1)
        )
        longer_bound = mu**2*len(excluded)*rho_actual**length/(1-rho_actual)
        assert finite_error <= source.sum()*(deleted_bound+longer_bound)+1e-9

        pure_extension = np.zeros(n)
        pure_extension[bulk] = sum(matrix @ k_rhs for matrix in k_paths[:length])
        pure = apply_k(source+pure_extension)+credit[0]*k_column+source[kept].mean()
        pure_tail = np.where(kept, np.maximum(base-pure/2, 0), 0)
        union_size = np.count_nonzero((pure_tail > 0) | (exact_tail > 0))
        pure_error = np.max(abs((pure-exact)[kept]))
        tail_difference = np.linalg.norm(pure_tail-exact_tail)
        assert tail_difference <= pure_error*sqrt(union_size)/2+1e-9
        result[f"depth_{length}"] = dict(
            finite_transport_error=float(finite_error), pure_transport_error=float(pure_error),
            pure_tail_difference=float(tail_difference),
        )
    return result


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
