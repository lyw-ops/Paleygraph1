"""Replay the dyadic comparison, the lag loss, and the synchronized source cut."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


NEARBY = runpy.run_path(str(Path(__file__).with_name(
    "paley-delayed-passage-receiver-nearby-time-modes-check.py"
)))
ORBIT, states, select_outputs = (NEARBY[name] for name in ("ORBIT", "states", "select_outputs"))


def compare(weight, state, positive, negative, velocity, multiplicity, u, H, direction,
            width, count, threshold, apply_k, n):
    def minus(row):
        return (row-np.dot(multiplicity, row)/n-apply_k(row))/2

    if count < 2*width:
        raise ValueError("the finite start interval must fit at least one dyadic comparison")
    count = width << ((count//width).bit_length()-1)
    pairing_weight = weight*multiplicity
    starts = u+direction*np.arange(count)
    steps = starts[:-1]+(1+direction)//2
    lag = state[steps+H]-state[steps]
    velocity_lag = velocity[steps+H]-velocity[steps]
    lag_squares = abs(lag)**2 @ multiplicity
    end = int(steps.max())+1
    final_lag = state[end+H]-state[end]
    loss = lag_squares[np.argmin(steps)]-np.dot(multiplicity, final_lag**2)
    q = 2*(positive[steps]*negative[steps+H]+positive[steps+H]*negative[steps])
    q[:, 0] -= 4.0
    assert np.min(q) >= -1e-11
    velocity_loss = np.sum(velocity_lag**2 @ multiplicity)
    mass_lag = (positive[steps+H]-positive[steps]) @ multiplicity/sqrt(n)
    switch_loss = np.sum(q @ multiplicity)
    loss_error = abs(loss-velocity_loss-switch_loss-2*np.dot(mass_lag, mass_lag))
    assert loss_error < 1e-10

    raw_lag = negative[starts+H]-negative[starts]
    state_lag = state[starts+H+1]-state[starts+1]
    shift_error = np.max(abs(minus((raw_lag+state_lag).mean(axis=0))))
    assert shift_error < 1e-10

    earlier, later = positive[steps], positive[steps+H]
    retained_earlier = np.where(negative[steps+H] <= threshold, earlier, 0)
    retained_later = np.where(negative[steps] <= threshold, later, 0)
    removed_earlier, removed_later = earlier-retained_earlier, later-retained_later
    removed_earlier[:, 0] = removed_later[:, 0] = 0
    retained_earlier[:, 0] = retained_later[:, 0] = 0
    q_bulk = q[:, 1:] @ multiplicity[1:]
    removed_mass = (removed_earlier+removed_later) @ multiplicity
    assert np.all(2*threshold*removed_mass <= q_bulk+1e-11)

    score_sum = overlap_error = telescope_error = pruning_error = bulk_transport = 0.0
    best_penalized, best_score, best_pruned = -np.inf, 0.0, 0.0
    covered_weights = np.zeros(len(steps))
    widths = []
    while 2*width <= count:
        offsets = np.arange(2*width-1)
        triangular = np.minimum(offsets+1, 2*width-1-offsets)/(2*width)
        covered_weights[:len(offsets)] += triangular
        local_charge = triangular @ (later-earlier)[:len(offsets)]
        pruned_charge = triangular @ (retained_later-retained_earlier)[:len(offsets)]
        deleted_bulk = triangular @ (removed_later-removed_earlier)[:len(offsets)]
        bulk_transport += abs(np.dot(pairing_weight, apply_k(deleted_bulk)))
        measured = minus(raw_lag[:width].mean(axis=0)-raw_lag[:2*width].mean(axis=0))
        projected = -direction*minus(local_charge)
        from_velocity = direction*minus(triangular @ velocity_lag[:len(offsets)])
        identity_error = max(np.max(abs(measured-projected)), np.max(abs(measured-from_velocity)))
        telescope_error = max(telescope_error, identity_error)
        score = np.dot(pairing_weight, measured)
        pruned = -direction/2*np.dot(pairing_weight, local_charge-apply_k(pruned_charge))
        penalized = score-abs(pruned-score)
        if penalized > best_penalized:
            best_penalized, best_score, best_pruned = penalized, score, pruned
        score_sum += score
        pruning_error += abs(pruned-score)
        overlap_error += triangular @ removed_mass[:len(offsets)]
        widths.append(width)
        width *= 2
    assert widths
    reference = minus(raw_lag[:widths[0]].mean(axis=0)-raw_lag[:2*widths[-1]].mean(axis=0))
    telescope_error = max(telescope_error, abs(score_sum-np.dot(pairing_weight, reference)))
    budget = covered_weights @ q_bulk/(2*threshold)
    assert telescope_error < 1e-10 and overlap_error <= budget+1e-10
    assert np.max(covered_weights) <= 2
    mark = np.zeros(len(weight))
    mark[0] = 1
    assert bulk_transport <= np.max(abs(apply_k(mark)))*pairing_weight.sum()*overlap_error+1e-10
    return dict(pair=[u, u+H], direction=direction, widths=widths, loss=loss,
                switching=switch_loss, kinetic=velocity_loss, loss_error=loss_error,
                shift_error=shift_error, telescope_error=telescope_error,
                removed_mass=overlap_error, removed_mass_budget=budget,
                score_sum=score_sum, selected_score=best_score, pruned_score=best_pruned,
                total_pruning_error=pruning_error)


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r = isqrt(T), 4*T-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r+1, apply_k, args)
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    anchors = (a+1, r-H-1)
    sampled = {u+d for u in anchors for d in (0, H)}
    actual = {t: negative for t, _, _, negative, _, _, _ in states(n, floor, apply_k, r) if t in sampled}
    zero_floor = np.zeros_like(floor)
    zero_floor[0] = floor[0]
    rows = [row[1:5] for row in states(n, zero_floor, apply_k, r+1)]
    state, positive, negative, velocity = (np.stack(group) for group in zip(*rows))
    multiplicity = np.full(len(receiver), 2.0)
    multiplicity[[0, -1]] = 1
    width = max(1, int(args.width_factor*sqrt(T)))
    reports = []
    for u, direction in zip(anchors, (1, -1)):
        weight = np.where(actual[u+H] > actual[u], receiver, 0)
        weight[0] = 0
        assert np.count_nonzero(weight)
        room = (r-H-u+1) if direction == 1 else (u-a+1)
        count = min(room, 4*H)
        reports.append(compare(weight, state, positive, negative, velocity, multiplicity,
                               u, H, direction, width, count, args.height_factor/sqrt(T), apply_k, n))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--width-factor", type=float, default=0.4)
    parser.add_argument("--height-factor", type=float, default=0.005)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.width_factor, args.height_factor) <= 0:
        parser.error("use positive width and height factors")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
