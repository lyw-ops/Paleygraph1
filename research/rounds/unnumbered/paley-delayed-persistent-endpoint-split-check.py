"""Replay the persistent gain, decline and common rows of the delayed orbit."""

import argparse
import json
from math import isqrt, log, sqrt
from pathlib import Path
import runpy
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
ORBIT = runpy.run_path(str(HERE / "paley-220-pair-spread-census-orbit.py"))
from square_control import square_field_sign

total = ORBIT["total"]
sq = ORBIT["sq"]


def dot(left, right):
    return total(left * right)


def trace(n, sign, scale, a, b, width, apply_k):
    floor = np.full(len(sign), 1 / (scale*n))
    floor[0] = 1
    state = np.zeros_like(floor)
    summary = np.zeros((4, len(sign)))
    mass_square = speed_square = 0.0
    early, late = [], []
    for t in range(b):
        phi = np.sqrt(state**2 + 4*floor)
        positive, negative = (phi+state)/2, (phi-state)/2
        velocity = (apply_k(phi)-state)/2
        mass = total(negative) / sqrt(n)
        if a < t:
            summary[0] += positive
            summary[1] += negative
            summary[2] += state
            summary[3] += velocity
            mass_square += mass**2
            speed_square += sq(velocity)
        if a == t:
            original_start = state
        if a+1 == t:
            charged_start = state
        if a <= t < a+width:
            early.append((state, positive, negative, velocity, mass))
        if b-width <= t:
            late.append((state, positive, negative, velocity, mass))
        state = state+velocity
        if t+1 == a+width:
            early_end = state
    return (
        floor, original_start, charged_start, early_end, state, early, late,
        summary, mass_square, speed_square,
    )


