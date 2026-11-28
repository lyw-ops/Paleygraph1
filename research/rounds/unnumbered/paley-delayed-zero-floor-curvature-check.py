"""Replay the velocity budget and zero-floor comparison on the actual receiver."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def run(n, sign, eta):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    d = b - a
    kernel = ORBIT["kernel"](n, sign)
    counts = np.full(len(sign), 2)
    counts[[0, -1]] = 1
    bulk_weight = 1 / (T * n)
    offsets = np.zeros((2, len(sign)))
    offsets[0, 1:] = 4 * bulk_weight
    offsets[:, 0] = 4
    z = np.zeros_like(offsets)
    state_sum = np.zeros_like(z)
    speed_squares = np.zeros_like(z)
    negative_zero_sum = np.zeros(len(sign))
    credit = np.zeros(len(sign))
    activation_sum = np.zeros(len(sign))
    image_sum = np.zeros(len(sign))
    square_change = np.zeros(len(sign))
    prefix_energy = [np.zeros(2)]
    early_weights = (a / (a + 1))**np.arange(a)
    early_weights /= early_weights.sum()
    early_mass = 0.0
    cross_floor_speed_loss = 0.0
    max_cross_floor_distance_sq = 0.0
    maximum_energy = 0.0
    for t in range(b):
        phi = np.sqrt(z*z + offsets)
        image = np.stack([kernel(row) for row in phi])
        velocity = (image - z) / 2
        if t < a:
            early_mass += early_weights[t] * (counts @ phi[0]) / (2*sqrt(n))
        if t == a:
            initial = z
            initial_positive = (phi[0] + z[0]) / 2
        if t >= a:
            state_sum += z
            speed_squares += velocity**2
            negative_zero_sum += np.maximum(-z[1], 0)
            activation_sum += phi[0]
            image_sum += image[0]
            square_change += image[0]**2 - phi[0]**2
        if t > a:
            credit += (phi[0] + z[0]) / 2
        z = z + velocity
        energy = (z*z) @ counts
        if t < a:
            prefix_energy.append(energy)
        maximum_energy = max(maximum_energy, float(energy[0]))
        cross_floor_speed_loss += ORBIT["sq"](velocity[0] - velocity[1])
        cross_floor_distance_sq = ORBIT["sq"](z[0] - z[1])
        max_cross_floor_distance_sq = max(max_cross_floor_distance_sq, cross_floor_distance_sq)
        assert cross_floor_speed_loss + cross_floor_distance_sq <= 2*(t+1)*(1 - 1/n)/T + 1e-10

    early = np.asarray(prefix_energy)
    early_deficit = 1 + (1 - 1/n)/T - early_mass**2
    assert early_deficit >= (early_weights @ early[:-1, 0])/(2*a) - 1e-10
    speed_bound = 2*d*early[a]/a**2 + (2/a)*early[1:a].sum(axis=0)
    speed_total = speed_squares @ counts
    assert np.all(speed_total <= speed_bound + 1e-10)

    threshold = eta * d / sqrt(n)
    hinge = np.maximum(-z[0] - np.abs(initial[0]) - credit - threshold, 0)
    hinge[0] = 0
    active = hinge > 0
    receiver = np.divide(hinge, initial[0] - z[0], where=active, out=np.zeros_like(hinge))
    weights = counts * receiver
    state_mean = state_sum / d
    activation_mean = activation_sum / d
    positive_mean = (activation_mean + state_mean[0]) / 2
    negative_mean = (activation_mean - state_mean[0]) / 2
    negative_zero = negative_zero_sum / d
    direct = weights @ (square_change/d - (image_sum/d)**2 + activation_mean**2)
    curvature = (d-1)*(initial + z) - 2*(state_sum - initial)
    velocity_variance = (speed_squares/d - ((z-initial)/d)**2) @ weights
    overlap = 4 * (weights @ (positive_mean * negative_mean - bulk_weight))
    original_curvature = -(2/d**2) * ((counts * hinge) @ curvature[0])
    exact = overlap + 2*velocity_variance[0] + original_curvature
    assert abs(exact - direct) < 1e-10

    mixed_overlap = (4/d) * (weights @ ((credit + initial_positive) * negative_zero))
    zero_curvature = -(2/d**2) * ((counts * hinge) @ curvature[1])
    mixed = mixed_overlap + 2*velocity_variance[1] + zero_curvature
    distance = sqrt(2*b/T)
    difference = (
        4*sqrt(weights @ positive_mean**2) * (distance + sqrt(1/T))
        + 4*bulk_weight*weights.sum()
        + (2/d)*(sqrt(speed_total[0]) + sqrt(speed_total[1]))*distance
        + (8/d)*sqrt(ORBIT["sq"](hinge))*distance
    )
    assert abs(direct - mixed) <= difference + 1e-10

    occupation = np.maximum(-2*state_mean[0] - credit - threshold, 0) * active
    occupation_zero = np.maximum(2*negative_zero - credit - threshold, 0) * active
    occupation_diff = sqrt(ORBIT["sq"](occupation - occupation_zero))
    assert occupation_diff <= 2*(distance + sqrt(1/T) + sqrt(ORBIT["sq"](positive_mean*active))) + 1e-10
    return dict(
        T=T, eta=eta, sites=int(counts @ active), maximum_energy_scaled=maximum_energy/sqrt(T),
        early_energy_scaled=float(early[:, 0].max()/sqrt(T)), speed_total_scaled=float(speed_total[0]/sqrt(T)),
        early_weighted_mass=early_mass,
        covariance_scaled=sqrt(T)*direct, overlap_scaled=sqrt(T)*overlap,
        velocity_term_scaled=2*sqrt(T)*velocity_variance[0], curvature_term_scaled=sqrt(T)*original_curvature,
        mixed_covariance_scaled=sqrt(T)*mixed, exact_curvature_error=float(abs(exact-direct)),
        occupation_squared_scaled=ORBIT["sq"](occupation)/sqrt(T),
        occupation_zero_squared_scaled=ORBIT["sq"](occupation_zero)/sqrt(T),
        max_cross_floor_distance_squared=max_cross_floor_distance_sq,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or args.eta <= 0:
        parser.error("supply field orders and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("prime orders must be congruent to 1 modulo 4")
    for prime in args.primes:
        n, sign = ORBIT["field"](prime)
        print(json.dumps(dict(order=prime, orientation=1, **run(n, sign, args.eta))), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        for orientation in (1, -1):
            result = run(n, orientation * full_sign[:n//2+1], args.eta)
            print(json.dumps(dict(order=root*root, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
