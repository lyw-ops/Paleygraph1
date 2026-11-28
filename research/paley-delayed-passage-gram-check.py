"""Replay the double Jacobi transport and its common translations."""

import argparse
import json
from math import isqrt, log, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
PASSAGE = runpy.run_path(str(HERE / "paley-delayed-passage-blocks-check.py"))
ORBIT, states = PASSAGE["ORBIT"], PASSAGE["states"]
select_outputs, find_visits = PASSAGE["select_outputs"], PASSAGE["find_visits"]
square_field_sign = PASSAGE["square_field_sign"]


def full(half):
    return np.r_[half, half[-2:0:-1]]


def replay(n, sign, order, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, credit, _, maximum, receiver, _, _, gain_w, decline_w = select_outputs(
        n, sign, scale, a, b, apply_half, args,
    )
    level = args.contact_fraction*maximum
    initial, final, last, first, _, _ = find_visits(n, floor, apply_half, a, r, level)
    active_rows = [(gain_w > 0) & (final-initial > level), (decline_w > 0) & (initial-final > level)]
    grid = np.array([*range(a, r, args.grid_stride), r])
    last = grid[np.searchsorted(grid, np.where(last >= a, last, a), side="left")]
    first = grid[np.searchsorted(grid, np.where(first <= r, first-1, r), side="right")-1]
    endpoints = [full(last), full(first)]
    active_rows = [full(row) for row in active_rows]
    eligible_outputs = [active_rows[0] & (endpoints[0] < r), active_rows[1] & (endpoints[1] > a)]

    def apply_k(row):
        return fft.irfft(sign*fft.rfft(row), n=n)

    def apply_q(row):
        return apply_k(row)+row.mean()

    def correlate(transformed_mask, row):
        return fft.irfft(transformed_mask*np.conj(fft.rfft(row)), n=n)

    f, credit = full(receiver), full(credit)
    ks = fft.irfft(sign, n=n)
    qs = ks+1/n
    y = apply_k(f)
    x_support = np.flatnonzero(f)
    x_check = int(x_support[0]) if len(x_support) else 0
    h_list = sorted({1, max(1, n//7), n//2})
    products = [ks*np.roll(qs, h) for h in h_list]
    products_fft = [np.conj(fft.rfft(row)) for row in products]
    terminal_residual = apply_q(credit)-credit
    prefix_residual = np.zeros(n)
    source = np.zeros(len(sign))
    translated = np.zeros((2, n))
    gram_max = np.zeros((2, len(h_list), n))
    row_max = np.zeros((2, n))
    previous = np.zeros((2, n), dtype=bool)
    mirror = np.zeros((2, len(x_support)))
    totals = np.zeros((2, 5))
    interior_norms = np.zeros(2)
    mean_bound_error = row_error = direct_error = 0.0
    index = 0
    for t, _, positive, _, _, _, _ in states(n, floor, apply_half, r):
        if t <= a:
            continue
        source += positive
        left, right = grid[index:index+2]
        if t != right:
            continue
        charged = full(source)
        residual = apply_q(charged)-charged
        for k, row in enumerate(eligible_outputs):
            endpoint = (left, right)[k]
            mask = row & ((endpoints[k] <= left) if k == 0 else (endpoints[k] >= right))
            count = int(mask.sum())
            if not count:
                continue
            cohort = row & (endpoints[k] == endpoint)
            cohort_residual = terminal_residual-prefix_residual if k == 0 else prefix_residual+residual
            totals[k, 4] += np.count_nonzero(cohort)*np.linalg.norm(cohort_residual)
            mask_fft = fft.rfft(mask)
            ext = charged*~mask
            interior_norms[k] += np.linalg.norm(charged*mask)
            totals[k, 0] += np.dot(y*mask, apply_q(ext))
            totals[k, 1] += count/n*(np.dot(f, ext)-f.sum()*ext.mean())
            col_dia = correlate(mask_fft, ks*qs)
            totals[k, 2] += np.dot(f*ext, col_dia)

            added = np.flatnonzero(mask & ~previous[k])
            removed = np.flatnonzero(previous[k] & ~mask)
            for j, x in enumerate(x_support):
                if len(added):
                    mirror[k, j] += np.dot(ks[(added-x) % n], qs[(added+x) % n])
                if len(removed):
                    mirror[k, j] -= np.dot(ks[(removed-x) % n], qs[(removed+x) % n])
            dual = (-x_support) % n
            totals[k, 3] += np.dot(f[x_support]*ext[dual]*(x_support != dual), mirror[k])
            previous[k] = mask

            for j, h in enumerate(h_list):
                values = fft.irfft(mask_fft*products_fft[j], n=n)
                mean = -count/n**2
                mean_bound_error = max(mean_bound_error, abs(values.mean()-mean))
                direct = np.dot(mask, np.roll(products[j], x_check))
                direct_error = max(direct_error, abs(values[x_check]-direct))
                gram_max[k, j] = np.maximum(gram_max[k, j], abs(values-mean))

            restricted = mask*np.roll(ks, x_check)
            gram_row = apply_q(restricted)
            row_error = max(row_error, abs(np.dot(gram_row, gram_row)-np.dot(restricted, restricted)))
            mean_row = np.full(n, -count/n**2)
            mean_row[x_check] += count/n
            row_max[k] = np.maximum(row_max[k], abs(gram_row-mean_row))
            translated[k] += correlate(mask_fft, y*residual)
        prefix_residual += residual
        index += 1
        source.fill(0)

    assert max(mean_bound_error, row_error, direct_error) < 1e-10
    assert np.linalg.norm(prefix_residual-terminal_residual) < 1e-9
    reports = []
    entry_constant = np.max(abs(ks))*np.max(abs(qs))
    for k, mask in enumerate(eligible_outputs):
        size = int(mask.sum())
        transfer, mean, diagonal, mirror_diagonal, endpoint_sum = totals[k]
        bound = entry_constant*size*np.dot(f, credit)
        assert max(abs(diagonal), abs(mirror_diagonal)) <= bound+1e-9
        mean_abs = np.mean(abs(translated[k]))
        averaging_bound = np.linalg.norm(y)*endpoint_sum/n
        assert mean_abs <= averaging_bound+1e-9
        assert abs(translated[k, 0]-transfer) <= 2*np.linalg.norm(y)*interior_norms[k]+1e-9
        l2_scale = (sqrt(size)*log(2+size)+size*order**(-1/4))/n
        rms = np.sqrt(np.mean(gram_max[k]**2, axis=1))
        reports.append(dict(
            sign=("growth", "decline")[k], sites=size, transfer=transfer, translation_mean=mean,
            diagonal=diagonal, reflected_diagonal=mirror_diagonal, arithmetic_rms=rms.tolist(),
            rms_over_scale=(rms/l2_scale).tolist() if size else [0]*len(h_list),
            row_maximum_square=float(np.dot(row_max[k], row_max[k])),
            translated_actual=float(translated[k, 0]), translated_mean_absolute=float(mean_abs),
            translated_averaging_bound=averaging_bound,
        ))
    return dict(
        T=scale, relative_shifts=h_list, coefficient_mean_residual=mean_bound_error,
        row_norm_residual=row_error, coefficient_replay_residual=direct_error, signs=reports,
    )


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
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.comparability <= 1 or not 0 < args.contact_fraction < 1 or args.level < 0:
        parser.error("use fractions for comparability and contact and a nonnegative receiver level")
    if min(args.eta, args.credit_cap, args.relative_credit, args.band_factor, args.block, args.grid_stride) <= 0:
        parser.error("use positive grid and cutoff parameters")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, p, args))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            order = root**2
            result = replay(n, orientation*sign[:n//2+1], order, args)
            print(json.dumps(dict(order=order, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
