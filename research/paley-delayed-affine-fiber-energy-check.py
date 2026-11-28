"""Compute the affine ratio profile of the actual clipped receiver form."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
CLIPPED = runpy.run_path(str(HERE / "paley-delayed-clipped-affine-groups-check.py"))
ORBIT = CLIPPED["ORBIT"]
full = CLIPPED["full"]


def affine_profile(p, n, u_hat, w_hat, squares, inverse, modes):
    indices = np.arange(1, n)
    profile = np.zeros(p, dtype=complex)
    col = squares[indices]
    reciprocal = inverse[(col - 1) % p]
    for start in range(0, len(indices), 64):
        rows = indices[start:start + 64]
        product = u_hat[rows, None] * u_hat[indices].conj()
        difference = (rows[:, None] - indices) % n
        for phase, coefficients in modes:
            product -= phase[rows, None] * coefficients[difference]
        entries = product * w_hat[difference].conj()
        ratios = ((squares[rows, None] - 1) * reciprocal) % p
        profile += np.bincount(ratios.ravel(), entries.real.ravel(), minlength=p)
        profile += 1j * np.bincount(ratios.ravel(), entries.imag.ravel(), minlength=p)
    return profile


def replay(p, eta, gamma, sigma, source_ceiling, high_band):
    n, sign = ORBIT["field"](p)
    scale, q, kernel, source, tail = CLIPPED["orbit"](n, sign, eta)
    energy = ORBIT["sq"](tail)
    if energy == 0:
        return dict(order=p, T=scale, tail_energy=0.0)

    # Form the original clipped weight and optionally keep its higher outputs.
    u, weight, _ = CLIPPED["clipped_weight"](n, scale, q, kernel, source, tail, gamma, sigma, source_ceiling)
    r = sqrt(energy)
    x = sqrt(n) * full(kernel(tail / r))
    if high_band > 0:
        weight = np.where(-x > high_band * r, weight, 0)
    clipped = float(np.dot(weight, x**2) / sqrt(n))

    full_generator = ORBIT["prime_field_generator"](p)
    powers = np.array([pow(full_generator, i, p) for i in range(p - 1)])
    squares = powers[::2]
    chi = np.full(p, -1, dtype=int)
    chi[0] = 0
    chi[squares] = 1
    inverse = np.zeros(p, dtype=np.int64)
    inverse[1:] = [pow(i, -1, p) for i in range(1, p)]

    length = min(max(1, isqrt(scale)), n // 2)
    u_hat = sqrt(n) * ifft(u)
    w_hat = sqrt(n) * ifft(weight)
    mark = np.zeros_like(tail)
    mark[0] = 1
    column = full(kernel(mark))
    averaged_output = np.zeros(n)
    modes = []
    for gap in range(1 - length, length):
        multiplier = 1 - abs(gap) / length
        pairs = u * np.roll(u, -gap)
        phase = np.exp((2j * np.pi / n) * ((gap * np.arange(n)) % n))
        modes.append((phase, multiplier * ifft(pairs)))
        averaged_output += n * multiplier * ifft(
            fft(pairs) * fft(column * np.roll(column, gap))
        ).real
    retained = clipped - float(np.dot(weight, averaged_output) / sqrt(n))
    profile = affine_profile(p, n, u_hat, w_hat, squares, inverse, modes)
    signed_value = np.dot(chi, profile)
    assert abs(signed_value - retained) < 1e-8

    ratios = np.arange(2, p)
    parameters = inverse[(1 - ratios) % p]
    additive_profile = np.zeros(p, dtype=complex)
    additive_profile[parameters] = profile[ratios]
    z = p * ifft(additive_profile)
    f = chi[(np.arange(p) * (np.arange(p) - 1)) % p]
    groups = fft(f)[1:] * z[1:] / p
    additive_value = profile[1] - z[0] / p + groups.sum()
    affine_energy = float(np.vdot(profile[2:], profile[2:]).real)
    additive_energy = float(np.vdot(z, z).real)
    assert abs(additive_value - retained) < 1e-8
    assert np.isclose(additive_energy, p * affine_energy, atol=1e-10, rtol=1e-10)

    eigen_masses = fft(profile[powers]) / (p - 1)
    eigen_energy = float(np.vdot(eigen_masses, eigen_masses).real)
    assert abs((p - 1) * eigen_masses[(p - 1) // 2] - retained) < 1e-8
    assert np.isclose((p - 1) * eigen_energy, affine_energy + abs(profile[1])**2, atol=1e-11)
    return dict(
        order=p, T=scale, high_band=high_band, tail_energy=energy,
        output_weight_square=float(np.dot(weight, weight)), clipped_value=clipped,
        retained_value=retained, affine_energy=affine_energy,
        max_affine_fiber=float(np.abs(profile[2:]).max()),
        additive_term_energy=float(np.vdot(groups, groups).real), eigen_energy=eigen_energy,
        signed_residual=float(abs(signed_value - retained)),
        additive_residual=float(abs(additive_value - retained)),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="+", type=int, required=True)
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--gamma", type=float, default=0.2)
    parser.add_argument("--sigma", type=float, default=0.05)
    parser.add_argument("--source-ceiling", type=float, default=4.0)
    parser.add_argument("--high-band", type=float, default=0.0)
    args = parser.parse_args()
    if min(args.eta, args.gamma, args.sigma, args.source_ceiling) <= 0 or args.high_band < 0:
        parser.error("use positive cutoffs and a nonnegative high-band threshold")
    for p in args.primes:
        row = replay(p, args.eta, args.gamma, args.sigma, args.source_ceiling, args.high_band)
        print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
