"""Replay positive smoothing and the signed temporal band on the credited receiver."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


GROWTH = runpy.run_path(str(Path(__file__).with_name("paley-delayed-passage-receiver-growth-check.py")))
ORBIT, states, dot, total = (GROWTH[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs, credit_pieces = GROWTH["select_outputs"], GROWTH["credit_pieces"]
geometric_power = GROWTH["TEMPORAL"]["geometric_power"]


def prepare_rows(n, scale, a, r, period, smooth, low, times, floor, apply_k):
    offset = 5*scale-a
    coordinates = offset+times
    shape = (len(times), len(floor))
    pos = np.zeros(shape)
    neg_charged = np.zeros(shape)
    low_pos = np.zeros(shape)
    remainder = np.zeros(shape)
    endpoints = {}
    lag_weights = fft.irfft(abs(fft.rfft(smooth))**2, n=period)
    switching = 0.0
    for t, state, positive, negative, _, plus, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        if t in times:
            endpoints[t] = negative
        g = total(negative)
        if t == a:
            v_start = negative
        else:
            if t == a+1:
                lag_start = state
            delta = state-lag_start
            switching += 2*lag_weights[t-a-1]*dot(delta, delta)
            distance = (coordinates-(offset+t)) % period
            weights = smooth[distance, None]
            pos += weights*positive
            neg_charged += weights*negative
            low_pos += low[distance, None]*positive
            remainder += weights*(plus-prior_plus+(g-prior_g)/n)
        prior_plus, prior_g = plus, g

    left = smooth[(coordinates[:, None] - np.arange(offset+a+1)) % period].sum(axis=1)
    right = smooth[(coordinates[:, None] - np.arange(offset+r+1, period)) % period].sum(axis=1)
    neg = neg_charged + left[:, None]*v_start + right[:, None]*negative
    remainder += smooth[coordinates, None]*(v_start-negative)
    return pos, neg, neg_charged, low_pos, remainder, endpoints, switching


def pair_report(u, v, n, a, r, times, floor, credit, receiver, apply_k, flatness, rows, args):
    pos, neg, neg_charged, low_pos, remainder, endpoints, switching = rows
    q = (r+1-a)/sqrt(n)
    f = np.where((endpoints[v] > endpoints[u]) & (receiver >= args.receiver_factor*q), receiver, 0)
    pieces = credit_pieces(f, credit, args.pieces)
    if not pieces:
        return dict(times=[u, v], pieces=0, growth=0.0)
    masks = np.zeros((len(pieces), len(f)), dtype=bool)
    for mask, locations in zip(masks, pieces):
        mask[locations] = True
    theta, height = args.theta, args.height_factor*q
    motion = np.zeros(len(pieces))
    positive_flux = np.zeros_like(motion)
    band_flux = np.zeros_like(motion)
    joint_margin = np.zeros_like(motion)
    sector_error = convex_excess = overlap = high_overlap = high_floor = removed = 0.0
    cutoff_cost = low_cost = 0.0
    left_row = int(np.searchsorted(times, u))
    right_row = int(np.searchsorted(times, v))
    for j in range(left_row, right_row+1):
        ratio = np.divide(neg[j], f, out=np.zeros_like(f), where=f > 0)
        ramp = np.clip(ratio-theta, 0, theta)
        potential = dot(f*f, ramp*ramp/(2*theta) + np.maximum(ratio-2*theta, 0))
        if j == left_row:
            first_potential = last_potential = potential
            continue

        w = f*ramp/theta
        difference = neg[j]-neg[j-1]
        step_excess = dot(w, difference)-(potential-last_potential)
        assert step_excess >= -1e-9
        convex_excess += step_excess
        last_potential = potential
        projected = (pos[j]-total(pos[j])/n-apply_k(pos[j]))/2
        sector_error = max(sector_error, np.max(abs(difference-projected-remainder[j])))
        high = neg_charged[j] > height
        high[0] = False
        overlap += dot(pos[j], neg_charged[j])-pos[j, 0]*neg_charged[j, 0]
        high_overlap += dot(pos[j]*high, neg_charged[j])
        high_floor += total(floor*high)
        removed += total(pos[j]*high)
        positive = pos[j].copy()
        low = low_pos[j].copy()
        positive[0] = low[0] = 0
        for index, mask in enumerate(masks):
            probe = w*mask
            exterior = positive*~mask
            base = -dot(probe, apply_k(exterior))/2
            cut = -dot(probe, apply_k(exterior*~high))/2
            band = -dot(probe, apply_k((positive-low)*~mask))/2
            x = dot(probe, difference)
            cutoff_cost += abs(cut-base)
            low_cost += abs(band-base)
            motion[index] += x
            positive_flux[index] += cut
            band_flux[index] += band
            joint_margin[index] += x-2*(abs(x-cut)+abs(x-band))

    bulk_floor = total(floor)-floor[0]
    assert sector_error < 1e-9
    assert abs(motion.sum()-(last_potential-first_potential)-convex_excess) < 1e-9
    assert 2*overlap <= switching+4*(v-u)*bulk_floor+1e-9
    assert 2*high_overlap <= switching+4*high_floor+1e-9
    assert height*removed <= high_overlap+1e-9
    assert cutoff_cost <= flatness*total(f)*removed/2+1e-9
    return dict(
        times=[u, v], pieces=len(pieces), growth=dot(f, endpoints[v]-endpoints[u]),
        potential_change=last_potential-first_potential, sector_error=sector_error,
        positive_flux=float(positive_flux.sum()), band_flux=float(band_flux.sum()),
        cutoff_cost=cutoff_cost, low_cost=low_cost, removed_mass=removed,
        best_joint_margin=float(joint_margin.max()),
    )


def replay(order, args):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b, period = isqrt(scale), 4*scale, 16*scale
    r = b-1
    apply_k = ORBIT["kernel"](n, multipliers)
    flatness = np.max(abs(fft.irfft(multipliers, n=n)))
    floor, _, credit, _, _, receiver, _, _, _, _ = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    distance = min(ceil(args.distance_factor*sqrt(scale)), (r-a)//2)
    trim = min((distance-1)//2, max(1, int(args.trim_factor*sqrt(scale))))
    pairs = ((a+trim, a+distance-trim), (r-distance+trim, r-trim))
    times = np.unique(np.concatenate([np.arange(u, v+1) for u, v in pairs]))
    k = min(period//8, max(3, int(args.upper_factor*sqrt(scale))))
    m = min(k-2, max(1, int(args.low_factor*period/(distance-2*trim))))
    smooth = geometric_power(period, k)**2
    smooth /= smooth.sum()
    frequencies = np.arange(period//2+1)
    low_multiplier = 2*np.maximum(1-frequencies/(2*m), 0)-np.maximum(1-frequencies/m, 0)
    smooth_fourier = fft.rfft(smooth)
    low = fft.irfft(smooth_fourier*low_multiplier, n=period)
    band_mask = (frequencies > m) & (frequencies <= 2*(k-1))
    support_error = np.max(abs(fft.rfft(smooth-low)[~band_mask]))
    assert support_error < 1e-10
    rows = prepare_rows(n, scale, a, r, period, smooth, low, times, floor, apply_k)
    return dict(order=order, T=scale, modes=[m+1, 2*(k-1)], support_error=support_error, reports=[
        pair_report(u, v, n, a, r, times, floor, credit, receiver, apply_k, flatness, rows, args)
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
    parser.add_argument("--trim-factor", type=float, default=0.15)
    parser.add_argument("--upper-factor", type=float, default=8.0)
    parser.add_argument("--low-factor", type=float, default=0.1)
    parser.add_argument("--height-factor", type=float, default=0.025)
    parser.add_argument("--receiver-factor", type=float, default=0.002)
    parser.add_argument("--theta", type=float, default=0.1)
    parser.add_argument("--pieces", type=int, default=3)
    args = parser.parse_args()
    if min(args.pieces, args.theta, args.distance_factor, args.trim_factor, args.upper_factor,
           args.low_factor, args.height_factor) <= 0:
        parser.error("use positive time, cutoff, and partition parameters")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
