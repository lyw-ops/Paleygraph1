"""Replay same-window averages, convex growth, and their switching debit."""

import argparse
from collections import deque
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


GROWTH = runpy.run_path(str(Path(__file__).with_name("paley-delayed-passage-receiver-growth-check.py")))
ORBIT, states, dot, total = (GROWTH[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs, credit_pieces = GROWTH["select_outputs"], GROWTH["credit_pieces"]


def replay_pair(n, scale, a, r, u, v, endpoint, floor, credit, receiver, apply_k, flatness, args):
    left, right = endpoint[u], endpoint[v]
    q = (r+1-a)/sqrt(n)
    receiver = np.where((right > left) & (receiver >= args.receiver_factor*q), receiver, 0)
    pieces = credit_pieces(receiver, credit, args.pieces)
    lag = min(v-u, max(1, int(args.lag_factor*sqrt(scale))))
    if not pieces:
        return dict(times=[u, v], lag=lag, pieces=0, growth=0.0)

    theta = args.theta
    height = args.height_factor*q
    spatial_masks = []
    for positions in pieces:
        mask = np.zeros(len(floor), dtype=bool)
        mask[positions] = True
        spatial_masks.append(mask)
    bulk_floor = floor.copy()
    bulk_floor[0] = 0
    floor_mass = total(bulk_floor)
    buffer = deque(maxlen=lag+1)
    positive_sum = np.zeros_like(floor)
    negative_sum = np.zeros_like(floor)
    switching = convex_excess = overlap = big_overlap = removed = 0.0
    sector_error = cap_floor = root_charge = credit_motion = absolute_credit_motion = 0.0
    motion = np.zeros(len(pieces))
    full_flux = np.zeros_like(motion)
    fixed_flux = np.zeros_like(motion)
    retained = np.zeros_like(motion)
    penalized = np.zeros_like(motion)

    for t, state, positive, negative, _, plus, _ in states(n, floor, apply_k, v):
        if t < u:
            continue
        if t == u:
            boundary_credit = dot(receiver, positive)
        if t == u+1:
            lag_start = state
        if u+1 < t <= u+lag:
            j = t-u-1
            switching += 2*(lag-j)*dot(state-lag_start, state-lag_start)/lag**2
        buffer.append((positive, negative, plus))
        positive_sum += positive
        negative_sum += negative
        if t >= u+lag:
            old_positive, old_negative, old_plus = buffer[0]
            positive_sum -= old_positive
            negative_sum -= old_negative
        if t < u+lag-1:
            continue

        mean_positive, mean_negative = positive_sum/lag, negative_sum/lag
        probe_height = np.maximum(mean_negative-mean_positive, 0) if args.state_probe else mean_negative
        ratio = np.divide(probe_height, receiver, out=np.zeros_like(receiver), where=receiver > 0)
        ramp = np.clip(ratio-theta, 0, theta)
        potential = dot(receiver**2, ramp**2/(2*theta) + np.maximum(ratio-2*theta, 0))
        if t == u+lag-1:
            initial_potential = last_potential = potential
            continue
        probe = receiver*ramp/theta
        change = (negative-old_negative)/lag
        raw = dot(probe, change)
        credit_change = dot(probe, (positive-old_positive)/lag) if args.state_probe else 0.0
        credit_motion += credit_change
        absolute_credit_motion += abs(credit_change)
        step_excess = raw-credit_change-(potential-last_potential)
        assert step_excess >= -1e-10
        convex_excess += step_excess
        last_potential = potential
        image = apply_k(mean_positive)
        minus = (mean_positive-total(mean_positive)/n-image)/2
        projected_change = minus + (plus-old_plus)/lag + total(change)/n
        error = np.max(abs(projected_change-change))
        assert error < 1e-9
        sector_error = max(sector_error, error)

        high = mean_negative > height
        high[0] = False
        overlap += dot(mean_positive, mean_negative) - mean_positive[0]*mean_negative[0]
        big_overlap += dot(mean_positive*high, mean_negative)
        cap_floor += total(floor*high)
        removed += total(mean_positive*high)
        root_charge += mean_positive[0]

        source = mean_positive.copy()
        source[0] = 0
        for j, mask in enumerate(spatial_masks):
            weight = probe*mask
            spatial_source = source*~mask
            x = dot(weight, change)
            y = -dot(weight, apply_k(spatial_source*~high))/2
            motion[j] += x
            full_flux[j] -= dot(weight, image)/2
            fixed_flux[j] -= dot(weight, apply_k(spatial_source))/2
            retained[j] += y
            penalized[j] += x-2*abs(x-y)

    windows = v-u-lag+1
    assert 2*overlap <= switching+4*windows*floor_mass+1e-9
    assert 2*big_overlap <= switching+4*cap_floor+1e-9
    assert height*removed <= big_overlap+1e-9
    assert abs(motion.sum()-(last_potential-initial_potential)-convex_excess-credit_motion) < 1e-9
    assert lag*absolute_credit_motion <= 2*dot(receiver, credit)+boundary_credit+1e-9
    spatial_budget = sum(total(receiver*mask)*(root_charge+total(credit*mask)) for mask in spatial_masks)
    assert np.abs(full_flux-fixed_flux).sum() <= flatness*spatial_budget/2+1e-9
    assert np.abs(fixed_flux-retained).sum() <= flatness*total(receiver)*removed/2+1e-9
    return dict(
        times=[u, v], lag=lag, pieces=len(pieces), growth=dot(receiver, right-left),
        potential_change=last_potential-initial_potential, convex_excess=convex_excess,
        sector_error=sector_error, bulk_overlap=overlap, switching_bound=switching,
        removed_mass=removed, retained_flux=float(retained.sum()), best_penalized=float(penalized.max()),
        absolute_credit_motion=absolute_credit_motion,
    )


def replay(order, args):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_k = ORBIT["kernel"](n, multipliers)
    flatness = np.max(abs(fft.irfft(multipliers, n=n)))
    floor, _, credit, _, _, receiver, _, _, _, _ = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    distance = min(ceil(args.distance_factor*sqrt(scale)), (r-a)//2)
    pairs = ((a, a+distance), (r-distance, r))
    times = {t for pair in pairs for t in pair}
    endpoint = {t: negative for t, _, _, negative, _, _, _ in states(n, floor, apply_k, r) if t in times}
    return dict(order=order, T=scale, reports=[
        replay_pair(n, scale, a, r, u, v, endpoint, floor, credit, receiver, apply_k, flatness, args)
        for u, v in pairs
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--distance-factor", type=float, default=2.0)
    parser.add_argument("--lag-factor", type=float, default=0.55)
    parser.add_argument("--height-factor", type=float, default=0.025)
    parser.add_argument("--receiver-factor", type=float, default=0.002)
    parser.add_argument("--theta", type=float, default=0.1)
    parser.add_argument("--pieces", type=int, default=3)
    parser.add_argument("--state-probe", action="store_true")
    args = parser.parse_args()
    if min(args.pieces, args.theta, args.distance_factor, args.lag_factor, args.height_factor) <= 0:
        parser.error("use positive lag, height, probe, and partition parameters")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
