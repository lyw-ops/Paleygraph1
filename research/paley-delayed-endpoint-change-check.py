"""Replay the negative endpoint energy and the signed gain-loss splitting."""

import argparse
import json
from math import isqrt, log, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PREFIX = runpy.run_path(str(HERE / "paley-delayed-capped-credit-projection-check.py"))
ORBIT, DAMPED = PREFIX["ORBIT"], PREFIX["DAMPED"]
full = PREFIX["full"]


def replay(n, sign, eta, cap, height):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    q = (b-a) / sqrt(n)
    kernel = ORBIT["kernel"](n, sign)
    early, at_a, credit, end, late_negative, _, _ = PREFIX["trace"](
        n, sign, scale, a, b, b-1, kernel,
    )
    early, credit = full(early), full(credit)
    a_negative, b_negative = full(at_a), full(late_negative[0])
    drift = b_negative-a_negative
    gain, decline = np.maximum(drift, 0), np.maximum(-drift, 0)
    common = np.minimum(a_negative, b_negative)
    end_negative_part = np.maximum(-full(end), 0)
    tail = np.maximum(end_negative_part-abs(early)-credit-eta*q, 0)
    tail[0] = 0

    excluded = np.flatnonzero((credit > (b-a-1)*cap*scale**(-1/4)) | (np.arange(n) == 0))
    kept = np.ones(n, dtype=bool)
    kept[excluded] = False
    assert not np.any(tail[excluded])
    sign_full = full(sign)
    column = ifft(sign_full).real

    def apply_k(row):
        return ifft(sign_full*fft(row)).real

    def positive(row):
        return (row-row.mean()+apply_k(row))/2

    def negative(row):
        return (row-row.mean()-apply_k(row))/2

    def center_kept(row):
        return np.where(kept, row-row[kept].mean(), 0)

    gram = (np.eye(len(excluded))-1/n-column[(excluded[:, None]-excluded) % n])/2
    row_bound = np.max(np.sum(abs(2*gram-np.eye(len(excluded))), axis=1))
    assert row_bound < 1-64*np.finfo(float).eps, "increase the cap for the row-sum test"
    drift_negative = negative(drift)
    drift_positive = positive(drift)
    correction = np.zeros(n)
    correction[excluded] = np.linalg.solve(gram, drift_negative[excluded])
    exact = drift_negative-negative(correction)
    projected_energy = np.dot(exact, exact)
    endpoint_energy = np.dot(drift, drift)
    gram_loss = np.dot(correction, drift_negative)
    endpoint_balance = endpoint_energy-n*drift.mean()**2-np.dot(drift_positive, drift_positive)-gram_loss
    balance_residual = abs(projected_energy-endpoint_balance)
    assert balance_residual < 1e-9
    assert np.linalg.norm(negative(credit)-drift_negative) < 1e-9

    ax = center_kept(apply_k(center_kept(credit)))
    a2x = center_kept(apply_k(ax))
    two_pass = np.dot(a2x, a2x-ax)/2
    gain_plus, loss_plus = positive(gain), positive(decline)
    a_plus, b_plus, common_plus = positive(a_negative), positive(b_negative), positive(common)
    cross = np.dot(gain, apply_k(decline))
    constant_cross = gain.sum()*decline.sum()/n
    cross_from_sectors = 2*np.dot(gain_plus, loss_plus)+constant_cross
    cross_from_common = 2*np.dot(b_plus-common_plus, a_plus-common_plus)+constant_cross
    cross_residual = max(abs(cross-cross_from_sectors), abs(cross-cross_from_common))
    assert cross_residual < 1e-9

    log_scale = log(2+scale)
    ceiling = height*scale**(-1/6)*log_scale**(2/3)
    moderate = (np.maximum(a_negative, b_negative) <= ceiling) & (np.arange(n) != 0)
    low = 0.1/(scale*log_scale)
    gain_keep = np.where(moderate & (gain >= low), gain, 0)
    decline_keep = np.where(moderate & (decline >= low), decline, 0)
    cut_cross = np.dot(gain_keep, apply_k(decline_keep))
    gain_loss = np.linalg.norm(gain-gain_keep)
    decline_loss = np.linalg.norm(decline-decline_keep)
    assert abs(cross-cut_cross) <= gain_loss*np.linalg.norm(decline)+decline_loss*np.linalg.norm(gain_keep)+1e-9

    test = np.where(moderate & (drift > 0), tail, 0)
    signed_transport = np.dot(test, -apply_k(drift))
    endpoint_error = drift-np.maximum(early, 0)-(end_negative_part-abs(early))
    spectral_error = drift.mean()+2*drift_positive
    credit_margin = np.dot(test, test+credit+np.maximum(early, 0)+eta*q)
    signed_residual = abs(signed_transport-credit_margin-np.dot(test, endpoint_error-spectral_error))
    assert signed_residual < 1e-9
    return dict(
        T=scale, removed=len(excluded), row_bound=float(row_bound),
        endpoint_energy=float(endpoint_energy), projected_energy=float(projected_energy),
        two_pass=float(two_pass), gram_loss=float(gram_loss),
        gain_mass=float(gain.sum()), decline_mass=float(decline.sum()),
        early_mass_excess=float((decline.sum()-gain.sum())/sqrt(n)),
        common_positive_energy=float(np.dot(common_plus, common_plus)),
        mixed_transfer=float(cross), cut_mixed_transfer=float(cut_cross),
        original_tail_energy=float(np.dot(tail, tail)), retained_tail_energy=float(np.dot(test, test)),
        endpoint_balance_residual=float(balance_residual), mixed_identity_residual=float(cross_residual),
        signed_identity_residual=float(signed_residual),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--cap", type=float, default=1.0)
    parser.add_argument("--height", type=float, default=0.5)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.eta, args.cap, args.height) <= 0:
        parser.error("use positive thresholds")
    thresholds = (args.eta, args.cap, args.height)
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
