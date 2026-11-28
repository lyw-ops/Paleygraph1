"""Replay interior occupation and the projected endpoint flux on fixed outputs."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
PERSISTENCE = runpy.run_path(str(HERE / "paley-delayed-persistent-endpoint-split-check.py"))
ORBIT = PERSISTENCE["ORBIT"]
trace, dot, sq, total = (PERSISTENCE[name] for name in ("trace", "dot", "sq", "total"))
square_field_sign = PERSISTENCE["square_field_sign"]


def select_outputs(n, sign, scale, a, b, apply_k, args):
    width = args.block or int(scale**(7/16))
    average_width = max(1, int(0.75*sqrt(scale)))
    if max(width, average_width) > (b-a)//2:
        raise ValueError("endpoint block is too long for this field")
    floor, start, _, _, end, early, late, summary, _, _ = trace(
        n, sign, scale, a, b, max(width, average_width), apply_k,
    )
    early_average = np.mean([row[2] for row in early[:average_width]], axis=0)
    early, late = early[:width], late[-width:]
    early_floor = np.minimum.reduce([row[2] for row in early])
    early_ceiling = np.maximum.reduce([row[2] for row in early])
    late_floor = np.minimum.reduce([row[2] for row in late])
    late_ceiling = np.maximum.reduce([row[2] for row in late])
    maximum = np.maximum(early_ceiling, late_ceiling)
    gain = np.maximum(late_floor-early_ceiling, 0)
    decline = np.minimum(early_average, np.maximum(early_floor-late_ceiling, 0))
    credit = summary[0]
    mean_negative = summary[1]/(b-a-1)
    source_mask = credit <= (b-a-1)*args.credit_cap*scale**(-3/4)
    source_mask[0] = False
    source_floor = max(0.001/scale, np.nextafter(sqrt(floor[-1]), np.inf))
    gain = np.where(source_mask & (gain >= source_floor), gain, 0)
    decline = np.where(source_mask & (decline >= source_floor), decline, 0)
    q = (b-a)/sqrt(n)
    error = (
        np.maximum.reduce([abs(row[0]-start) for row in early])
        + np.maximum.reduce([abs(row[0]+row[3]-end) for row in late])
        + np.maximum.reduce([abs(row[3]) for row in late]) + 2*np.sqrt(floor)
    )
    tail = np.maximum(np.maximum(-end, 0)-abs(start)-credit-args.eta*q, 0)
    tail[0] = 0
    receiver = np.where((gain > 0) & (tail > args.level*q), np.maximum(tail-error, 0), 0)
    y = apply_k(receiver)
    alpha = total(receiver)/scale
    height = args.band_factor*alpha**2*q
    band = ((maximum <= height) & (abs(y) <= height) & (abs(y) >= 0.001/scale)
            & (credit <= args.relative_credit*sqrt(scale)*maximum)
            & (abs(y) >= args.comparability*maximum))
    gain_weight = np.where(band & (y < 0) & (gain >= args.comparability*abs(y)), -y, 0)
    decline_weight = np.where(band & (y > 0) & (decline >= args.comparability*abs(y)), y, 0)
    return floor, width, credit, mean_negative, maximum, receiver, gain, decline, gain_weight, decline_weight


def replay(n, sign, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    m = b-a-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, width, credit, mean_v, maximum, receiver, gain, decline, gain_w, decline_w = select_outputs(
        n, sign, scale, a, b, apply_k, args,
    )
    cutoff = args.split_factor*scale**(1/12)
    low_debit = credit <= cutoff*maximum
    low = low_debit & ((gain_w > 0) | (decline_w > 0))
    has_low = np.any(low)
    high = np.stack([gain_w*~low_debit, decline_w*~low_debit])
    any_high = np.any(high, axis=0)
    projected = np.stack([(w-total(w)/n-apply_k(w))/2 for w in high])
    rarity = scale**(-1/36)
    rare_counts = np.zeros(len(sign), dtype=int)

    state = np.zeros_like(floor)
    phi = 2*np.sqrt(floor)
    v = apply_k(phi)/2
    negative = phi/2
    profiles = np.empty((m, 2, 3))
    projected_prefixes = np.empty((m, 2))
    prefix = np.zeros(2)
    sums = np.zeros((2, len(sign)))
    squares = np.zeros(2)
    speed_energy = curvature_energy = mass_difference_energy = 0.0
    positive_energy = positive_curvature = projected_residual = peak_energy = 0.0
    root_time = np.empty(m)
    exterior_mass = np.empty(m)
    previous_low = None
    previous_low_diff = None
    for t in range(b-1):
        next_state = state+v
        next_phi = np.sqrt(next_state**2+4*floor)
        next_u = (next_phi+next_state)/2
        next_v_act = (next_phi-next_state)/2
        next_v = (apply_k(next_phi)-next_state)/2
        peak_energy = max(peak_energy, sq(next_state))
        if t == a:
            baseline = np.array([dot(probe, negative) for probe in projected])
            original_contact = np.array([dot(w, negative) for w in high])
        if t >= a:
            index = t-a
            rare_counts += any_high & (abs(next_state) > rarity*maximum)
            root_time[index] = next_u[0]
            exterior_mass[index] = total(next_u*~low)/sqrt(n)
            for k, (w, probe) in enumerate(zip(high, projected)):
                prefix[k] += dot(probe, next_u)
                profiles[index, k] = dot(w, next_v_act), dot(w, abs(next_state)), dot(w, next_u)
                projected_residual = max(projected_residual, abs(dot(probe, next_v_act)-baseline[k]-prefix[k]))
            projected_prefixes[index] = prefix
            speed_energy += sq(v)
            curvature_energy += sq(next_v-v)
            mass_difference_energy += total(next_phi-phi)**2/n
            if has_low:
                inner = next_u*low
                positive_energy += sq(inner)
                if previous_low is not None:
                    diff = inner-previous_low
                    if previous_low_diff is not None:
                        positive_curvature += sq(diff-previous_low_diff)
                    previous_low_diff = diff
                previous_low = inner
                outside_state = np.where(~low, np.maximum(next_state, 0), 0)
                outside_state[0] = 0
                exterior = apply_k(outside_state)/2
                for k, row in enumerate((low*(next_v_act-negative+exterior), low*(v-exterior))):
                    squares[k] += sq(row)
                    sums[k] += row
        state, phi, v, negative = next_state, next_phi, next_v, next_v_act

    peak_energy = max(peak_energy, sq(state+v))
    assert projected_residual < 1e-8
    centered_error = np.maximum(squares-np.array([sq(row) for row in sums])/m, 0)
    fraction = total(low.astype(float))/n
    root_column = np.zeros_like(floor)
    root_column[0] = 1
    root_norm_sq = sq(low*apply_k(root_column))
    constant_loss = fraction*np.sum((exterior_mass-exterior_mass.mean())**2)
    mark_loss = root_norm_sq*np.sum((root_time-root_time.mean())**2)
    unmarked_overlap = dot(credit, mean_v)-credit[0]*mean_v[0]
    assert unmarked_overlap <= 4*peak_energy+2*m/scale+1e-8
    components = positive_energy+curvature_energy+mass_difference_energy+constant_loss+mark_loss+m/scale
    assert centered_error[0] <= 8*components+1e-8
    assert centered_error[1] <= 8*components+1e-8
    block = max(2, int(scale**(11/60)))
    assert positive_energy <= 32*(sq(credit*low)/block+block**4*positive_curvature)+1e-8

    edge = min(m, ceil(scale**(11/12)))
    close = min(m, ceil(scale**(49/96)))
    reports = []
    for k, (w, source) in enumerate(zip(high, (gain, decline))):
        pos = profiles[:, k, 0]
        average_bound = unmarked_overlap/(cutoff*args.comparability)
        assert pos.mean() <= average_bound+1e-8
        abs_bound = average_bound+dot(w, credit)/m
        assert profiles[:, k, 1].mean() <= abs_bound+1e-8
        frequent = (w > 0) & (rare_counts > rarity*m)
        rarity_bound = profiles[:, k, 1].mean()/(args.comparability*rarity**2)
        assert sq(maximum*frequent) <= rarity_bound+1e-8
        if k == 0:
            index = m-edge+int(np.argmin(pos[-edge:]))
            flux = projected_prefixes[-1, k]-projected_prefixes[index, k]
            full_contact = pos[-1]
            near_charge = profiles[-close:, k, 2].sum()
        else:
            index = int(np.argmin(pos[:edge]))
            flux = projected_prefixes[index, k]
            full_contact = original_contact[k]
            near_charge = profiles[:close, k, 2].sum()
        near_bound = (2*peak_energy*(1+close/width)+2*close/scale)/args.comparability
        assert near_charge <= near_bound+1e-8
        reports.append(dict(
            row=("gain", "decline")[k], sites=int(total((w > 0).astype(float))),
            pairing=dot(w, source), full_contact=full_contact, interior_contact=pos[index],
            mean_absolute_state=float(profiles[:, k, 1].mean()), flux=flux,
            frequent_sites=int(total(frequent.astype(float))),
            near_occupation=near_charge, full_occupation=dot(w, credit),
        ))
    return dict(
        T=scale, endpoint_width=width, interior_layer=edge, nearby_width=close,
        receiver_energy=sq(receiver), centered_errors=centered_error.tolist(),
        low_sites=int(total(low.astype(float))), low_positive_energy=positive_energy,
        velocity_energy=speed_energy, projected_residual=projected_residual, high=reports,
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
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.comparability <= 1 or args.level < 0:
        parser.error("use comparability in (0, 1] and a nonnegative receiver level")
    if min(args.eta, args.credit_cap, args.relative_credit, args.split_factor, args.band_factor) <= 0:
        parser.error("use positive thresholds and factors")
    if args.block is not None and args.block <= 0:
        parser.error("use a positive block width")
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
