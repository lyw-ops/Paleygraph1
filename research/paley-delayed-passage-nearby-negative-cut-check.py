"""Replay lag-loss source cuts in the centered exterior comparison."""

import argparse
from collections import deque
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]
geometric_power = TEMPORAL["geometric_power"]


def replay(n, multipliers, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    length = r-a
    apply_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, maximum, _, _, _, growth, decline = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    high_credit = credit >= args.split_factor*scale**(1/12)*maximum
    probes = [growth*high_credit, decline*high_credit]
    rng = np.random.default_rng(0)
    cut = rng.integers(0, 2, size=len(floor)).astype(bool)
    amplitude = args.height_factor*(b-a)/sqrt(n)
    local_lag = min(args.localized_lag, length//2)
    ref_lag = min(args.reference_lag, length//2)
    lag = max(local_lag, ref_lag)
    h = min(ceil(args.distance_factor*sqrt(scale)), (length+1)//2)
    pulse_width = max(2, min(ceil(2*sqrt(scale)), (2*length-1)//4))
    folded = geometric_power(2*length, pulse_width)[:length+1]**2
    folded[1:-1] *= 2
    weights = np.zeros(length+1)
    weights[:h] = folded[:h]/folded[:h].sum()
    weights[h:2*h] -= 1/h
    time_weights = np.cumsum(weights)[:-1]
    time_weights[2*h-1:] = 0

    removed = np.zeros((3, 2, len(floor)))
    local_sources = np.zeros((2, len(floor)))
    budgets = np.zeros((3, 2))
    lag_losses = [{}, {}, {}]
    floor_total = total(floor)
    frames = deque(maxlen=2*lag+1)

    def source_at(t):
        _, z, u, v, z_next = next(frame for frame in frames if frame[0] == t)
        pairs = {}
        for time, other_z, other_u, other_v, other_next in frames:
            loss = max(0.0, 2*(dot(u, other_v)+dot(v, other_u))-4*floor_total)
            delta, after = z-other_z, z_next-other_next
            high = other_v > amplitude
            high[0] = False
            pairs[time-t] = (other_v, high, loss, dot(delta, delta), dot(after, after))
        source_weights = (time_weights[r-t], time_weights[t-a-1], 1.0)
        active = (r-t < 2*h-1, t-a-1 < 2*h-1, True)
        for i, (coefficient, keep) in enumerate(zip(source_weights, active)):
            if not keep:
                continue
            pair_lag = local_lag if i < 2 else ref_lag
            nearby = [(j, data) for j, data in pairs.items() if abs(j) <= pair_lag]
            high_max = np.logical_or.reduce([data[1] for _, data in nearby])
            high_avg = np.mean([data[0] for _, data in nearby], axis=0) > amplitude
            high_avg[0] = False
            removed[i, 0] += coefficient*u*high_max
            removed[i, 1] += coefficient*u*high_avg
            if i < 2:
                local_sources[i] += coefficient*u
            loss_total = 0.0
            for j, (_, high, loss, start, end) in nearby:
                row = lag_losses[i].setdefault(j, [0.0, start, end])
                row[0] += loss
                row[2] = end
                budgets[i, 0] += loss+4*total(floor*high)
                loss_total += loss
            budgets[i, 1] += loss_total/len(nearby)+4*total(floor*high_avg)

    for t, z, u, v, velocity, _, _ in states(n, floor, apply_k, r):
        if t <= a:
            continue
        frames.append((t, z, u, v, z+velocity))
        if t-lag > a:
            source_at(t-lag)
    for t in range(max(a+1, r-lag+1), r+1):
        source_at(t)

    for stream in lag_losses:
        for loss, start, end in stream.values():
            assert loss <= start-end+1e-8
    removed_mass = np.array([[total(source) for source in cuts] for cuts in removed])
    assert np.all(2*amplitude*removed_mass <= budgets+1e-8)

    def exterior(probe, source):
        return dot(probe*cut, apply_k(source*~cut))+dot(probe*~cut, apply_k(source*cut))

    flatness = np.max(abs(fft.irfft(multipliers, n=n)))
    reports = []
    for i, polarity in enumerate((1, -1)):
        source, probe = local_sources[i], probes[i]
        beta = source[0]/credit[0]
        contrast = source-beta*credit
        assert abs(contrast[0]) < 1e-10
        contrast[0] = 0
        contrast[1:] -= total(contrast)/(n-1)
        debit = 0.5*dot(probe, contrast)
        full_flux = exterior(probe, contrast)
        pruned = []
        for mode, name in enumerate(("maximum", "average")):
            erase = removed[i, mode]-beta*removed[2, mode]
            flux = exterior(probe, contrast-erase)
            error = abs(flux-full_flux)
            bound = flatness*total(probe)*(removed_mass[i, mode]+beta*removed_mass[2, mode])
            assert error <= bound+1e-8
            pruned.append(dict(
                cut=name, removed_local_mass=removed_mass[i, mode],
                removed_reference_mass=removed_mass[2, mode], exterior_error=error,
                exterior_error_bound=bound, score=polarity*(debit-flux),
            ))
        reports.append(dict(
            sign="growth" if polarity == 1 else "decline", beta=beta,
            original_score=polarity*(debit-full_flux), cuts=pruned,
        ))
    return dict(T=scale, threshold=amplitude, local_lag=local_lag, reference_lag=ref_lag, signs=reports)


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
    parser.add_argument("--split-factor", type=float, default=0.15)
    parser.add_argument("--distance-factor", type=float, default=2.0)
    parser.add_argument("--height-factor", type=float, default=0.15)
    parser.add_argument("--localized-lag", type=int, default=3)
    parser.add_argument("--reference-lag", type=int, default=2)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.distance_factor, args.height_factor, args.split_factor) <= 0:
        parser.error("use positive distance, height and relative-credit cutoffs")
    if min(args.localized_lag, args.reference_lag) < 0:
        parser.error("use nonnegative lag lengths")
    for p in args.primes:
        n, multipliers = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, multipliers, args))), flush=True)
    for root in args.square_roots:
        multipliers = square_field_sign(root)
        n = len(multipliers)
        for orientation in (1, -1):
            result = replay(n, orientation*multipliers[:n//2+1], args)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
