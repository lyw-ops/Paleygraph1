"""Check the activation acceleration budget and the exterior velocity comparison."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def check(n, sign, eta):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    d = b - a
    kernel = ORBIT["kernel"](n, sign)
    sq = ORBIT["sq"]
    counts = np.full(len(sign), 2)
    counts[[0, -1]] = 1
    offsets = np.full(len(sign), 4 / (T * n))
    offsets[0] = 4

    def steps():
        z = np.zeros(len(sign))
        for t in range(b):
            phi = np.sqrt(z*z + offsets)
            v = (kernel(phi) - z) / 2
            yield t, z, phi, v
            z = z + v

    credit = np.zeros(len(sign))
    for t, z, phi, v in steps():
        if t == a:
            initial = z
        if t > a:
            credit += (phi + z) / 2
    terminal = z + v
    hinge = np.maximum(-terminal - np.abs(initial) - credit - eta*d/sqrt(n), 0)
    hinge[0] = 0
    active = hinge > 0
    weights = counts[active] * hinge[active] / (initial[active] - terminal[active])
    receiver_counts = counts[active]
    local_plus, local_velocity = [], []
    projected_plus, exterior_transport = [], []
    lag_budget = 0.0
    projection_debit = 0.0
    acceleration = 0.0
    for t, z, phi, v in steps():
        if t < a:
            continue
        plus = (phi + z) / 2
        local_plus.append(plus[active])
        local_velocity.append(v[active])
        if t == a:
            initial_speed = sq(v)
        else:
            speed_change = sq(v - previous_v)
            constant_change = (counts @ (phi - previous_phi))**2 / n
            lag_budget += speed_change + constant_change / 2
            projection_debit += speed_change + constant_change / 4
            projected_plus.append((plus[active] - counts @ plus / n - kernel(plus)[active]) / 2)
            exterior = plus.copy()
            exterior[active] = 0
            exterior_transport.append(kernel(exterior)[active])
        if t >= a + 2:
            acceleration += sq(plus - 2*previous_plus + preceding_plus)
        preceding_plus = previous_plus if t > a else None
        previous_phi, previous_plus, previous_v = phi, plus, v
    assert lag_budget <= initial_speed + 1e-10
    assert acceleration <= 8*initial_speed + 1e-10

    plus_window = np.asarray(local_plus)
    velocity = np.asarray(local_velocity)
    projected = np.asarray(projected_plus)
    transport = np.asarray(exterior_transport)
    positive_derivatives = np.diff(plus_window, axis=0)
    subtracted = velocity[:-1] + projected - positive_derivatives
    assert (subtracted**2).sum(axis=0) @ weights <= projection_debit + 1e-10
    assert abs((plus_window[1:].sum(axis=0) - credit[active])).max(initial=0) < 1e-10

    charge_sq = credit[active]**2 @ receiver_counts
    derivative_energy = (positive_derivatives[1:]**2).sum(axis=0) @ receiver_counts
    activation_energy = (plus_window[1:]**2).sum(axis=0) @ receiver_counts
    h_derivative = min(d-2, max(2, round(T**(3/16))))
    h_value = min(d-2, max(2, round(T**(3/20))))
    assert derivative_energy <= 4*charge_sq/h_derivative**2 + 4*h_derivative**2*acceleration + 1e-10
    assert activation_energy <= 4*charge_sq/h_value + 16*h_value**4*acceleration + 1e-10
    total_variation_sq = np.abs(velocity).sum(axis=0)**2 @ weights
    displacement_sq = velocity.sum(axis=0)**2 @ weights
    h_velocity = max(1, round(T**(3/8)))
    assert (velocity**2).sum(axis=0) @ weights <= total_variation_sq/h_velocity + 4*h_velocity**2*initial_speed + 1e-10

    def variance(data):
        return float(((data - data.mean(axis=0))**2).mean(axis=0) @ weights)

    return dict(
        T=T, eta=eta, sites=int(receiver_counts.sum()), lag_budget=lag_budget,
        initial_speed_squared=initial_speed, second_difference_energy=acceleration,
        receiver_positive_activation_energy=float(activation_energy),
        receiver_positive_derivative_energy=float(derivative_energy),
        receiver_total_variation_squared=float(total_variation_sq),
        receiver_displacement_squared=float(displacement_sq),
        velocity_variance_scaled=sqrt(T)*variance(velocity),
        projection_variance_scaled=sqrt(T)*variance(projected),
        exterior_variance_quarter_scaled=sqrt(T)*variance(transport)/4,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or args.eta <= 0:
        parser.error("supply field orders and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("supply primes congruent to 1 modulo 4")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, orientation=1, **check(n, sign, args.eta))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            result = check(n, orientation*sign[:n//2+1], args.eta)
            print(json.dumps(dict(order=root*root, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
