"""Replay the positive-sector balance and the exterior height and credit cuts."""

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


def choose_balanced_time(profile, candidates):
    values = profile[candidates]
    means = values.mean(axis=0)
    ratios = np.divide(values, means, out=np.zeros_like(values), where=means > 0)
    selected = int(np.argmin(ratios.sum(axis=1)))
    assert max(ratios[selected]) <= profile.shape[1] + 1e-9
    return int(candidates[selected])


def replay(order, args):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b - 1
    length = r - a
    apply_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, maximum, receiver, _, _, growth, decline = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    response = apply_k(receiver)
    alpha = total(receiver) / scale
    kappa = args.split_factor * scale**(1/12)
    high_credit = credit >= kappa * maximum
    comparison_height = args.band_factor * alpha**2 * (b-a)/sqrt(n)
    bulk_credit = credit.copy()
    bulk_credit[0] = 0
    magnitude = abs(response)
    charge_cap = args.relative_credit / args.comparability
    moderate_credit = credit <= charge_cap*sqrt(scale)*magnitude
    moderate_credit[0] = False
    positive_probe = moderate_credit*magnitude
    assert dot(positive_probe, credit) <= charge_cap*sqrt(scale)*dot(response, response) + 1e-9

    profile = np.empty((length+1, 3))
    for t, _, positive, negative, _, _, _ in states(n, floor, apply_k, r):
        if t >= a:
            profile[t-a] = total(negative)**2/n, dot(bulk_credit, negative), dot(positive_probe, positive)
    assert abs(profile[1:, 2].sum() - dot(positive_probe, credit)) < 1e-9

    occupied_width = max(1, min(int(sqrt(scale)/4), length//4))
    distance = min(max(occupied_width, ceil(args.distance_factor*sqrt(scale))), length//2)
    near = np.arange(occupied_width)
    interior = np.arange(distance, 2*distance)
    early = tuple(a + choose_balanced_time(profile, block) for block in (near, interior))
    late = tuple(a + choose_balanced_time(profile, length-block) for block in (near, interior))
    requested = set(early + late)
    chosen = {}
    for t, _, positive, negative, _, velocity_plus, _ in states(n, floor, apply_k, max(requested)):
        if t in requested:
            chosen[t] = negative, velocity_plus, positive

    reports = []
    for name, (occupied, comparison), probe in (
        ("decline", early, decline), ("growth", late, growth),
    ):
        u, v = sorted((occupied, comparison))
        v_left, plus_left, _ = chosen[u]
        v_right, plus_right, _ = chosen[v]
        negative_at_comparison, _, positive_at_comparison = chosen[comparison]
        change = v_right - v_left
        envelope = np.maximum(v_left, v_right)
        mask = (probe > 0) & high_credit
        assert np.all(credit[mask] >= args.comparability*kappa*abs(response[mask]) - 1e-12)
        primary = -dot(mask * response, change)
        receiver_change = dot(receiver, change)
        outside = dot((~mask) * response, change)
        measured = dot(receiver + response, change)
        predicted = 2*dot(receiver, plus_right-plus_left) + total(receiver)*total(change)/n
        identity_error = max(abs(measured - predicted), abs(measured + primary - receiver_change - outside))
        assert identity_error < 1e-9

        retained = (
            (magnitude >= 0.001/scale) & (magnitude <= comparison_height)
            & (envelope <= comparison_height) & (credit <= args.relative_credit*sqrt(scale)*envelope)
            & (abs(change) >= args.comparability*magnitude) & (magnitude >= args.comparability*envelope)
        )
        retained[0] = False
        assert np.all(moderate_credit[retained])
        exterior = retained & (~mask) & (response*change > 0)
        high = credit >= args.comparability*kappa*magnitude
        high[0] = False
        at_comparison = negative_at_comparison == envelope
        high_comparison_bound = dot(bulk_credit, negative_at_comparison)/(args.comparability*kappa)
        high_comparison_contact = dot(high*magnitude, negative_at_comparison)
        high_comparison_motion = dot(response*(exterior & high & at_comparison), change)
        assert high_comparison_motion <= high_comparison_contact + 1e-9
        assert high_comparison_contact <= high_comparison_bound + 1e-9
        combined_at_comparison = negative_at_comparison + positive_at_comparison
        high_capped_contact = dot(magnitude*(moderate_credit & high), combined_at_comparison)
        combined_bound = high_comparison_bound + profile[comparison-a, 2]
        assert high_capped_contact <= combined_bound + 1e-9
        small_comparison = combined_at_comparison <= envelope / 4
        reports.append(dict(
            polarity=name, occupied=occupied, comparison=comparison, primary=primary,
            primary_retained=dot(response*(retained & mask & (response*change < 0)), -change),
            receiver_change=receiver_change, outside_change=outside,
            external_low=dot(response*(exterior & (~high)), change),
            external_high_at_occupied=dot(response*(exterior & high & (~at_comparison)), change),
            external_high_at_comparison=high_comparison_motion,
            high_exterior_small_comparison=dot(response*(exterior & high & small_comparison), change),
            high_capped_contact=high_capped_contact, combined_bound=combined_bound,
            identity_error=identity_error,
        ))
    return dict(order=order, T=scale, alpha=alpha, reports=reports)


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
    parser.add_argument("--split-factor", type=float, default=0.15)
    parser.add_argument("--distance-factor", type=float, default=2.0)
    args = parser.parse_args()
    if min(args.comparability, args.split_factor, args.distance_factor) <= 0:
        parser.error("use positive comparability, credit threshold and comparison distance")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
