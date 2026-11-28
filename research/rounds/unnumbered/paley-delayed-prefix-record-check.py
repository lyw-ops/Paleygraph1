"""Replay the cumulative activation, prefix record and actual credited hinge."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
PERSISTENCE = runpy.run_path(str(HERE / "paley-delayed-persistent-endpoint-split-check.py"))
ORBIT = PERSISTENCE["ORBIT"]
trace, dot, sq, total = (PERSISTENCE[name] for name in ("trace", "dot", "sq", "total"))
square_field_sign = PERSISTENCE["square_field_sign"]


def states(n, floor, apply_k, last):
    state = np.zeros_like(floor)
    spectral_image = np.zeros_like(floor)
    for t in range(last+1):
        phi = np.sqrt(state**2+4*floor)
        positive, negative = (phi+state)/2, (phi-state)/2
        phi_image = apply_k(phi)
        velocity = (phi_image-state)/2
        velocity_image = (phi-total(phi)/n-spectral_image)/2
        velocity_plus = (velocity-total(velocity)/n+velocity_image)/2
        positive_image = (phi_image+spectral_image)/2
        rate = (positive_image+total(positive)/n)/2
        yield t, state, positive, negative, velocity, velocity_plus, rate
        state = state+velocity
        spectral_image = spectral_image+velocity_image


def replay(n, sign, eta, stride):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    last, m, q = b-1, b-a-1, (b-a)/sqrt(n)
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, end, _, _, summary, _, _ = trace(n, sign, scale, a, b, 1, apply_k)
    credit = summary[0]
    credit_mean = total(credit)/n
    transport_at_end = (apply_k(credit)+credit_mean)/2
    mark = np.zeros_like(floor)
    mark[0] = 1
    marked_column = apply_k(mark)
    charge = np.zeros_like(floor)
    transport = np.zeros_like(floor)
    hard_record = np.zeros_like(floor)
    exact_record = np.zeros_like(floor)
    frozen_record = np.zeros_like(floor)
    grid_record = np.zeros_like(floor)
    centered_record = np.zeros_like(floor)
    error_max = np.zeros_like(floor)
    state_error_max = np.zeros_like(floor)
    velocity_max = np.zeros_like(floor)
    record_gap_max = np.zeros_like(floor)
    frozen_difference = 0.0
    projection_residual = 0.0
    soft_residual = 0.0
    root_ramp_error = mass_ramp_error = 0.0
    for t, state, positive, negative, velocity, velocity_plus, rate in states(n, floor, apply_k, b):
        if t < a:
            continue
        if t == b:
            auxiliary_transport = transport+rate
            auxiliary_error = velocity_plus-initial_plus+total(negative)/n-initial_mass
            auxiliary_record = np.maximum(exact_record, auxiliary_transport-auxiliary_error-initial_v)
            auxiliary_gap = (charge+positive)/2-auxiliary_record
            auxiliary_floor_bound = np.sqrt((b-a)*floor)
            assert np.all(auxiliary_gap >= -1e-10)
            assert np.all(auxiliary_gap <= auxiliary_floor_bound+1e-10)
            corrected_tail = np.maximum(
                initial_v-abs(start)-auxiliary_transport+auxiliary_error-auxiliary_record-eta*q, 0,
            )
            corrected_tail[0] = 0
            break
        if t == a:
            start, initial_v, initial_plus = state, negative, velocity_plus
            initial_mass = total(negative)/n
            record_times = np.full(len(floor), a, dtype=int)
            contact_at_record = negative.copy()
        else:
            charge += positive
            transport += rate
        fraction = (t-a)/m
        error = velocity_plus-initial_plus+total(negative)/n-initial_mass
        error_max = np.maximum(error_max, abs(error))
        velocity_max = np.maximum(velocity_max, abs(velocity))
        reconstructed = initial_v-transport+charge/2+error
        projection_residual = max(projection_residual, float(np.max(abs(negative-reconstructed))))
        exact_record = np.maximum(exact_record, transport-error-initial_v)
        gap = charge/2-exact_record
        floor_budget = np.sqrt((t-a)*floor)
        assert np.all(gap >= -1e-10)
        soft_residual = max(soft_residual, float(np.max(gap-floor_budget)))
        record_gap_max = np.maximum(record_gap_max, gap)

        higher = transport > hard_record
        contact_at_record[higher] = negative[higher]
        record_times[higher] = t
        hard_record = np.maximum(hard_record, transport)
        reg = np.maximum(hard_record-initial_v, 0)
        hard_state = initial_v-transport+reg
        state_error_max = np.maximum(state_error_max, abs(negative-hard_state))
        assert np.all(abs(charge/2-reg) <= floor_budget+error_max+1e-10)
        assert np.all(abs(negative-hard_state) <= floor_budget+2*error_max+1e-10)

        root_difference = charge[0]-fraction*credit[0]
        mass_difference = total(charge)/n-fraction*credit_mean
        root_ramp_error = max(root_ramp_error, abs(root_difference))
        mass_ramp_error = max(mass_ramp_error, sqrt(n)*abs(mass_difference))
        frozen_transport = transport-(marked_column*root_difference+mass_difference)/2
        frozen_difference = max(frozen_difference, float(np.max(abs(transport[1:]-frozen_transport[1:]))))
        frozen_record = np.maximum(frozen_record, frozen_transport)
        centered_record = np.maximum(centered_record, transport-fraction*transport_at_end)
        if (t-a) % stride == 0 or t == last:
            grid_record = np.maximum(grid_record, transport)

    assert abs(soft_residual) < 1e-10 and projection_residual < 1e-9
    assert sqrt(sq(charge-credit)) < 1e-9
    assert sqrt(sq(transport-transport_at_end)) < 1e-9
    assert np.all(hard_record-grid_record <= stride*velocity_max+2*error_max+1e-10)
    assert np.all(contact_at_record[hard_record > initial_v]
                  <= state_error_max[hard_record > initial_v]+1e-10)
    drift = -transport+np.maximum(hard_record-initial_v, 0)
    assert np.all(np.maximum(drift, 0) <= np.maximum(-transport, 0)
                  + np.maximum(centered_record-initial_v, 0)+1e-10)
    assert np.all(np.maximum(-drift, 0) <= np.maximum(transport, 0)+1e-10)

    tail = np.maximum(np.maximum(-end, 0)-abs(start)-credit-eta*q, 0)
    tail[0] = 0
    assert np.all(corrected_tail >= tail-1e-10)
    assert np.all(corrected_tail-tail <= auxiliary_floor_bound+1e-10)
    assert np.all(abs(state-end) <= 1e-10)
    tail_errors = []
    for record, terminal in ((hard_record, transport), (frozen_record, frozen_transport), (grid_record, transport)):
        prediction = np.maximum(-terminal-np.maximum(record-initial_v, 0)-np.maximum(start, 0)-eta*q, 0)
        prediction[0] = 0
        tail_errors.append(sqrt(sq(tail-prediction)))
    record_gap_max[0] = state_error_max[0] = 0
    receiver_output = apply_k(tail)
    selected = (hard_record > initial_v) & (drift > 0) & (receiver_output < 0)
    selected[0] = False
    probe = np.where(selected, -receiver_output, 0)
    nested = 0.0
    if np.any(selected):
        for t, _, _, _, _, _, rate in states(n, floor, apply_k, last):
            if t > a:
                nested -= dot(probe*(record_times < t), rate)
    nested_residual = abs(dot(probe, drift+initial_v)-nested)
    assert nested_residual < 1e-9
    return dict(
        T=scale, projection_residual=projection_residual, soft_floor_residual=soft_residual,
        positive_debit_floor_gap=sqrt(sq(record_gap_max)), hard_state_error=sqrt(sq(state_error_max)),
        grid_record_error=sqrt(sq((hard_record-grid_record)*(mark == 0))),
        maximum_frozen_error=frozen_difference, marked_ramp_deviation=root_ramp_error,
        mass_ramp_deviation=mass_ramp_error, tail_energy=sq(tail), tail_norm_errors=tail_errors,
        corrected_tail_norm_error=sqrt(sq(tail-corrected_tail)),
        selected_suffix_sites=int(total(selected.astype(float))), nested_residual=nested_residual,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--grid-stride", type=int, default=3)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if args.eta <= 0 or args.grid_stride <= 0:
        parser.error("use a positive threshold and stride")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args.eta, args.grid_stride))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], args.eta, args.grid_stride)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
