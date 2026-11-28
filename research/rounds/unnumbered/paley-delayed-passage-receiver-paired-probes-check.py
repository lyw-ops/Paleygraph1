"""Replay the common and matched probes on the original positive-floor orbit."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


SYNC = runpy.run_path(str(Path(__file__).with_name(
    "paley-delayed-passage-receiver-synchronized-loss-check.py"
)))
ORBIT, states, select_outputs = (SYNC[name] for name in ("ORBIT", "states", "select_outputs"))


def primitive(x, theta):
    distance = np.maximum(x-theta, 0)
    return np.minimum(distance, theta)**2/(2*theta)+np.maximum(distance-theta, 0)


def replay_pair(u, H, direction, count, width, f, rows, floor, apply_k, theta, threshold):
    n = 2*(len(f)-1)
    support = np.flatnonzero(f)
    measure = np.where(support == n//2, 1.0, 2.0)
    heights = f[support]
    positive, negative, velocity_plus = rows
    starts = u+direction*np.arange(count)
    steps = starts[:-1]+(1+direction)//2
    delta = negative[:, support]
    displacement = delta[starts+H]-delta[starts]
    ratio = displacement/heights
    odd = (np.sign(ratio)*primitive(abs(ratio), theta)) @ (measure*heights**2)
    separate = (primitive(delta[starts+H]/heights, theta)
                -primitive(delta[starts]/heights, theta)) @ (measure*heights**2)
    linear = np.empty((len(steps), 2))
    flux = np.empty((len(steps), 3))
    directional = np.empty(len(steps))
    max_sector = max_local = max_removed = max_split = 0.0
    multiplicity = np.full(len(f), 2.0)
    multiplicity[[0, -1]] = 1

    for index, t in enumerate(steps):
        r = t+H
        earlier, later = positive[t], positive[r]
        d_u = later-earlier
        d_v = negative[r]-negative[t]
        d_v_prev = negative[r-1]-negative[t-1]
        gradient = np.clip((abs(d_v[support])/heights-theta)/theta, 0, 1)*heights
        probe_early = np.clip((delta[t]/heights-theta)/theta, 0, 1)*heights
        probe_late = np.clip((delta[r]/heights-theta)/theta, 0, 1)*heights
        common = np.minimum(probe_early, probe_late)
        close_to_zero = np.minimum(delta[t], delta[r]) <= 2*theta*heights
        assert np.all(abs(probe_late-probe_early)[~close_to_zero] < 1e-11)

        difference = d_v-d_v_prev
        projected = (d_u-d_u @ multiplicity/n-apply_k(d_u))/2
        residual = difference-projected-(velocity_plus[r]-velocity_plus[r-1]
                                        -velocity_plus[t]+velocity_plus[t-1])-difference @ multiplicity/n
        max_sector = max(max_sector, np.max(abs(residual)))
        linear[index, 0] = np.dot(measure*gradient, difference[support])
        linear[index, 1] = np.dot(measure*probe_late, delta[r]-delta[r-1])
        linear[index, 1] -= np.dot(measure*probe_early, delta[t]-delta[t-1])

        cross = (earlier[support]*delta[r] if direction == 1 else later[support]*delta[t])-floor[support]
        favorable = direction*d_v[support] > theta*heights
        debit = -direction*gradient*d_u[support]
        max_local = max(max_local, np.max(debit[favorable]-cross[favorable]/theta, initial=0))
        directional[index] = np.dot(measure, np.maximum(debit, 0))
        assert np.all(debit[~favorable] <= 1e-11)
        assert np.all(probe_late*later[support] <= floor[support]/theta+1e-11)
        assert np.all(probe_early*earlier[support] <= floor[support]/theta+1e-11)

        remove_early = negative[r] > threshold
        remove_late = negative[t] > threshold
        remove_early[0] = remove_late[0] = False
        contact = 2*(earlier*negative[r]+later*negative[t]-2*floor)
        removed_mass = (earlier*remove_early+later*remove_late) @ multiplicity
        floor_charge = ((remove_early.astype(float)+remove_late)*floor) @ multiplicity
        bound = (contact @ multiplicity)/2+2*floor_charge
        max_removed = max(max_removed, threshold*removed_mass-bound)
        kept_early = np.where(remove_early, 0, earlier)
        kept_late = np.where(remove_late, 0, later)
        kept_early[support] = kept_late[support] = 0
        kept_early[0] = kept_late[0] = 0
        in_early, in_late = apply_k(kept_early)[support], apply_k(kept_late)[support]
        flux[index, 0] = np.dot(measure*gradient, in_late-in_early)
        flux[index, 1] = np.dot(measure*probe_late, in_late)-np.dot(measure*probe_early, in_early)
        flux[index, 2] = np.dot(measure*common, in_late-in_early)
        turnover = np.dot(measure*(probe_late-common), in_late)-np.dot(measure*(probe_early-common), in_early)
        max_split = max(max_split, abs(flux[index, 1]-flux[index, 2]-turnover))

    potential = np.column_stack((odd, separate))
    actual_steps = -direction*np.diff(potential, axis=0)
    taylor = np.sum(measure*(delta[steps+H]-delta[steps+H-1])**2, axis=1)
    taylor += np.sum(measure*(delta[steps]-delta[steps-1])**2, axis=1)
    assert np.all(abs(actual_steps+linear) <= taylor[:, None]/theta+1e-11)
    max_weight_error = 0.0
    flux_total = np.zeros(3)
    local_total = 0.0
    while 2*width <= count:
        idx = np.arange(2*width-1)
        weights = np.minimum(idx+1, 2*width-1-idx)/(2*width)
        measured = potential[:width].mean(axis=0)-potential[:2*width].mean(axis=0)
        weight_error = np.max(abs(direction*(weights @ actual_steps[:len(idx)])-measured))
        max_weight_error = max(max_weight_error, weight_error)
        flux_total += direction*weights @ flux[:len(idx)]
        local_total += weights @ directional[:len(idx)]
        width *= 2
    errors = (max_sector, max_local, max_removed, max_split, max_weight_error)
    assert max(errors) < 1e-10, errors
    return dict(pair=[u, u+H], direction=direction, sector_error=max_sector,
                local_excess=max_local, removal_excess=max_removed, split_error=max_split,
                weights_error=max_weight_error, common_probe=flux_total[0], matched=flux_total[1],
                matched_common_part=flux_total[2], favorable_debit=local_total)


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r = isqrt(T), 4*T-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r+1, apply_k, args)
    data = [(row[2], row[3], row[5]) for row in states(n, floor, apply_k, r)]
    rows = tuple(np.stack(column) for column in zip(*data))
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    width = max(1, int(0.4*sqrt(T)))
    reports = []
    for u, direction in ((a+1, 1), (r-H-1, -1)):
        f = np.where(rows[1][u+H] > rows[1][u], receiver, 0)
        f[0] = 0
        assert np.count_nonzero(f)
        room = (r-H-u+1) if direction == 1 else (u-a+1)
        reports.append(replay_pair(u, H, direction, min(room, 4*H), width, f, rows, floor,
                                    apply_k, args.theta, args.height_factor/sqrt(T)))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--theta", type=float, default=0.1)
    parser.add_argument("--height-factor", type=float, default=0.005)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.theta, args.height_factor) <= 0:
        parser.error("use positive probe and height cutoffs")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
