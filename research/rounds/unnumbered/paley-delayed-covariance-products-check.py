"""Replay the prime-field product identities on the positive-floor orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import dct, fft, ifft


TEMPORAL = runpy.run_path(str(Path(__file__).with_name("paley-delayed-temporal-modes-check.py")))
ORBIT = TEMPORAL["ORBIT"]


def expand_even(values):
    return np.concatenate((values, values[..., -2:0:-1]), axis=-1)


def filtered_orbit(p, eta):
    n, sign = ORBIT["field"](p)
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    d = b - a
    ell = min(d // 4, max(1, round(sqrt(T))))
    eigenvalues, _ = TEMPORAL["time_kernel"](d, ell)
    kernel = ORBIT["kernel"](n, sign)
    offsets = np.full(len(sign), 4 / (T * n))
    offsets[0] = 4
    z = np.zeros(len(sign))
    credit = np.zeros_like(z)
    activations = []
    for t in range(b):
        phi = np.sqrt(z * z + offsets)
        if t == a:
            initial = z
        if t >= a:
            activations.append(phi)
        if t > a:
            credit += (phi + z) / 2
        z = (z + kernel(phi)) / 2
    hinge = np.maximum(-z - np.abs(initial) - credit - eta * d / sqrt(n), 0)
    hinge[0] = 0
    receiver = np.divide(hinge, -z + initial, out=np.zeros_like(z), where=hinge > 0)
    assert np.all((0 <= receiver) & (receiver <= 1))
    fixed = np.where(np.arange(len(sign)) % 3 == 1, 0.75, 0.25)
    fixed[0] = 0

    active = slice(1, 3 * ell - 1)
    coefficients = dct(activations, axis=0, norm="ortho") / sqrt(d)
    weighted = eigenvalues[active, None] * coefficients[active]
    images = np.stack([kernel(mode) for mode in weighted])
    return T, expand_even(weighted), expand_even(images), expand_even(receiver), expand_even(fixed)


def check_products(p, eta):
    T, weighted, images, receiver, fixed = filtered_orbit(p, eta)
    generator = ORBIT["prime_field_generator"](p)
    units = np.array([pow(generator, j, p) for j in range(p - 1)])
    squares = units[::2]
    chi = np.full(p, -1)
    chi[0], chi[squares] = 0, 1
    residues = np.arange(p)
    nonzero = residues[1:]
    inverse = np.r_[0, [pow(int(h), -1, p) for h in nonzero]]
    phase = np.exp(2j * np.pi * residues / p)
    shifted = (nonzero[:, None] + residues) % p
    products = nonzero[:, None] * residues % p
    quotients = inverse[nonzero, None] * nonzero % p

    kloosterman_bins = (nonzero + inverse[nonzero]) * inverse[4] % p
    kloosterman = p * ifft(np.bincount(kloosterman_bins, minlength=p))
    factors = phase[-products * inverse[2] % p] * kloosterman[products]
    factors[:, 0] = -1
    complete_sums = p * ifft(chi[residues] * chi[shifted], axis=1)
    character_error = np.max(np.abs(complete_sums - factors))
    assert character_error < 1e-10
    assert np.max(np.abs(kloosterman[1:])) <= 2 * sqrt(p) + 1e-10

    convolution = phase[nonzero[:, None] * inverse[(1 - units) % p] % p]
    convolution[:, 0] = 0
    largest_eigenvalue = np.max(np.abs(fft(convolution, axis=1)))
    assert largest_eigenvalue <= 2 * sqrt(p) + 1e-10

    positions = ifft(weighted, axis=1, norm="ortho")
    spectral_covariance = positions.T @ positions.conj()
    character_indices = np.arange(len(squares))
    differences = (character_indices - character_indices[:, None]) % len(squares)
    delta = (squares - squares[:, None]) % p
    non_diagonal = delta != 0
    spatial_ratios = (squares - 1) * inverse[delta] % p
    multiplier = chi[(1 - squares) % p]
    mode_difference = (images**2 - weighted**2).sum(axis=0)
    results = {}
    for label, mask in (("actual", receiver), ("control", fixed)):
        D = spectral_covariance * ifft(mask)[differences]
        debit = D.sum().real
        covariance = mode_difference @ mask
        matrix_covariance = (multiplier @ D @ multiplier).real - debit
        matrix_error = abs(covariance - matrix_covariance)
        assert matrix_error < 1e-10

        D[0, :] = D[:, 0] = 0
        padded = np.zeros((p, p), dtype=complex)
        padded[np.ix_(squares, squares)] = D
        E = fft(ifft(padded, axis=1, norm="ortho"), axis=0, norm="ortho")
        trace = E.trace().real
        A = fft(E[residues, shifted], axis=1)
        grouped = phase[-nonzero] @ A[(nonzero - 1)[:, None], quotients]
        ratios = spatial_ratios[non_diagonal]
        entries = D[non_diagonal]
        bins = np.bincount(ratios, weights=entries.real, minlength=p).astype(complex)
        bins += 1j * np.bincount(ratios, weights=entries.imag, minlength=p)
        direct = p * ifft(bins)[1:]
        product_error = np.max(np.abs(grouped - direct))
        contributions = phase[-nonzero * inverse[2] % p] * kloosterman[1:] * grouped / p
        reconstructed = (1 + 1 / p) * trace - E[0, 0].real - debit + contributions.real.sum()
        formula_error = abs(reconstructed - covariance)
        assert product_error < 1e-10 and formula_error < 1e-10
        assert np.max(np.abs(grouped)) <= 2 * sqrt(p) * trace + 1e-10
        assert np.max(np.abs(contributions)) <= 4 * trace + 1e-10
        results[label] = dict(
            sites=int(np.count_nonzero(mask)), trace=trace, covariance_scaled=covariance * sqrt(T),
            max_product_term=np.max(np.abs(contributions)),
            max_identity_error=max(matrix_error, product_error, formula_error),
        )
    return dict(p=p, T=T, eta=eta, character_error=character_error, **results)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="+", help="small primes congruent to 1 modulo 4")
    parser.add_argument("--eta", type=float, default=0.005)
    args = parser.parse_args()
    if args.eta <= 0 or not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("supply target primes and a positive receiver threshold")
    for p in args.primes:
        print(json.dumps(check_products(p, args.eta)), flush=True)


if __name__ == "__main__":
    main()
