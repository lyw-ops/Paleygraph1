"""Replay the exterior flux using only bulk negative-activation displacements."""

import argparse
import json
from math import isqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
GRAM = runpy.run_path(str(HERE / "paley-delayed-passage-gram-check.py"))
ORBIT, states, full = (GRAM[name] for name in ("ORBIT", "states", "full"))
select_outputs, find_visits = GRAM["select_outputs"], GRAM["find_visits"]
square_field_sign = GRAM["square_field_sign"]


def replay(n, sign, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, maximum, receiver, _, _, gain, decline = select_outputs(
        n, sign, scale, a, b, apply_half, args,
    )
    level = args.contact_fraction*maximum
    initial, final, last, first, _, _ = find_visits(n, floor, apply_half, a, r, level)
    grid = np.array([*range(a, r, args.grid_stride), r])
    last = np.where(last >= a, last, a)
    first = np.where(first <= r, first-1, r)
    cutoffs = np.stack([
        full(grid[np.searchsorted(grid, last, side="left")]),
        full(grid[np.searchsorted(grid, first, side="right")-1]),
    ])
    eligible = np.stack([
        full((gain > 0) & (final-initial > level)) & (cutoffs[0] < r),
        full((decline > 0) & (initial-final > level)) & (cutoffs[1] > a),
    ])

    def apply_k(row):
        return fft.irfft(sign*fft.rfft(row), n=n)

    f = full(receiver)
    y = apply_k(f)
    initial, final = full(initial), full(final)
    k = fft.irfft(sign, n=n)
    shifts = sorted({0, 1, n-1, n//2})
    product_spectra = [np.conj(fft.rfft(k*np.roll(k, h))) for h in shifts]
    shift_relation_weight = np.linalg.norm(np.sum([np.roll(f, h) for h in shifts], axis=0))
    offset_sum = np.zeros((2, len(shifts)))
    offset_telescope = np.zeros_like(offset_sum)
    areas = np.zeros((2, 7))
    marked_motion = np.zeros(2)
    mean_telescope = np.zeros((2, n))
    sample_x = int(np.argmax(f))
    sample_column = np.roll(k, sample_x)
    sample_maximum = np.zeros((2, n))
    sample_terms = np.zeros((2, n))
    endpoint_maximum = initial.copy()
    cohort_norm_sum = np.zeros(2)
    interiors = np.zeros(2)
    source = np.zeros(len(sign))
    previous_v = initial
    block = 0
    sector_residual = 0.0
    for t, _, positive, negative, _, _, _ in states(n, floor, apply_half, r):
        if t <= a:
            continue
        source += positive
        next_v = full(negative)
        endpoint_maximum = np.maximum(endpoint_maximum, next_v)
        left, right = grid[block:block+2]
        if t != right:
            continue
        delta = next_v-previous_v
        bulk_delta = delta.copy()
        bulk_delta[0] = 0
        charged = full(source)
        q_charge = apply_k(charged)+charged.mean()
        k_delta = apply_k(delta)
        q_delta = k_delta+delta.mean()
        k_bulk = k_delta-delta[0]*k
        sector_residual = max(
            sector_residual, float(np.linalg.norm(q_charge-charged-q_delta+delta)),
        )
        for side, active in enumerate(eligible):
            mask = active & ((cutoffs[side] <= left) if side == 0 else (cutoffs[side] >= right))
            if not np.any(mask):
                continue
            weight = y*mask
            inside = charged*mask
            exterior = charged-inside
            interiors[side] += np.linalg.norm(inside)
            areas[side] += (
                np.dot(weight, apply_k(exterior)+exterior.mean()),
                np.dot(weight, q_charge-charged),
                np.dot(weight, q_delta),
                np.dot(weight, (delta+q_delta)/2),
                np.dot(weight, k_bulk),
                np.dot(weight, q_delta-k_delta),
                np.dot(weight, k_delta-k_bulk),
            )
            count = np.count_nonzero(mask)
            mean_telescope[side] += count/n*bulk_delta
            mask_fft = fft.rfft(mask)
            for j, h in enumerate(shifts):
                row = fft.irfft(mask_fft*product_spectra[j], n=n)
                offset_sum[side, j] += np.dot(f*np.roll(bulk_delta, -h), row)
            cohort = active & (cutoffs[side] == (left if side == 0 else right))
            if np.any(cohort):
                endpoint = (final-previous_v if side == 0 else next_v-initial).copy()
                marked_motion[side] += np.dot(y*cohort, k)*endpoint[0]
                endpoint[0] = 0
                cohort_norm_sum[side] += np.count_nonzero(cohort)*np.linalg.norm(endpoint)
                cohort_fft = fft.rfft(cohort)
                for j, h in enumerate(shifts):
                    row = fft.irfft(cohort_fft*product_spectra[j], n=n)
                    offset_telescope[side, j] += np.dot(f*np.roll(endpoint, -h), row)

            gram_row = apply_k(mask*sample_column)
            centered_row = gram_row+count/n**2
            centered_row[sample_x] -= count/n
            sample_maximum[side] = np.maximum(sample_maximum[side], abs(centered_row))
            sample_terms[side] += f[sample_x]*centered_row*bulk_delta
        previous_v = next_v
        source.fill(0)
        block += 1

    assert sector_residual < 1e-8
    reports = []
    entry_square = np.max(abs(k))**2
    for side, active in enumerate(eligible):
        transfer, residual, q_motion, forbidden, bulk_motion, constant, mark = areas[side]
        identity_error = abs(residual-2*q_motion+2*forbidden)
        offset_error = float(np.max(abs(offset_sum[side]-offset_telescope[side])))
        assert max(identity_error, offset_error, abs(mark-marked_motion[side])) < 1e-8
        assert abs(transfer-residual) <= 2*np.linalg.norm(y)*interiors[side]+1e-9
        assert abs(q_motion-bulk_motion-constant-mark) < 1e-8
        assert np.max(abs(offset_sum[side])) <= entry_square*np.linalg.norm(f)*cohort_norm_sum[side]+1e-9
        assert abs(offset_sum[side].sum()) <= entry_square*shift_relation_weight*cohort_norm_sum[side]+1e-9
        sites = int(np.count_nonzero(active))
        center_mean = np.dot(f, mean_telescope[side]-mean_telescope[side].mean())
        large = sample_maximum[side] > args.coefficient_factor*sites/n
        low = endpoint_maximum <= args.source_threshold/scale
        slice_pairing = sample_terms[side, large & low].sum()
        slice_bound = (entry_square+1/n)*sites*f[sample_x]*endpoint_maximum[large & low].sum()
        assert abs(slice_pairing) <= slice_bound+1e-9
        reports.append(dict(
            sign=("growth", "decline")[side], sites=sites, exterior_flux=transfer,
            projected_residual=residual, twice_bulk_motion=2*bulk_motion,
            endpoint_correction=forbidden, constant_source=constant, marked_source=mark,
            common_translation_mean=center_mean, offset_terms=offset_sum[side].tolist(),
            sample_large_low_pairs=int(np.count_nonzero(large & low)),
            sample_large_low_pairing=float(slice_pairing), identity_residual=identity_error,
            offset_residual=offset_error,
        ))
    return dict(T=scale, shifts=shifts, sector_residual=sector_residual, signs=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--contact-fraction", type=float, default=0.2)
    parser.add_argument("--grid-stride", type=int, default=7)
    parser.add_argument("--coefficient-factor", type=float, default=0.1)
    parser.add_argument("--source-threshold", type=float, default=0.2)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.comparability <= 1 or not 0 < args.contact_fraction < 1 or args.level < 0:
        parser.error("use fractions for comparability and contact and a nonnegative receiver level")
    if min(args.eta, args.credit_cap, args.relative_credit, args.band_factor, args.block,
           args.grid_stride, args.coefficient_factor, args.source_threshold) <= 0:
        parser.error("use positive grid and cutoff parameters")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], args)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
