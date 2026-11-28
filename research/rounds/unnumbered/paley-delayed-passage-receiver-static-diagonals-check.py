"""Replay the capped representative and complete physical-diagonal multipliers."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


NEARBY = runpy.run_path(str(Path(__file__).with_name(
    "paley-delayed-passage-receiver-nearby-time-modes-check.py"
)))
ORBIT, states, full, select_outputs = (NEARBY[name] for name in ("ORBIT", "states", "full", "select_outputs"))


def check_diagonals(sign, mask, prime):
    n = len(sign)
    indices = np.arange(n)
    kernel = fft.ifft(sign).real
    centered = mask-mask.mean()
    mask_spectrum = fft.fft(centered)
    small = n <= 1000
    offsets = np.arange(n) if small else np.unique(np.r_[0:5, n//3, n//2, n-2:n])
    modes = np.unique(np.r_[0:5, n//3, n//2, n-2:n])
    products = sign*sign[(modes[:, None]-indices) % n]
    expected_norm = (n-2)/n
    square_sums = np.sum(abs(fft.ifft(products, axis=1))**2, axis=1)
    square_error = np.max(abs(square_sums-np.where(modes == 0, (n-1)/n, expected_norm)))
    multiplier_error = diagonal_error = diagonal_energy = upper = 0.0
    sample_rows = np.unique(np.r_[0:4, n//3, n//2, n-1])
    for d in offsets:
        multiplier = fft.fft(kernel*np.roll(kernel, -d))
        direct = products @ np.exp(2j*np.pi*((d*indices) % n)/n)/n
        multiplier_error = max(multiplier_error, np.max(abs(multiplier[modes]-direct)))
        multiplier_error = max(multiplier_error, abs(multiplier[0]-(int(d == 0)-1/n)))
        upper = max(upper, np.max(abs(multiplier[1:]))*n/sqrt(prime))
        row = fft.ifft(multiplier*mask_spectrum).real
        entries = kernel[(sample_rows[:, None]-indices) % n]
        shifted = kernel[(sample_rows[:, None]+d-indices) % n]
        diagonal_error = max(diagonal_error, np.max(abs(row[sample_rows]-(entries*shifted) @ centered)))
        diagonal_energy += np.dot(row, row)
    frobenius_error = abs(diagonal_energy-expected_norm*np.dot(centered, centered)) if small else None
    assert max(multiplier_error, diagonal_error, square_error, frobenius_error or 0.0) < 1e-10
    assert upper <= 2+1/sqrt(prime)+1e-11
    return dict(multiplier_error=multiplier_error, diagonal_error=diagonal_error,
                square_error=square_error, frobenius_error=frobenius_error, weil_ratio=upper)


def replay(prime, args):
    n, half_sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r = isqrt(T), 4*T-1
    apply_half = ORBIT["kernel"](n, half_sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, half_sign, T, a, r+1, apply_half, args)
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    u = a+1
    samples = {t: (full(positive), full(negative))
               for t, _, positive, negative, _, _, _ in states(n, floor, apply_half, r)
               if t in {u, u+H}}
    sign = full(half_sign)
    kernel = fft.ifft(sign).real

    def apply_k(row):
        return fft.ifft(sign*fft.fft(row)).real

    positive0, negative0 = samples[u]
    positive1, negative1 = samples[u+H]
    Y = negative1-negative0
    f = full(receiver)*(Y > 0)
    f[0] = 0
    G = np.argsort(-f*Y, kind="stable")[:max(1, int(0.06*sqrt(n)))]
    G = G[f[G] > 0]
    assert len(G)
    K_G = kernel[(G[:, None]-G) % n]
    g = np.zeros(n)
    g[G] = np.linalg.solve(np.eye(len(G))+K_G, f[G])
    assert np.min(g[G]) > 0
    h = apply_k(g)
    mask = (h*Y < 0) & (np.maximum(positive0, positive1) <= args.height_factor/T)
    mask[G] = False
    mask[0] = False
    assert np.any(mask)

    source = (Y-Y.mean()-apply_k(Y))/2
    high = abs(source) > 4*np.linalg.norm(source)*n**(-0.25)
    D = np.union1d(np.r_[G, 0], np.flatnonzero(high))
    gram = (np.eye(len(D))-1/n+kernel[(D[:, None]-D) % n])/2
    lift = np.zeros(n)
    lift[D] = np.linalg.solve(gram, source[D])
    S = source-(lift-lift.mean()+apply_k(lift))/2
    hole_error = np.max(abs(S[D]))
    sector_error = np.max(abs((S-S.mean()-apply_k(S))/2-source))
    arithmetic = np.dot(g, apply_k(mask*apply_k(S))-mask.mean()*(S-S.mean())-apply_k(mask*S))
    identity_error = abs(arithmetic+2*np.dot(h, mask*source))
    assert max(hole_error, sector_error, identity_error) < 1e-10
    return dict(prime=prime, mask_size=int(mask.sum()), min_inverse_ratio=float(np.min(g[G]/f[G])),
                score=float(arithmetic), representative_error=identity_error,
                **check_diagonals(sign, mask.astype(float), prime))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--height-factor", type=float, default=0.08)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if args.height_factor <= 0:
        parser.error("use a positive height cutoff")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
