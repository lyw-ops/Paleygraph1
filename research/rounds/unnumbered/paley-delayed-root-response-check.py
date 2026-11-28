"""Replay the root response on the near-zero space left by pooled observation."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.linalg import eigh, null_space


CERT = runpy.run_path(str(Path(__file__).with_name("paley-delayed-common-support-gap-certificate.py")))
ORBIT = CERT["ORBIT"]


def orbit(n, sign, T):
    b = 4 * T
    apply = ORBIT["kernel"](n, sign)
    weights = np.full(len(sign), 1 / (T * n))
    weights[0] = 1
    states = [np.zeros(len(sign))]
    for _ in range(b):
        z = states[-1]
        states.append((z + apply(np.sqrt(z * z + 4 * weights))) / 2)
    states = np.array(states)
    amplitudes = np.sqrt(states[:-1] ** 2 + 4 * weights)
    slopes = states[:-1] / amplitudes
    attenuation = 2 * np.sqrt(weights) / amplitudes
    return states, amplitudes, slopes, attenuation, np.sqrt(weights)


def residual_space(n, sign, sigma, T, a, b, heights, g):
    coords = np.arange(len(sign))
    weights = np.full(len(sign), sqrt(2))
    weights[[0, -1]] = 1
    fourier = np.cos(2 * np.pi * np.outer(coords, coords) / n) * np.outer(weights, weights) / sqrt(n)
    favorable = fourier[:, sign == sigma]
    if not favorable.shape[1]:
        return favorable, 0, 0
    lag = T
    masks = [g[a:b].mean(0) < heights, g[a:b - lag].mean(0) < heights, g[a + lag:b].mean(0) < heights]
    for mask in masks:
        mask[0] = False
    original, front, back = masks
    added = (front | back) & ~original
    base = weights[original]
    sampled = favorable[original]
    if len(base):
        means = (base @ sampled) / (base @ base)
        sampled = sampled - np.outer(base, means)
    else:
        new = weights[added]
        means = (new @ favorable[added]) / (new @ new) if len(new) else np.zeros(favorable.shape[1])
    values, modes = eigh(sampled.T @ sampled, subset_by_value=(-0.1, T**(-7 / 4)))
    low = favorable @ modes
    if not len(values):
        return low, 0, int(added.sum())
    additional = (favorable[added] - np.outer(weights[added], means)) @ modes
    return low @ null_space(additional, rcond=1e-10), len(values), int(added.sum())


def root_response(n, sign, a, states, slopes, attenuation, floor, basis):
    b = len(slopes)
    count = basis.shape[1]
    multiplicity = np.full(len(sign), sqrt(2))
    multiplicity[[0, -1]] = 1
    dc = multiplicity / sqrt(n)
    r = basis / (b - a)
    root = np.zeros((b, count))
    bulk = np.zeros(count)
    for t in range(b - 1, -1, -1):
        raw = r / multiplicity[:, None]
        even = np.concatenate((raw, raw[-2:0:-1]), axis=0)
        kr = np.fft.irfft(sign[:, None] * np.fft.rfft(even, axis=0), n=n, axis=0)[:len(sign)]
        kr *= multiplicity[:, None]
        damped_kr = attenuation[t, :, None] * kr
        root[t] = damped_kr[0]
        bulk += (multiplicity[1:] * floor[1:]) @ damped_kr[1:]
        mr = slopes[t, :, None] * kr
        r = (r + mr - np.outer(dc, dc @ mr)) / 2
        if t > a:
            r += basis / (b - a)
    target = basis.T @ (multiplicity * states[a + 1:].mean(0))
    reconstructed = root.sum(axis=0) + bulk
    np.testing.assert_allclose(reconstructed, target, atol=2e-10, rtol=0)
    assert np.linalg.norm(bulk)**2 <= 2 * b * np.sum(floor[1:]**2 * multiplicity[1:]**2) + 1e-10
    root_norm = np.linalg.norm(root, ord=2)
    beta = np.minimum(1, (b - np.arange(b)) / (b - a))
    assert np.linalg.norm(root / np.sqrt(beta[:, None]), ord=2)**2 <= 2 + 1e-10
    length = isqrt(b - a)
    assert np.linalg.norm(root[-length:].sum(axis=0))**2 <= length * (length + 1) / (b - a) + 1e-10
    return dict(actual_energy=float(target @ target), root_energy=float(root.sum(axis=0) @ root.sum(axis=0)),
                bulk_energy=float(bulk @ bulk), root_time_gain_squared=float(root_norm**2),
                replay_residual=float(np.max(np.abs(target - reconstructed))))


def replay(label, n, sign, kappa):
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    states, amplitudes, slopes, attenuation, floor = orbit(n, sign, T)
    height = sqrt(kappa / (T * n))
    for sigma in (1, -1):
        activations = (amplitudes + sigma * states[:-1]) / 2
        basis, low_dim, new_dim = residual_space(n, sign, sigma, T, a, b, height, activations)
        diagnostic = root_response(n, sign, a, states, slopes, attenuation, floor, basis) if basis.shape[1] else {}
        print(json.dumps(dict(field=label, T=T, sign=sigma, kappa=kappa, near_zero_dim=low_dim,
                              added_orbits=new_dim, residual_dim=basis.shape[1], **diagnostic)), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[401, 997, 1597, 4093, 8209])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[19, 31])
    parser.add_argument("--kappa", type=int, default=1)
    args = parser.parse_args()
    if args.kappa <= 0:
        parser.error("expected a positive height parameter")
    for p in args.primes:
        if not ORBIT["prime"](p):
            parser.error(f"expected a prime congruent to 1 mod 4, got {p}")
        n, sign = ORBIT["field"](p)
        replay(str(p), n, sign, args.kappa)
    for root in args.square_roots:
        sign = CERT["square_field_sign"](root)
        n = len(sign)
        replay(f"{root}^2", n, sign[:n // 2 + 1], args.kappa)


if __name__ == "__main__":
    main()
