"""Check the time-mode bounds on the original credited receiver."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import dct, dst


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def check(n, sign, eta, epsilon, upper, curvature_cutoff):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b - a
    kernel = ORBIT["kernel"](n, sign)
    multiplicity = np.full(len(sign), 2)
    multiplicity[[0, -1]] = 1
    offsets = np.full(len(sign), 4/(T*n))
    offsets[0] = 4

    def orbit(floor_offsets):
        z = np.zeros(len(sign))
        for t in range(b):
            phi = np.sqrt(z*z + floor_offsets)
            velocity = (kernel(phi) - z)/2
            yield t, z, phi, velocity
            z = z + velocity

    credit = np.zeros(len(sign))
    for t, z, phi, velocity in orbit(offsets):
        if t == a:
            initial = z
        if t > a:
            credit += (phi + z)/2
    terminal = z + velocity
    hinge = np.maximum(-terminal - np.abs(initial) - credit - eta*d/sqrt(n), 0)
    hinge[0] = 0
    active = hinge > 0
    counts = multiplicity[active]
    receiver = hinge[active] / (initial[active] - terminal[active])
    weight = counts * receiver
    states = np.empty((d+1, len(counts)))
    velocities = np.empty_like(states[:-1])
    transported = np.zeros_like(velocities)
    for t, z, phi, velocity in orbit(offsets):
        if t < a:
            continue
        states[t-a] = z[active]
        velocities[t-a] = velocity[active]
        if t > a:
            source = (phi + z)/2
            source[active] = 0
            transported[t-a-1] = kernel(source)[active]/2
    states[d] = terminal[active]

    affine = np.arange(d+1)[:, None]/d
    anchored = states - ((1-affine)*states[0] + affine*states[-1])
    sine_modes = dst(anchored[1:-1], type=1, norm="ortho", axis=0)
    cosine_modes = dct(velocities, type=2, norm="ortho", axis=0)
    source_modes = dct(transported, type=2, norm="ortho", axis=0)
    indices = np.arange(1, d)
    angles = np.pi*indices/(2*d)
    with_difference = (2*np.sin(angles))[:, None]
    power = cosine_modes[1:]**2 @ weight
    source_power = source_modes[1:]**2 @ weight
    relation_error = np.abs(cosine_modes[1:] - with_difference*sine_modes).max(initial=0)
    gradient = (np.diff(velocities, axis=0)**2).sum(axis=0) @ weight
    laplacian_error = abs(gradient - (with_difference[:, 0]**2) @ power)
    assert max(relation_error, laplacian_error) < 1e-10

    low = indices < epsilon*sqrt(T)
    high = indices > upper*sqrt(T)
    band = ~(low | high)
    low_bound = (np.pi*epsilon*sqrt(T)/d)**2 * ((anchored**2).sum(axis=0) @ weight)
    assert power[low].sum() <= low_bound + 1e-10
    if np.any(high):
        early_length = max(0, ceil(T/upper**2) - a)
        late = velocities.copy()
        late[:early_length] = 0
        early_power = (velocities[:early_length]**2).sum(axis=0) @ weight
        late_gradient = (np.diff(late, axis=0)**2).sum(axis=0) @ weight
        high_bound = (sqrt(early_power) + sqrt(late_gradient)/with_difference[high, 0].min())**2
        assert power[high].sum() <= high_bound + 1e-10

    radius = int(sqrt(T)/4)
    lag = 2*radius + 1
    mean_velocity = velocities.mean(axis=0)
    centered = velocities - mean_velocity
    reflection = np.concatenate((centered, centered[::-1]), axis=0)
    average = sum(np.roll(reflection, shift, axis=0)[:d] for shift in range(-radius, radius+1))/lag
    multiplier = np.sin(lag*angles)/(lag*np.sin(angles))
    average_modes = dct(average, type=2, norm="ortho", axis=0)[1:]
    reflection_error = np.abs(average_modes - multiplier[:, None]*cosine_modes[1:]).max(initial=0)
    actual_differences = states[lag:] - states[:-lag]
    box_error = np.abs(average[radius:d-radius] - (actual_differences/lag - mean_velocity)).max(initial=0)
    assert max(reflection_error, box_error) < 1e-10

    zero_offsets = np.zeros_like(offsets)
    zero_offsets[0] = 4
    negative = np.empty_like(states)
    for t, z, _, velocity in orbit(zero_offsets):
        if t >= a:
            negative[t-a] = np.maximum(-z[active], 0)
    negative[d] = np.maximum(-(z + velocity)[active], 0)
    negative_lag = negative[lag:] - negative[:-lag]
    negative_lag_energy = (negative_lag**2).sum(axis=0) @ weight

    curvature_coefficients = np.where(indices % 2, -2*sqrt(2/d)/np.tan(angles), 0)
    curvature = curvature_coefficients @ sine_modes
    direct_curvature = -2*anchored[1:-1].sum(axis=0)
    curvature_error = np.abs(curvature - direct_curvature).max(initial=0)
    assert curvature_error < 1e-10
    retain = indices <= curvature_cutoff
    short_curvature = curvature_coefficients[retain] @ sine_modes[retain]
    full_term = -(2/d**2) * ((counts*hinge[active]) @ curvature)
    short_term = -(2/d**2) * ((counts*hinge[active]) @ short_curvature)
    scale = sqrt(T)/d
    return dict(
        T=T, eta=eta, epsilon=epsilon, upper=upper, curvature_cutoff=curvature_cutoff,
        sites=int(counts.sum()), kinetic_scaled=float(scale*power.sum()),
        low_scaled=float(scale*power[low].sum()), band_scaled=float(scale*power[band].sum()),
        high_scaled=float(scale*power[high].sum()), exterior_band_scaled=float(scale*source_power[band].sum()),
        curvature_scaled=float(sqrt(T)*full_term), truncated_curvature_scaled=float(sqrt(T)*short_term),
        lag=lag, zero_floor_negative_lag_scaled=float(negative_lag_energy/(d*sqrt(T))),
        max_identity_error=float(max(relation_error, laplacian_error, curvature_error, reflection_error, box_error)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--epsilon", type=float, default=0.5)
    parser.add_argument("--upper", type=float, default=2)
    parser.add_argument("--curvature-cutoff", type=int, default=3)
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or args.eta <= 0:
        parser.error("supply field orders and a positive threshold")
    if not 0 < args.epsilon <= 1 or args.upper < 1 or args.curvature_cutoff < 1:
        parser.error("require 0 < epsilon <= 1, upper >= 1 and a positive curvature cutoff")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("supply target primes congruent to 1 modulo 4")
    parameters = (args.eta, args.epsilon, args.upper, args.curvature_cutoff)
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, orientation=1, **check(n, sign, *parameters))), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        for orientation in (1, -1):
            result = check(n, orientation*full_sign[:n//2+1], *parameters)
            print(json.dumps(dict(order=root*root, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
