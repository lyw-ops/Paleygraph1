"""Replay Schur kernel moments and the opposite-occupation source deletion."""

import argparse
from itertools import combinations_with_replacement
import json
from math import comb, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PERSISTENT = runpy.run_path(str(HERE / "paley-delayed-persistent-affine-output-check.py"))
ORBIT, DAMPED = PERSISTENT["ORBIT"], PERSISTENT["DAMPED"]
full = PERSISTENT["full"]
sq, total = ORBIT["sq"], ORBIT["total"]


def moment_replay(n, column, kept, excluded, gram, reflected):
    positions = np.flatnonzero(kept)
    sample = positions[np.unique(np.linspace(0, len(positions)-1, 4, dtype=int))]
    output_sample = positions[np.unique(np.linspace(0, len(positions)-1, 13, dtype=int))]
    indices = np.arange(n)
    original_columns = sqrt(n) * column[(indices[:, None]-sample) % n]
    corrected_columns = []
    column_residual = 0.0
    for i in sample:
        basis = np.zeros(n)
        basis[i] = 1
        new_column = sqrt(n) * reflected(basis)
        corrected_columns.append(new_column[kept])
        coefficients = np.linalg.solve(gram, -(1/n+column[(excluded-i) % n])/2)
        predicted = sqrt(n) * (
            column[(output_sample-i) % n]
            - column[(output_sample[:, None]-excluded) % n] @ coefficients
            + 1/n - 1/len(positions) - coefficients.sum()/n
        )
        column_residual = max(column_residual, np.max(abs(new_column[output_sample]-predicted)))
    assert column_residual < 1e-9

    old_error = new_error = moment_shift = 0.0
    for degree in range(1, 5):
        for pattern in combinations_with_replacement(range(len(sample)), degree):
            counts = np.bincount(pattern)
            independent = 1.0
            for count in counts:
                independent *= 0 if count % 2 else comb(count, count//2) * ((2*n+1)/(4*n))**(count//2)
            old = np.prod(original_columns[:, pattern], axis=1).mean()
            new = np.prod([corrected_columns[i] for i in pattern], axis=0).mean()
            old_error = max(old_error, abs(old-independent))
            new_error = max(new_error, abs(new-independent))
            moment_shift = max(moment_shift, abs(old-new))
    return dict(
        column_residual=float(column_residual), moment_shift=float(moment_shift),
        moment_shift_per_deleted_fraction=float(n*moment_shift/len(excluded)),
        original_moment_error=float(old_error), corrected_moment_error=float(new_error),
    )


def replay(n, sign, eta, cap, opposite, dominance):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    m = b-a-1
    q = (b-a) / sqrt(n)
    kernel = ORBIT["kernel"](n, sign)
    (early, start, credit, mean_state, mean_phi, energy, mass_square,
     late_states, _, _, _) = PERSISTENT["trace"](n, sign, a, b, b-1, scale, kernel)
    end = late_states[-1]
    displacement = (end-start)/m
    boundary = 2*(sq(start)-sq(end))/m + 2*(sq(mean_state+displacement)-sq(mean_state))
    switching = sq(mean_phi)-sq(mean_state)-4*(1+(1-1/n)/scale)
    velocity_loss = 2*(energy/m-sq(displacement))
    mass_loss = 4*(mass_square/m-(total(mean_phi)/(2*sqrt(n)))**2)
    rectangle_residual = abs(boundary-switching-velocity_loss-mass_loss)
    assert rectangle_residual < 1e-9

    credit = full(credit)
    mean_positive = credit / m
    mean_negative = full((mean_phi-mean_state)/2)
    excluded = np.flatnonzero((mean_positive > cap/sqrt(scale)) | (np.arange(n) == 0))
    kept = np.ones(n, dtype=bool)
    kept[excluded] = False
    early_positive = np.maximum(full(early), 0)
    original_tail = np.maximum(np.maximum(-full(end), 0)-abs(full(early))-credit-eta*q, 0)
    original_tail[0] = 0
    assert not np.any(original_tail[excluded])
    capped_credit = np.where(kept, credit, 0)
    sign_full = full(sign)
    column = ifft(sign_full).real
    gram = (np.eye(len(excluded)) - 1/n - column[(excluded[:, None]-excluded) % n]) / 2
    row_bound = np.max(np.sum(abs(2*gram-np.eye(len(excluded))), axis=1))
    assert row_bound < 1-64*np.finfo(float).eps, "increase the cap for the row-sum test"

    def apply_k(row):
        return ifft(sign_full * fft(row)).real

    def reflected(row):
        k_row = apply_k(row)
        correction = np.zeros(n)
        correction[excluded] = np.linalg.solve(gram, -(row.mean()+k_row[excluded])/2)
        return np.where(kept, k_row-apply_k(correction)-correction.mean()+row.mean()-row[kept].mean(), 0)

    h, kappa = opposite*q, dominance*scale
    high_opposite = kept & (mean_negative > h)
    much_larger_opposite = kept & ~high_opposite & (mean_negative > kappa*mean_positive)
    removed_high = np.where(high_opposite, credit, 0)
    removed_ratio = np.where(much_larger_opposite, credit, 0)
    overlap = np.dot(capped_credit, mean_negative)
    assert 2*overlap/m <= switching+4/scale+1e-9
    assert removed_high.sum()*h <= overlap+1e-9
    assert np.dot(removed_ratio, removed_ratio)*kappa <= m*overlap+1e-9
    baseline = -(capped_credit+capped_credit[kept].mean())/2-early_positive-eta*q
    before = np.where(kept, np.maximum(baseline-reflected(capped_credit)/2, 0), 0)
    after = np.where(kept, np.maximum(
        baseline-reflected(capped_credit-removed_high-removed_ratio)/2, 0,
    ), 0)
    union_size = np.count_nonzero((before > 0) | (after > 0))
    tail_difference = np.linalg.norm(before-after)
    error_bound = (np.max(abs(reflected(removed_high))) * sqrt(union_size)
                   + np.linalg.norm(removed_ratio))/2
    assert tail_difference <= error_bound+1e-9
    return dict(
        T=scale, excluded=len(excluded), row_bound=float(row_bound),
        rectangle_residual=float(rectangle_residual), removed_high=int(high_opposite.sum()),
        removed_ratio=int(much_larger_opposite.sum()), removed_high_mass=float(removed_high.sum()),
        original_tail_energy=float(np.dot(original_tail, original_tail)),
        before_energy=float(np.dot(before, before)), after_energy=float(np.dot(after, after)),
        tail_difference=float(tail_difference), error_bound=float(error_bound),
        **moment_replay(n, column, kept, excluded, gram, reflected),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--cap", type=float, default=1.0)
    parser.add_argument("--opposite", type=float, default=0.05)
    parser.add_argument("--dominance", type=float, default=1.0)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.eta, args.cap, args.opposite, args.dominance) <= 0:
        parser.error("use positive thresholds")
    thresholds = (args.eta, args.cap, args.opposite, args.dominance)
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, *thresholds))), flush=True)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], *thresholds)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
