"""Check the lag bound and finite cosine covariance on the actual orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import dct, fft, ifft


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def time_kernel(d, ell):
    angles = np.pi * np.minimum(np.arange(2*d), 2*d - np.arange(2*d)) / d
    triangle = ell - np.abs(np.arange(1 - ell, ell))
    cubed = np.convolve(np.convolve(triangle, triangle), triangle)
    radius = 3 * (ell - 1)
    padded = np.pad(cubed, 2)
    weights = np.zeros(2*d)
    for j in range(1, radius + 2):
        sine_coefficient = padded[radius + 2 + j - 1] - padded[radius + 2 + j + 1]
        weights += (sine_coefficient / j) * (np.cos(j * angles) - (-1)**j)
    weights /= weights.sum()
    assert weights.min() > -1e-12
    assert np.diff(weights[:d+1]).max() < 1e-12
    spectrum = fft(weights)
    assert np.abs(spectrum.imag).max() < 1e-12
    assert np.abs(spectrum[radius+2:d]).max() < 1e-12
    convolution = ifft(spectrum**2).real
    assert np.diff(convolution[:d+1]).max() < 1e-12
    return spectrum.real[:d], convolution


def verify_masks(activations, images, masks, eigenvalues, convolution, energies):
    d = len(activations)
    phi_coefficients = dct(activations, axis=0, norm="ortho") / sqrt(d)
    image_coefficients = dct(images, axis=0, norm="ortho") / sqrt(d)
    mode_differences = image_coefficients**2 - phi_coefficients**2
    results = []
    for weights in masks:
        active = weights > 0
        time_phi = activations[:, active]
        time_image = images[:, active]
        local_weights = weights[active]
        covariance = (
            ((time_image - time_image.mean(axis=0))**2).mean(axis=0)
            - ((time_phi - time_phi.mean(axis=0))**2).mean(axis=0)
        ) @ local_weights
        filtered = (eigenvalues[1:]**2) @ (mode_differences[1:, active] @ local_weights)
        lag_average = 0.0
        weighted_difference = 0.0
        largest_lag_excess = 0.0
        for h in range(1, d):
            differences = (time_image[h:] - time_image[:-h])**2 - (time_phi[h:] - time_phi[:-h])**2
            local_lags = differences @ local_weights
            prefix = np.r_[0, np.cumsum(local_lags)]
            largest_lag_excess = max(largest_lag_excess, np.ptp(prefix) - 2*energies[h])
            lag_average += prefix[-1] / d**2
            reflected_indices = 2*np.arange(d - h) + h + 1
            lag_weights = convolution[h] + convolution[reflected_indices]
            weighted_difference += (lag_weights @ local_lags) / d
        lag_error = max(abs(covariance - lag_average), abs(covariance - filtered - weighted_difference))
        energy_bound = 6 * (convolution[1:d] @ energies[1:d]) / d
        assert largest_lag_excess < 1e-10
        assert lag_error < 1e-10
        assert abs(covariance - filtered) < energy_bound + 1e-10
        results.append((covariance, filtered, energy_bound, lag_error))
    return results


def check_orbit(n, sign, eta, multiplier):
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    d = b - a
    ell = min(d//4, max(1, round(multiplier * sqrt(T))))
    eigenvalues, convolution = time_kernel(d, ell)
    offsets = np.full(len(sign), 4 / (T*n))
    offsets[0] = 4
    kernel = ORBIT["kernel"](n, sign)
    credit = np.zeros(len(sign))
    energies = np.zeros(b+1)

    def steps():
        z = np.zeros(len(sign))
        for t in range(b):
            phi = np.sqrt(z*z + offsets)
            image = kernel(phi)
            yield t, z, phi, image
            z = (z + image) / 2

    for t, z, phi, image in steps():
        energies[t] = ORBIT["sq"](z)
        if t == a:
            initial = z
        if t > a:
            credit += (phi + z) / 2
    terminal = (z + image) / 2
    energies[b] = ORBIT["sq"](terminal)
    raw = np.maximum(-terminal, 0) - np.abs(initial) - credit
    hinge = np.maximum(raw - eta*d/sqrt(n), 0)
    hinge[0] = 0
    receiver = np.zeros(len(sign))
    np.divide(hinge, -terminal + initial, out=receiver, where=hinge > 0)

    counts = np.full(len(sign), 2.0)
    counts[[0, -1]] = 1
    fixed_mask = np.zeros(len(sign), dtype=bool)
    stride = max(7, (len(sign) + 127)//128)
    fixed_mask[2::stride] = True
    selected = (receiver > 0) | fixed_mask
    activations = np.empty((d, np.count_nonzero(selected)))
    images = np.empty_like(activations)
    for t, z, phi, image in steps():
        if t >= a:
            activations[t-a] = phi[selected]
            images[t-a] = image[selected]
    measured, control = verify_masks(
        activations, images, [(counts * receiver)[selected], (counts * fixed_mask)[selected]],
        eigenvalues, convolution, energies,
    )
    covariance, filtered, energy_bound, error = measured
    return dict(
        T=T, eta=eta, ell=ell, time_modes=3*ell-2,
        receiver_sites=int(counts @ (receiver > 0)),
        covariance_scaled=covariance*sqrt(T), filtered_covariance_scaled=filtered*sqrt(T),
        lag_energy_error_bound_scaled=energy_bound*sqrt(T),
        max_identity_error=max(error, control[-1]),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--multiplier", type=float, default=1.0)
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or min(args.eta, args.multiplier) <= 0:
        parser.error("supply field orders and positive thresholds")
    for prime in args.primes:
        n, sign = ORBIT["field"](prime)
        result = check_orbit(n, sign, args.eta, args.multiplier)
        print(json.dumps(dict(order=prime, reflection=1, **result)), flush=True)
    for h in args.square_roots:
        full_sign = square_field_sign(h)
        n = len(full_sign)
        sign = full_sign[:n//2+1]
        for side in (1, -1):
            result = check_orbit(n, side*sign, args.eta, args.multiplier)
            print(json.dumps(dict(order=h*h, reflection=side, **result)), flush=True)


if __name__ == "__main__":
    main()
