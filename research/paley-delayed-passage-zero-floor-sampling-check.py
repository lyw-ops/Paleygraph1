"""Replay the joint zero-floor and time-sampling reductions."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]
geometric_power = TEMPORAL["geometric_power"]


def sample_blocks(time_weights, width, rng):
    coefficients = np.zeros_like(time_weights)
    blocks = []
    for start in range(0, len(time_weights), width):
        block = time_weights[start:start+width]
        mass = block.sum()
        if mass <= 0:
            continue
        chosen = start+rng.choice(len(block), p=block/mass)
        coefficients[chosen] = mass
        blocks.append((start, block, mass))
    return coefficients, blocks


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
    zero_floor = np.zeros_like(floor)
    zero_floor[0] = floor[0]
    high = credit >= args.split_factor*scale**(1/12)*maximum
    probes = [base*high for base in (growth, decline)]

    def project(row):
        return (row-total(row)/n-apply_k(row))/2

    probe_minus = [project(row) for row in probes]
    width = max(2, min(ceil(2*sqrt(scale)), (2*length-1)//4))
    folded = geometric_power(2*length, width)[:length+1]**2
    folded[1:-1] *= 2
    h = min(ceil(args.distance_factor*sqrt(scale)), (length+1)//2)
    profile = np.zeros(length+1)
    profile[:h] = folded[:h]/folded[:h].sum()
    profile[h:2*h] -= 1/h
    cumulative = np.clip(np.cumsum(profile)[:-1], 0, 1)
    cumulative[2*h-1:] = 0
    weights = np.stack([cumulative[::-1], cumulative])
    rng = np.random.default_rng(args.seed)
    sampled, blocks = zip(*(sample_blocks(row, args.block_width, rng) for row in weights))
    sampled = np.stack(sampled)
    cut = rng.integers(0, 2, size=len(floor)).astype(bool)

    positive_sources = np.zeros((2, len(floor)))
    zero_sources = np.zeros_like(positive_sources)
    sampled_sources = np.zeros_like(positive_sources)
    zero_credit = np.zeros_like(floor)
    gap_displacement = np.zeros_like(positive_sources)
    root_path = np.zeros(length)
    mass_path = np.zeros(length)
    probe_path = np.zeros((2, length))
    state_gap = 0.0
    for positive_step, zero_step in zip(states(n, floor, apply_k, r), states(n, zero_floor, apply_k, r)):
        t, z_tau, u_tau, v_tau, _, _, _ = positive_step
        _, z_zero, u_zero, v_zero, _, _, _ = zero_step
        state_gap = max(state_gap, dot(z_tau-z_zero, z_tau-z_zero))
        gap = v_tau-v_zero
        if t > a:
            j = t-a-1
            for i in range(2):
                positive_sources[i] += weights[i, j]*u_tau
                zero_sources[i] += weights[i, j]*u_zero
                sampled_sources[i] += sampled[i, j]*u_zero
                gap_displacement[i] += weights[i, j]*(gap-previous_gap)
                probe_path[i, j] = dot(probe_minus[i], u_zero)
            zero_credit += u_zero
            root_path[j] = u_zero[0]
            mass_path[j] = total(u_zero)
        previous_gap = gap
    assert state_gap <= 2*r*total(floor-zero_floor)+1e-9

    def normalize(row, reference):
        beta = row[0]/reference[0]
        row = row-beta*reference
        assert abs(row[0]) < 1e-10
        row[0] = 0
        row[1:] -= total(row)/(n-1)
        assert abs(total(row)) < 1e-8
        return row, beta

    def complementary_score(probe, row):
        return (0.5*dot(probe, row)
                -dot(probe*cut, apply_k(row*~cut))
                -dot(probe*~cut, apply_k(row*cut)))

    reports = []
    for i, polarity in enumerate((1, -1)):
        telescope = project(positive_sources[i]-zero_sources[i]-gap_displacement[i])
        telescope_error = sqrt(dot(telescope, telescope))
        assert telescope_error < 1e-9
        on_positive, beta_positive = normalize(positive_sources[i], credit)
        on_zero, beta_zero = normalize(zero_sources[i], zero_credit)
        on_sample, beta_sample = normalize(sampled_sources[i], zero_credit)
        probe, projected = probes[i], probe_minus[i]
        full_projected = dot(projected, zero_credit)
        root_fractions = root_path/zero_credit[0]
        bulk_mean = (mass_path-root_fractions*total(zero_credit))/(n-1)
        normalized_path = probe_path[i]-root_fractions*full_projected
        normalized_path -= bulk_mean*(total(projected)-projected[0])
        assert abs(np.dot(weights[i], normalized_path)-dot(projected, on_zero)) < 1e-9
        assert abs(np.dot(sampled[i], normalized_path)-dot(projected, on_sample)) < 1e-9
        variance = 0.0
        for start, row, mass in blocks[i]:
            values = normalized_path[start:start+len(row)]
            centered = values-np.dot(row, values)/mass
            block_variance = mass*np.dot(row, centered**2)
            differences = np.diff(values)
            assert block_variance <= 0.5*len(row)**3*np.dot(differences, differences)+1e-12
            variance += block_variance

        reports.append(dict(
            sign="growth" if polarity == 1 else "decline", rows=int(np.count_nonzero(sampled[i])),
            telescope_residual=telescope_error, beta_positive=beta_positive, beta_zero=beta_zero,
            beta_sample=beta_sample, projected_positive=polarity*dot(projected, on_positive),
            projected_zero=polarity*dot(projected, on_zero), projected_sample=polarity*dot(projected, on_sample),
            sampled_score=polarity*complementary_score(probe, on_sample), paired_sampling_variance=variance,
        ))
    return dict(T=scale, near_width=h, largest_squared_state_gap=state_gap, signs=reports)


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
    parser.add_argument("--block-width", type=int, default=5)
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.distance_factor, args.split_factor, args.block_width) <= 0 or args.seed < 0:
        parser.error("use positive width and cutoff values and a nonnegative seed")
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
