"""Replay the static endpoint reduction on the delayed positive-floor orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
GRAM = runpy.run_path(str(HERE / "paley-delayed-passage-gram-check.py"))
ORBIT, states, full = (GRAM[name] for name in ("ORBIT", "states", "full"))
select_outputs, find_visits = GRAM["select_outputs"], GRAM["find_visits"]
square_field_sign = GRAM["square_field_sign"]


def audit_coefficients(f, v, mask, column, apply_k, cutoff, row_limit):
    n = len(f)
    density = mask.mean()
    rows = np.flatnonzero(f)
    if len(rows) > row_limit:
        rows = rows[np.linspace(0, len(rows)-1, row_limit, dtype=int)]
    sampled_f = np.zeros_like(f)
    sampled_f[rows] = f[rows]
    static = np.dot(apply_k(sampled_f)*mask, apply_k(v))
    mean = density*(np.dot(sampled_f, v)-sampled_f.sum()*v.mean())
    diagonal = small = large = absolute_large = 0.0
    large_entries = 0
    if density:
        for x in rows:
            centered = apply_k(mask*np.roll(column, x))+density/n
            diagonal += f[x]*(centered[x]-density)*v[x]
            centered[x] = 0
            exceptional = abs(centered) > cutoff
            large_entries += np.count_nonzero(exceptional)
            small += f[x]*np.dot(centered[~exceptional], v[~exceptional])
            large += f[x]*np.dot(centered[exceptional], v[exceptional])
            absolute_large += f[x]*np.dot(abs(centered[exceptional]), v[exceptional])
    residual = abs(static-mean-diagonal-small-large)
    assert residual < 1e-9
    assert abs(large) <= absolute_large+1e-12
    return dict(
        sampled_rows=len(rows), cutoff=cutoff, large_entries=int(large_entries),
        mean=mean, diagonal=diagonal, small=small, large=large,
        absolute_large=absolute_large, coefficient_residual=residual,
    )


def replay(n, sign, order, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, credit, _, maximum, receiver, gain, decline, _, _ = select_outputs(
        n, sign, scale, a, b, apply_half, args,
    )
    receiver_cap = args.receiver_cap*scale**(-1/4)
    f = full(np.where(receiver <= receiver_cap, receiver, 0))
    removed = full(np.where(receiver > receiver_cap, receiver, 0))

    def apply_k(row):
        return fft.irfft(sign*fft.rfft(row), n=n)

    y = apply_k(f)
    amplitude = abs(y[:len(sign)])
    height = args.band_factor*(f.sum()/scale)**2*(b-a)/sqrt(n)
    band = ((maximum <= height) & (amplitude <= height) & (amplitude >= 0.001/scale)
            & (credit <= args.relative_credit*sqrt(scale)*maximum)
            & (amplitude >= args.comparability*maximum))
    level = args.contact_fraction*maximum
    initial, final, last, first, speed_max, _ = find_visits(n, floor, apply_half, a, r, level)
    has_grown = band & (y[:len(sign)] < 0) & (gain >= args.comparability*amplitude)
    has_declined = band & (y[:len(sign)] > 0) & (decline >= args.comparability*amplitude)
    grid = np.array([*range(a, r, args.grid_stride), r])
    seen = np.stack([full(last >= a), full(first <= r)])
    chosen = np.stack([
        full(grid[np.searchsorted(grid, np.where(last >= a, last, a), side="left")]),
        full(grid[np.searchsorted(grid, np.where(first <= r, first-1, r), side="right")-1]),
    ])
    eligible = np.stack([
        full(has_grown & (final-initial > level)) & (chosen[0] < r),
        full(has_declined & (initial-final > level)) & (chosen[1] > a),
    ])
    missed = eligible & ~seen
    visited = eligible & seen
    column = fft.irfft(sign, n=n)
    block_pairing = np.zeros(2)
    visit_pairing = np.zeros(2)
    visit_norm_squared = np.zeros(2)
    visit_bound_squared = np.zeros(2)
    previous_time = a
    grid_times = set(grid)
    for t, _, _, negative, _, velocity_plus, _ in states(n, floor, apply_half, r):
        if t not in grid_times:
            continue
        v_full = full(negative)
        v = v_full.copy()
        v[0] = 0
        kv = apply_k(v)
        pointwise_bound = v_full+2*abs(full(velocity_plus))+abs(v_full.mean())+v_full[0]*abs(column)
        assert np.all(abs(kv) <= pointwise_bound+1e-10)
        for k, cohort in enumerate(visited & (chosen == t)):
            visit_pairing[k] += np.dot(y[cohort], kv[cohort])
            visit_norm_squared[k] += np.dot(v_full[cohort], v_full[cohort])
            visit_bound_squared[k] += np.dot(pointwise_bound[cohort], pointwise_bound[cohort])
        if t == a:
            early_v, early_kv = v, kv
        else:
            active = eligible & np.stack([chosen[0] <= previous_time, chosen[1] >= t])
            for k, mask in enumerate(active):
                block_pairing[k] += np.dot(y[mask], (kv-previous_kv)[mask])
        previous_kv = kv
        previous_time = t

    reports = []
    rounded_activation_bound = full(level+(args.grid_stride+1)*speed_max)
    for k, polarity in enumerate(("growth", "decline")):
        late_mask = eligible[k] if k == 0 else missed[k]
        early_mask = missed[k] if k == 0 else eligible[k]
        late = np.dot(y[late_mask], kv[late_mask])
        early = np.dot(y[early_mask], early_kv[early_mask])
        correction = (-1 if k == 0 else 1)*visit_pairing[k]
        residual = abs(block_pairing[k]-late+early-correction)
        assert residual < 1e-9
        activation_norm = sqrt(visit_norm_squared[k])
        assert activation_norm <= np.linalg.norm(rounded_activation_bound[visited[k]])+1e-9
        visit_bound = np.linalg.norm(y[visited[k]])*sqrt(visit_bound_squared[k])
        assert abs(correction) <= visit_bound+1e-9
        cutoff = args.coefficient_factor*sqrt(eligible[k].mean())*order**(-1/4)
        reports.append(dict(
            sign=polarity, sites=int(eligible[k].sum()), visited=int(visited[k].sum()),
            block_pairing=block_pairing[k], late=late, early=early, visit_correction=correction,
            visit_activation_norm=activation_norm, visit_bound=visit_bound,
            telescope_residual=residual,
            early_coefficients=audit_coefficients(f, early_v, early_mask, column, apply_k, cutoff, args.receiver_rows),
            late_coefficients=audit_coefficients(f, v, late_mask, column, apply_k, cutoff, args.receiver_rows),
        ))
    return dict(
        T=scale, receiver_sites=int(np.count_nonzero(f)), removed_energy=np.dot(removed, removed), signs=reports,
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
    parser.add_argument("--coefficient-factor", type=float, default=0.04)
    parser.add_argument("--receiver-cap", type=float, default=6.0)
    parser.add_argument("--receiver-rows", type=int, default=24)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.comparability <= 1 or not 0 < args.contact_fraction < 1 or args.level < 0:
        parser.error("use fractions for comparability and contact and a nonnegative receiver level")
    if min(args.eta, args.credit_cap, args.relative_credit, args.band_factor, args.block, args.grid_stride,
           args.coefficient_factor, args.receiver_cap, args.receiver_rows) <= 0:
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
