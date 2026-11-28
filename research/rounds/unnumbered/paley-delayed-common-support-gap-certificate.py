"""Certify finite even, nonnegative Paley gaps on the actual window supports."""

import argparse
from decimal import Decimal
import json
from math import floor, isqrt
from pathlib import Path
import runpy

from flint import acb, arb, arb_mat, ctx
import numpy as np
from scipy.linalg import cholesky, eigh, solve_triangular
from scipy.optimize import minimize, minimize_scalar

ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign

STATE_SCALE = 10**15
MATRIX_SCALE = 10**13
RESULT_SCALE = 10**10


def expand(half):
    return half + half[-2:0:-1]


def certified_supports(n, signs, kappa):
    horizon = round(n ** (1 / 3))
    horizon += horizon**3 < n
    a, b = isqrt(horizon), 4 * horizon
    kernel = ORBIT["kernel"](n, signs)
    size = len(signs)
    offsets = [arb(4)] + [arb(4) / (horizon * n)] * (size - 1)
    rounded = [0] * size
    rows = [[arb(0) for _ in range(size)] for _ in range(2)]
    radius = arb(0)
    row_radius = arb(0)
    for t in range(b):
        trial = [arb(value) / STATE_SCALE for value in rounded]
        phi = [(z * z + offset).sqrt() for z, offset in zip(trial, offsets)]
        weight = arb(0)
        if t < horizon:
            denominator = 2 ** (horizon - t)
            weight += arb(denominator - 1) / (horizon * denominator)
        if a <= t:
            weight += arb(1) / (b - a)
        for j, sign in enumerate((1, -1)):
            rows[j] = [old + weight * (f + sign * z) / 2 for old, f, z in zip(rows[j], phi, trial)]
        row_radius = (row_radius + weight * radius).upper()
        numerical_z = np.array(rounded, dtype=float) / STATE_SCALE
        numerical_phi = np.array([float(value.mid()) for value in phi])
        next_z = (numerical_z + kernel(numerical_phi)) / 2
        updated = [round(float(value) * STATE_SCALE) for value in next_z]
        linear_part = [arb(2 * new - old) / STATE_SCALE for new, old in zip(updated, rounded)]
        z_hat = acb.dft(expand(linear_part))
        phi_hat = acb.dft(expand(phi))
        residuals = [abs(z_hat[i] - int(sign) * phi_hat[i]).upper() for i, sign in enumerate(signs)]
        error_sq = sum((1 if i in (0, n // 2) else 2) * value * value
                       for i, value in enumerate(residuals)) / (4 * n)
        radius = (radius + error_sq.sqrt().upper()).upper()
        assert radius.is_finite()
        rounded = updated

    supports = []
    for j in range(2):
        inner, outer = [0], [0]
        for i in range(1, size):
            margin = rows[j][i] - kappa * rows[1 - j][i]
            error = (kappa + 1) * row_radius
            if margin - error >= 0:
                inner.append(i)
            if not margin + error < 0:
                outer.append(i)
        supports.append((inner, outer))
    counts = [0] + [2] * (size - 2) + [1]
    overlap_trial = sum(weight * plus * minus for weight, plus, minus in zip(counts, *rows))
    trial_norms = [sum(weight * value * value for weight, value in zip(counts, row)).sqrt() for row in rows]
    overlap_error = row_radius * (sum(trial_norms) + row_radius)
    return horizon, supports, row_radius, overlap_trial - overlap_error, overlap_trial + overlap_error


def matrices(n, column, support, sigma):
    counts = [1 if i in (0, n // 2) else 2 for i in support]
    assert sum(counts) < n
    size = len(support)
    gram = arb_mat(size, size)
    leakage = arb_mat(size, size)
    for r, i in enumerate(support):
        for s in range(r + 1):
            j = support[s]
            multiplicity = counts[r] * counts[s]
            h = arb(counts[r] if r == s else 0) - arb(multiplicity) / n
            k = (column[(i - j) % n] + column[(i + j) % n]) * multiplicity / 2
            gram[r, s] = gram[s, r] = h
            leakage[r, s] = leakage[s, r] = (h - sigma * k) / 2
    return leakage, gram


def midpoint(matrix):
    return np.array([[float(value.mid()) for value in row] for row in matrix.tolist()])


def certify_pd(matrix, proposal):
    lower = cholesky(proposal, lower=True)
    inverse = np.tril(solve_triangular(lower, np.eye(lower.shape[0]), lower=True))
    witness = arb_mat(inverse.shape[0], inverse.shape[1], [
        arb(round(float(x) * MATRIX_SCALE)) / MATRIX_SCALE for x in inverse.flat
    ])
    assert all(witness[i, i] > 0 for i in range(witness.nrows()))
    congruence = witness * matrix * witness.transpose()
    for i, row in enumerate(congruence.tolist()):
        assert row[i] - sum(abs(x) for j, x in enumerate(row) if j != i) > 0


def propose_correction(leakage, gram, signed_vector):
    plus, minus = np.maximum(signed_vector, 0), np.maximum(-signed_vector, 0)
    size = np.linalg.norm(plus) * np.linalg.norm(minus)
    if size == 0:
        return np.zeros_like(leakage)
    correction = np.outer(plus, minus) + np.outer(minus, plus)

    def objective(scale):
        return -eigh(leakage - scale * correction, gram, eigvals_only=True, subset_by_index=[0, 0])[0]

    fitted = minimize_scalar(objective, bounds=(0, 2 / size), method="bounded", options={"xatol": 1e-8})
    scale = fitted.x if fitted.fun < objective(0) else 0.0
    return scale * correction


def lower_bound(leakage, gram, leakage_mid, gram_mid, correction):
    size = leakage.nrows()
    assert np.array_equal(correction, correction.T)
    values = [max(0, round(float(x) * MATRIX_SCALE)) for x in correction.flat]
    nonnegative = arb_mat(size, size, [arb(x) / MATRIX_SCALE for x in values])
    proposal = leakage_mid - np.asarray(values, dtype=float).reshape(size, size) / MATRIX_SCALE
    smallest = eigh(proposal, gram_mid, eigvals_only=True, subset_by_index=[0, 0])[0]
    integer = max(0, floor(0.9999 * smallest * RESULT_SCALE))
    if integer:
        target = arb(integer) / RESULT_SCALE
        certify_pd(leakage - nonnegative - gram * target, proposal - integer / RESULT_SCALE * gram_mid)
    return integer


def rayleigh_upper(leakage, gram, values):
    trial = arb_mat(len(values), 1, values)
    numerator = (trial.transpose() * leakage * trial)[0, 0]
    denominator = (trial.transpose() * gram * trial)[0, 0]
    assert denominator > 0
    rounded_up = (RESULT_SCALE * numerator / denominator).upper().ceil().unique_fmpz()
    return int(rounded_up)


def upper_bound(leakage, gram, leakage_mid, gram_mid, indices, signed_vector):
    def objective(x):
        left, right = leakage_mid @ x, gram_mid @ x
        denominator = x @ right
        if denominator <= 0:
            return 2.0, np.zeros_like(x)
        value = (x @ left) / denominator
        return value, 2 * (left - value * right) / denominator

    best = None
    for sign in (1, -1):
        start = np.maximum(0, sign * signed_vector[indices])
        if not np.any(start):
            continue
        start /= np.linalg.norm(start)
        trial = minimize(objective, start, jac=True, bounds=[(0, None)] * len(start),
                         method="L-BFGS-B", options={"maxiter": 250, "gtol": 1e-11, "ftol": 1e-14})
        if best is None or trial.fun < best.fun:
            best = trial
    values = [0] * leakage.nrows()
    if best is None:
        values[0] = 1
    else:
        for index, entry in zip(indices, best.x):
            values[index] = max(0, round(float(entry) * MATRIX_SCALE))
    return rayleigh_upper(leakage, gram, values)


def subgroup_witness(n, signs, inner, sigma):
    full_sign = expand(list(map(int, signs)))
    known = set(inner)
    for order in range(2, n + 1):
        if n % order == 0 and all(full_sign[j] == sigma for j in range(n // order, n, n // order)):
            if all(i in known for i in range(0, n // 2 + 1, order)):
                return order
    return 0


def check_case(field, n, signs, kappa):
    T, supports, radius, overlap_lo, overlap_hi = certified_supports(n, signs, kappa)
    overlap_scale = 10**9
    overlap_bounds = [int((T * overlap_scale * overlap_lo).lower().floor().unique_fmpz()),
                      int((T * overlap_scale * overlap_hi).upper().ceil().unique_fmpz())]
    column = [x.real for x in acb.dft(expand(list(map(int, signs))), inverse=True)]
    for sigma, (inner, outer) in zip((1, -1), supports):
        witness_order = subgroup_witness(n, signs, inner, sigma)
        if witness_order:
            signed_lo = signed_hi = nonnegative_lo = upper = 0
        else:
            leakage, gram = matrices(n, column, outer, sigma)
            leakage_mid, gram_mid = midpoint(leakage), midpoint(gram)
            _, vectors = eigh(leakage_mid, gram_mid, subset_by_index=[0, 0])
            direction = vectors[:, 0]
            signed_lo = lower_bound(leakage, gram, leakage_mid, gram_mid, np.zeros_like(leakage_mid))
            correction = propose_correction(leakage_mid, gram_mid, direction)
            nonnegative_lo = signed_lo
            if np.any(correction):
                nonnegative_lo = max(signed_lo, lower_bound(leakage, gram, leakage_mid, gram_mid, correction))
            indices = np.searchsorted(outer, inner)
            trial = [0] * len(outer)
            for index in indices:
                trial[index] = round(float(direction[index]) * MATRIX_SCALE)
            if not any(trial):
                trial[0] = 1
            signed_hi = rayleigh_upper(leakage, gram, trial)
            upper = upper_bound(leakage, gram, leakage_mid, gram_mid, indices, direction)
        assert 0 <= signed_lo <= nonnegative_lo <= upper
        assert signed_lo <= signed_hi
        bounds = [str(Decimal(integer) / RESULT_SCALE) for integer in (signed_lo, signed_hi, nonnegative_lo, upper)]
        radius_numerator = int((radius * 10**18).upper().ceil().unique_fmpz())
        print(json.dumps(dict(field=field, T=T, kappa=kappa, sign=sigma, support_size=len(outer),
                              ambiguous=len(outer) - len(inner), row_radius_upper=str(Decimal(radius_numerator) / 10**18),
                              T_overlap=[str(Decimal(bound) / overlap_scale) for bound in overlap_bounds],
                              signed_lower=bounds[0], signed_upper=bounds[1],
                              nonnegative_lower=bounds[2], nonnegative_upper=bounds[3], zero_witness_order=witness_order)),
              flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[53, 97, 401, 997, 1597])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[19, 31])
    parser.add_argument("--ratios", nargs="+", type=int, default=[2, 8])
    parser.add_argument("--precision", type=int, default=128)
    args = parser.parse_args()
    if args.precision < 64 or min(args.ratios) <= 1:
        parser.error("expected precision of at least 64 and ratios greater than one")
    ctx.prec = args.precision
    for ratio in args.ratios:
        for prime in args.primes:
            if not ORBIT["prime"](prime):
                parser.error(f"expected a prime congruent to 1 mod 4, got {prime}")
            n, signs = ORBIT["field"](prime)
            check_case(str(prime), n, signs, ratio)
        for root in args.square_roots:
            signs = square_field_sign(root)
            n = signs.size
            check_case(f"{root}^2", n, signs[: n // 2 + 1], ratio)


if __name__ == "__main__":
    main()
