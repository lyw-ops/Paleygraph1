"""Replay receiver growth, fixed-support exterior separation, and lag cuts."""

import argparse
from collections import deque
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


TEMPORAL = runpy.run_path(str(Path(__file__).with_name("paley-delayed-passage-temporal-band-check.py")))
ORBIT, states, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]


def credit_pieces(receiver, credit, target_pieces):
    positions = np.flatnonzero(receiver > 0)
    if not len(positions):
        return []
    costs = 2*credit[positions]
    costs[positions == len(receiver)-1] /= 2
    cap = max(costs.sum()/target_pieces, costs.max())
    pieces = []
    first, used = 0, 0.0
    for index, cost in enumerate(costs):
        if used > 0 and used + cost > cap:
            pieces.append(positions[first:index])
            first, used = index, 0.0
        used += cost
    return pieces + [positions[first:]]


def replay_pair(n, scale, a, r, apply_k, flatness, floor, receiver, credit, mean_negative, u, v, endpoints, args):
    q = (r+1-a)/sqrt(n)
    left, right = endpoints[u], endpoints[v]
    f = np.where((right > left) & (receiver >= args.receiver_factor*q), receiver, 0)
    pieces = credit_pieces(f, credit, args.pieces)
    if not pieces:
        return dict(times=[u, v], pieces=0, receiver_growth=0.0)

    def scaled_activation(negative):
        return np.divide(negative, f, out=np.zeros_like(f), where=f > 0)

    theta = args.theta

    def potential(negative):
        height = scaled_activation(negative)
        ramp = np.clip(height-theta, 0, theta)
        return dot(f*f, ramp*ramp/(2*theta) + np.maximum(height-2*theta, 0))

    local = np.zeros(len(pieces))
    fixed = np.zeros_like(local)
    retained = np.zeros_like(local)
    full_mean_height = args.full_mean_factor*q
    full_mean_erase = mean_negative > full_mean_height
    full_mean_erase[0] = False
    full_mean_mass = removed_mass = taylor_budget = tested_motion = sector_motion = 0.0
    frames = deque(maxlen=2*args.lag_cap+1)

    def source_at(t):
        nonlocal full_mean_mass, removed_mass, taylor_budget, tested_motion, sector_motion
        index = t - frames[0][0]
        _, positive, negative, positive_speed = frames[index]
        _, _, previous, previous_speed = frames[index-1]
        probe = f*np.clip((scaled_activation(negative)-theta)/theta, 0, 1)
        movement = negative-previous
        tested_motion += dot(probe, movement)
        taylor_budget += dot(movement, movement)/(2*theta)
        image = apply_k(positive)
        negative_sector = (positive-total(positive)/n-image)/2
        sector_motion += dot(probe, negative_sector+positive_speed-previous_speed+total(movement)/n)

        start = a << ((t//a).bit_length()-1)
        erase = full_mean_erase.copy()
        for exponent in (1.0, 1.5):
            power = scale**exponent * start
            max_lag = min(args.lag_cap, int(power**(1/6)*scale**(-1/64)))
            mean_lag = min(args.lag_cap, int(power**(1/4)*scale**(-1/64)))
            height = args.height_factor*scale**(-1+exponent/2-1/64)
            max_rows = [frame[2] for frame in frames if frame[0] > a and abs(frame[0]-t) <= max_lag]
            mean_rows = [frame[2] for frame in frames if frame[0] > a and abs(frame[0]-t) <= mean_lag]
            erase |= (np.maximum.reduce(max_rows) > height) | (np.mean(mean_rows, axis=0) > height)
        erase[0] = False
        full_mean_mass += total(positive*full_mean_erase)
        removed_mass += total(positive*erase)
        for j, positions in enumerate(pieces):
            restricted = np.zeros_like(probe)
            restricted[positions] = probe[positions]
            source = positive.copy()
            source[0] = 0
            source[positions] = 0
            local[j] -= dot(restricted, image)/2
            fixed[j] -= dot(restricted, apply_k(source))/2
            retained[j] -= dot(restricted, apply_k(source*~erase))/2

    for t, _, positive, negative, _, positive_speed, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        frames.append((t, positive, negative, positive_speed))
        if u < t-args.lag_cap <= v:
            source_at(t-args.lag_cap)
    for t in range(max(u+1, r-args.lag_cap+1), v+1):
        source_at(t)

    potential_change = potential(right)-potential(left)
    assert abs(potential_change-tested_motion) <= taylor_budget+1e-10
    sector_error = abs(tested_motion-sector_motion)
    assert sector_error < 1e-9
    spatial_budget = 0.0
    for positions in pieces:
        mask = np.zeros(len(f), dtype=bool)
        mask[positions] = True
        spatial_budget += total(f*mask)*(credit[0]+total(credit*mask))
    assert np.abs(local-fixed).sum() <= flatness*spatial_budget/2+1e-9
    assert np.abs(fixed-retained).sum() <= flatness*total(f)*removed_mass/2+1e-9
    assert full_mean_height*full_mean_mass <= dot(credit*full_mean_erase, mean_negative)+1e-9
    return dict(
        times=[u, v], pieces=len(pieces), receiver_growth=dot(f, right-left),
        potential_change=potential_change, tested_motion=tested_motion, sector_error=sector_error,
        fixed_flux=float(fixed.sum()), retained_flux=float(retained.sum()),
        best_piece=float(retained.max()), removed_mass=removed_mass, full_mean_mass=full_mean_mass,
    )


def replay(order, args):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_k = ORBIT["kernel"](n, multipliers)
    flatness = np.max(abs(fft.irfft(multipliers, n=n)))
    floor, _, credit, mean_negative, _, receiver, _, _, _, _ = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    width = min(ceil(args.distance_factor*sqrt(scale)), (r-a)//2)
    pairs = ((a, a+width), (r-width, r))
    times = set(sum(pairs, ()))
    endpoints = {
        t: negative for t, _, _, negative, _, _, _ in states(n, floor, apply_k, r) if t in times
    }
    return dict(order=order, T=scale, reports=[
        replay_pair(
            n, scale, a, r, apply_k, flatness, floor, receiver, credit, mean_negative, u, v, endpoints, args,
        )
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
    parser.add_argument("--height-factor", type=float, default=0.12)
    parser.add_argument("--full-mean-factor", type=float, default=0.025)
    parser.add_argument("--receiver-factor", type=float, default=0.002)
    parser.add_argument("--theta", type=float, default=0.10)
    parser.add_argument("--lag-cap", type=int, default=4)
    parser.add_argument("--pieces", type=int, default=3)
    args = parser.parse_args()
    if min(args.theta, args.lag_cap, args.pieces, args.distance_factor, args.height_factor,
           args.full_mean_factor) <= 0:
        parser.error("use positive probe, lag, height and partition parameters")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
