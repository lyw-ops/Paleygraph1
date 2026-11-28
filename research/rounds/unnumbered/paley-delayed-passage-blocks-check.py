"""Replay signed exterior block flux using first and last near-zero visits."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
INTERIOR = runpy.run_path(str(HERE / "paley-delayed-output-interior-occupation-check.py"))
RECORD = runpy.run_path(str(HERE / "paley-delayed-prefix-record-check.py"))
ORBIT, select_outputs = INTERIOR["ORBIT"], INTERIOR["select_outputs"]
states, dot, sq, total = (RECORD[name] for name in ("states", "dot", "sq", "total"))
square_field_sign = INTERIOR["square_field_sign"]


def find_visits(n, floor, apply_k, a, r, level):
    last_visit = np.full(len(floor), -1, dtype=int)
    first_visit = np.full(len(floor), r+1, dtype=int)
    speed_max = np.zeros_like(floor)
    shell_end = a-1
    shell_norms = []
    for t, _, _, negative, velocity, _, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        if t == a:
            initial = negative
        if t < r:
            last_visit[negative <= level] = t
        if t > a:
            first_visit[(first_visit > r) & (negative <= level)] = t
        speed_max = np.maximum(speed_max, abs(velocity))
        if t > shell_end:
            shell_end = min(2*t-1, r)
            shell_max = abs(velocity)
            initial_speed = sq(velocity)
            shell_energy = initial_speed
            shell_curvature = 0.0
        else:
            shell_max = np.maximum(shell_max, abs(velocity))
            shell_energy += sq(velocity)
            shell_curvature += sq(velocity-previous_velocity)
        previous_velocity = velocity
        if t == shell_end:
            bound = initial_speed+2*sqrt(shell_energy*shell_curvature)+shell_curvature
            shell_norm = sq(shell_max)
            assert shell_norm <= bound+1e-10
            assert shell_curvature <= initial_speed+1e-10
            shell_norms.append(shell_norm)
    assert sq(speed_max) <= sum(shell_norms)+1e-10
    return initial, negative, last_visit, first_visit, speed_max, shell_norms


def replay_floor(n, floor, apply_k, a, r, maximum, base_weights, visits, grid, args, zero):
    initial, final, last_visit, first_visit, speed_max, shell_norms = visits
    level = args.contact_fraction*maximum
    drift = final-initial
    growth_ok = (drift > level) & (final > level)
    decline_ok = (-drift > level) & (initial > level)
    weights = np.stack([base_weights[0]*growth_ok, base_weights[1]*decline_ok])
    seen = np.stack([last_visit >= a, first_visit <= r])
    raw_growth = np.where(seen[0], last_visit, a)
    raw_decline = np.where(seen[1], first_visit-1, r)
    chosen = np.stack([
        grid[np.searchsorted(grid, raw_growth, side="left")],
        grid[np.searchsorted(grid, raw_decline, side="right")-1],
    ])
    endpoint_contact = np.zeros_like(weights)
    endpoint_projection = np.zeros_like(weights)
    source = np.zeros_like(floor)
    terms = np.zeros((2, 3))
    inner_norms = np.zeros(2)
    block_index = 0
    active_steps = np.zeros(2, dtype=int)
    for t, _, positive, negative, _, plus, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        forbidden = plus+total(negative)/n
        on_chosen = chosen == t
        for k in (0, 1):
            endpoint_contact[k, on_chosen[k]] = negative[on_chosen[k]]
            endpoint_projection[k, on_chosen[k]] = forbidden[on_chosen[k]]
        if t == a:
            early_projection = forbidden
            continue
        source += positive
        left, right = grid[block_index:block_index+2]
        active = ((chosen[0] <= left) & (weights[0] > 0), (chosen[1] >= right) & (weights[1] > 0))
        for mask in active:
            assert np.all(negative[mask] > level[mask]-1e-13)
            assert np.all(positive[mask] <= floor[mask]/level[mask]+1e-12)
        if t != right:
            continue
        occupied = [np.any(mask) for mask in active]
        if any(occupied):
            transported = apply_k(source)+total(source)/n
        for k, mask in enumerate(active):
            if not occupied[k]:
                continue
            active_weight = weights[k]*mask
            internal = source*mask
            inner_norms[k] += sqrt(sq(internal))
            if zero:
                assert sqrt(sq(internal)) < 1e-10
            exterior = source-internal
            exterior_image = apply_k(exterior)+total(exterior)/n
            terms[k] += (dot(active_weight, source), dot(active_weight, transported),
                         dot(active_weight, exterior_image))
            active_steps[k] += 1
        source.fill(0)
        block_index += 1

    reports = []
    fixed_endpoints = (final, initial)
    original_comparison = (initial, final)
    for k, sign in enumerate((1, -1)):
        weight = weights[k]
        end = fixed_endpoints[k]
        original = dot(weight, end-original_comparison[k])
        retained = dot(weight, end-endpoint_contact[k])
        initial_debit = dot(weight*seen[k], original_comparison[k])
        choice_bound = dot(weight*seen[k], level)+(args.grid_stride+1)*dot(weight, speed_max)
        assert retained >= original+initial_debit-choice_bound-1e-10
        projection = dot(weight, (forbidden if k == 0 else early_projection)-endpoint_projection[k])
        local, full, exterior = terms[k]
        residue = abs(retained-projection-sign*(local-full)/2)
        assert residue < 1e-9
        signed_exterior = -sign*exterior/2
        exterior_error = abs(retained-projection-signed_exterior)
        assert exterior_error <= sqrt(sq(weight))*inner_norms[k]+1e-9
        reports.append(dict(
            sign=("growth", "decline")[k], sites=int(total((weight > 0).astype(float))),
            visits=int(total(((weight > 0) & seen[k]).astype(float))),
            active_blocks=int(active_steps[k]), original_endpoint=original, retained_endpoint=retained,
            exterior_flux=float(signed_exterior), interior_norm=float(inner_norms[k]), residual=residue,
        ))
    return dict(
        floor="zero_bulk" if zero else "positive",
        maximal_speed_norm=sqrt(sq(speed_max)), shell_norms=shell_norms, signs=reports,
    )


def replay(n, sign, args):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, credit, _, maximum, receiver, _, _, gain_w, decline_w = select_outputs(
        n, sign, scale, a, b, apply_k, args,
    )
    weights = np.stack([gain_w, decline_w])
    high = credit > args.split_factor*scale**(1/12)*maximum
    if args.credit_side == "high":
        weights *= high
    elif args.credit_side == "low":
        weights *= ~high
    grid = np.array([*range(a, r, args.grid_stride), r])
    zero_floor = np.zeros_like(floor)
    zero_floor[0] = 1
    level = args.contact_fraction*maximum
    positive = find_visits(n, floor, apply_k, a, r, level)
    zero = find_visits(n, zero_floor, apply_k, a, r, level)
    endpoint_difference = abs(positive[0]-zero[0])+abs(positive[1]-zero[1])
    return dict(
        T=scale, grid_blocks=len(grid)-1, receiver_energy=sq(receiver),
        cross_floor_endpoint_error=sqrt(sq(endpoint_difference)),
        floors=[replay_floor(n, floors, apply_k, a, r, maximum, weights, visits, grid, args, is_zero)
                for floors, visits, is_zero in ((floor, positive, False), (zero_floor, zero, True))],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=1.0)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--split-factor", type=float, default=0.25)
    parser.add_argument("--band-factor", type=float, default=64.0)
    parser.add_argument("--block", type=int)
    parser.add_argument("--contact-fraction", type=float, default=0.05)
    parser.add_argument("--grid-stride", type=int, default=3)
    parser.add_argument("--credit-side", choices=("all", "high", "low"), default="all")
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.comparability <= 1 or not 0 < args.contact_fraction < 1 or args.level < 0:
        parser.error("use fractions for comparability and contact, and a nonnegative receiver level")
    if min(args.eta, args.credit_cap, args.relative_credit, args.split_factor, args.band_factor) <= 0:
        parser.error("use positive thresholds and factors")
    if args.grid_stride <= 0 or (args.block is not None and args.block <= 0):
        parser.error("use a positive block width and stride")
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