def replay(n, sign, eta, cap_factor, height_factor, width_override):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    width = width_override or int(scale**(7/16))
    assert 1 <= width <= (b-a)//2
    m, q = b-a-1, (b-a)/sqrt(n)
    apply_k = ORBIT["kernel"](n, sign)
    floor, start, charged_start, early_end, end, early, late, summary, mass_sq, speed_sq = trace(
        n, sign, scale, a, b, width, apply_k,
    )
    credit = summary[0]
    mean_u, mean_v, mean_state, mean_velocity = summary/m
    early_neg = np.stack([row[2] for row in early])
    late_neg = np.stack([row[2] for row in late])
    early_min, early_max = early_neg.min(axis=0), early_neg.max(axis=0)
    late_min, late_max = late_neg.min(axis=0), late_neg.max(axis=0)
    gain = np.maximum(late_min-early_max, 0)
    decline = np.maximum(early_min-late_max, 0)
    common = np.minimum(early_min, late_min)
    assert not np.any((gain > 0) & (decline > 0))
    deleted = mean_u > cap_factor*scale**(-5/8)
    deleted[0] = False
    lower = max(height_factor*scale**(-17/16), np.nextafter(sqrt(floor[-1]), np.inf))
    upper = scale**(-1/4) * sqrt(log(2+scale))

    def clip(row):
        result = np.where((~deleted) & (row >= lower) & (row <= upper), row, 0)
        result[0] = 0
        return result

    gain_keep, decline_keep, common_keep = map(clip, (gain, decline, common))
    for row, negative_envelope in (
        (gain_keep, late_min), (decline_keep, early_min),
        (common_keep, np.minimum(early_min, late_min)),
    ):
        on_support = row > 0
        assert np.all(negative_envelope[on_support] >= row[on_support])
        assert np.all(negative_envelope[on_support] > np.sqrt(floor[on_support]))

    early_deviation = np.maximum.reduce([abs(row[0]-start) for row in early])
    late_deviation = np.maximum.reduce([abs(row[0]+row[3]-end) for row in late])
    late_speed = np.maximum.reduce([abs(row[3]) for row in late])
    envelope_error = early_deviation+late_deviation+late_speed+2*np.sqrt(floor)
    envelope_error[0] = 0
    tail = np.maximum(np.maximum(-end, 0)-abs(start)-credit-eta*q, 0)
    tail[0] = 0
    before_clip = np.maximum(tail-envelope_error, 0)
    assert np.all(gain[before_clip > 0] >= (before_clip+credit+eta*q)[before_clip > 0]-1e-12)
    receiver = np.where(gain_keep > 0, before_clip, 0)

    def constant(row):
        return total(row)/n

    def project_positive(row):
        return (row-constant(row)+apply_k(row))/2

    mixed = dot(gain_keep, apply_k(decline_keep))
    common_energy = sq(project_positive(common_keep))
    signed = dot(receiver, apply_k(decline_keep-gain_keep))
    mixed_residual = max_pair_change = 0.0
    signed_slack = None
    for z_s, _, v_s, _, _ in early:
        debit = receiver+credit+np.maximum(z_s, 0)+eta*q
        margin = dot(receiver, debit)
        for _, _, v_t, _, _ in late:
            drift = v_t-v_s
            assert np.all(drift[receiver > 0] >= debit[receiver > 0]-1e-12)
            raw_gain, raw_decline = np.maximum(drift, 0), np.maximum(-drift, 0)
            raw_common = np.minimum(v_s, v_t)
            raw_mixed = dot(raw_gain, apply_k(raw_decline))
            raw_prediction = (
                2*dot(project_positive(v_t-raw_common), project_positive(v_s-raw_common))
                + constant(raw_decline)*total(raw_gain)
            )
            mixed_residual = max(mixed_residual, abs(raw_mixed-raw_prediction))
            max_pair_change = max(max_pair_change, abs(raw_mixed-mixed))
            mixed_cut_bound = (
                sqrt(sq(raw_gain-gain_keep)*sq(raw_decline))
                + sqrt(sq(gain_keep)*sq(raw_decline-decline_keep))
            )
            assert abs(raw_mixed-mixed) <= mixed_cut_bound+1e-9
            drift_error = drift-(gain_keep-decline_keep)
            signed_error = dot(receiver, apply_k(drift_error)-2*project_positive(drift))
            signed_error -= total(receiver)*constant(drift)
            assert signed >= margin+signed_error-1e-9
            slack = signed-margin
            signed_slack = slack if signed_slack is None else min(signed_slack, slack)

    start_distance = sq(start-mean_state)
    end_distance = sq(early_end-mean_state)
    early_mean_u = np.mean([row[1] for row in early], axis=0)
    early_mean_v = early_neg.mean(axis=0)
    early_mean_state = np.mean([row[0] for row in early], axis=0)
    early_mean_velocity = (early_end-start)/width
    charged_displacement = end-charged_start
    rectangle_drop = (
        (start_distance-end_distance)/width
        + (sq(charged_start)-sq(end)+2*dot(early_mean_state, charged_displacement))/m
        + 2*dot(charged_displacement, early_end-start)/(m*width)
    )
    velocity_loss = speed_sq/m+np.mean([sq(row[3]) for row in early])
    velocity_loss -= 2*dot(mean_velocity, early_mean_velocity)
    mass_loss = mass_sq/m+np.mean([row[4]**2 for row in early])
    mass_loss -= 2*total(mean_v)/sqrt(n)*np.mean([row[4] for row in early])
    switching_loss = 2*(dot(mean_u, early_mean_v)+dot(mean_v, early_mean_u)-2*total(floor))
    overlap_residual = abs(rectangle_drop-velocity_loss-2*mass_loss-switching_loss)
    overlap_bulk = dot(mean_u, early_mean_v)-mean_u[0]*early_mean_v[0]
    assert 2*overlap_bulk <= rectangle_drop+4*(1-1/n)/scale+1e-9
    assert max(mixed_residual, overlap_residual) < 1e-9
    return dict(
        T=scale, block_width=width, pairs=width**2,
        deleted_bulk_sites=int(total(deleted.astype(float))),
        removed_gain_energy=sq(gain-gain_keep), removed_decline_energy=sq(decline-decline_keep),
        removed_common_energy=sq(common-common_keep), early_credit_overlap=overlap_bulk,
        original_tail_energy=sq(tail), persistent_tail_energy=sq(receiver),
        gain_energy=sq(gain_keep), decline_energy=sq(decline_keep),
        common_positive_energy=common_energy, persistent_mixed=mixed,
        max_pair_mixed_change=max_pair_change, min_signed_slack=signed_slack,
        rectangle_residual=overlap_residual, mixed_identity_residual=mixed_residual,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--cap", type=float, default=1.0)
    parser.add_argument("--height-floor", type=float, default=1.0)
    parser.add_argument("--block", type=int)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.eta, args.cap, args.height_floor) <= 0 or (args.block is not None and args.block <= 0):
        parser.error("use positive parameters")
    settings = args.eta, args.cap, args.height_floor, args.block
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        result = replay(n, sign, *settings)
        print(json.dumps(dict(order=p, **result)), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], *settings)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
