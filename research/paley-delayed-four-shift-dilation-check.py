"""Replay a Fejér band chosen from the original credited receiver."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PERSISTENT = runpy.run_path(str(HERE / "paley-delayed-persistent-affine-output-check.py"))
ORBIT = PERSISTENT["ORBIT"]
DAMPED = PERSISTENT["DAMPED"]
full = PERSISTENT["full"]


def choose_band(u, length):
    n = len(u)
    indices = np.arange(n)
    correlations = np.maximum(ifft(abs(fft(u))**2).real, 0)
    correlations[0] = 0
    scores = np.zeros(n)
    for step in range(1, length):
        scores += 2 * (1-step/length) * correlations[(step*indices) % n]
    eligible = n // np.gcd(indices, n) > min(8*length, n-1)
    direction = int(np.argmin(np.where(eligible, scores, np.inf)))
    mean_bound = 2 * u.sum()**2 / n * np.gcd(np.arange(1, length), n).sum()
    assert eligible[direction]
    assert scores.mean() <= mean_bound + 1e-10
    assert scores[direction] * eligible.mean() <= mean_bound + 1e-10
    return direction, float(scores[direction]), float(mean_bound)


def blurred_square(u, column, direction, length):
    diagonal = ifft(fft(u**2) * fft(column**2)).real
    result = diagonal.copy()
    for step in range(1, length):
        gap = (step * direction) % len(u)
        input_pair = u * np.roll(u, -gap)
        if np.any(input_pair):
            kernel_pair = column * np.roll(column, gap)
            result += 2 * (1-step/length) * ifft(fft(input_pair) * fft(kernel_pair)).real
    return result


def replay(n, sign, eta, length_power):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    q = (b-a) / sqrt(n)
    block = max(1, round(0.5 * sqrt(scale)))
    kernel = ORBIT["kernel"](n, sign)
    early, _, credit, _, _, _, _, states, activations, _, _ = PERSISTENT["trace"](
        n, sign, a, b, b-block, scale, kernel,
    )
    tail = np.maximum(np.maximum(-states[-1], 0) - abs(early) - credit - eta*q, 0)
    tail[0] = 0
    tail = np.where(tail <= 4 * scale**(-1/4), tail, 0)
    norm = np.linalg.norm(full(tail))
    if norm == 0:
        return dict(T=scale, tail_energy=0.0)
    u = full(tail) / norm
    x = sqrt(n) * full(kernel(tail / norm))
    y = np.maximum(-x, 0)
    negatives = (activations-states) / 2
    low = full(negatives.min(axis=0))
    high = full(negatives.max(axis=0))
    support = ((y >= 0.05*norm) & (low >= 0.005*norm**2/sqrt(n)) & (low <= 4*q)
               & (high <= 2*low) & (full(credit)*scale**0.25 <= (b-a-1)*low))
    delete_count = min(scale, n-1)
    support[np.argpartition(y, n-delete_count)[-delete_count:]] = False
    support[0] = False
    cap = 0.2 * norm
    h = np.minimum(y[support], cap)**2 + 2*cap*np.maximum(y[support]-cap, 0)
    clip = h / y[support]**2
    weights = np.stack([full(row)[support] * clip for row in negatives])
    min_weight = low[support] * clip

    length = max(1, min(int(scale**length_power), (n-1)//8))
    direction, pair_mass, average_bound = choose_band(u, length)
    origin = np.zeros_like(tail)
    origin[0] = 1
    column = sqrt(n) * full(kernel(origin))
    blurred = blurred_square(u, column, direction, length)
    indices = np.arange(n)
    residues = direction * indices % n
    distance = np.minimum(residues, n-residues) / n
    mu = (length/n) * (np.sinc(length*distance) / np.sinc(distance))**2
    arc = np.flatnonzero(distance <= 1/(4*length))
    assert abs(mu.sum()-1) < 1e-12
    arc_floor = (2/np.pi)**2 * length/n
    assert mu[arc].min() >= arc_floor - 1e-12

    sample = np.unique(np.r_[np.linspace(0, n-1, 13, dtype=int), np.flatnonzero(support)[:8]])
    identity_residual = 0.0
    for h_index in sample:
        direct_square = abs(fft(u * column[(h_index-indices) % n]))**2
        identity_residual = max(identity_residual, abs(np.dot(mu, direct_square)-blurred[h_index]))
    assert identity_residual < 1e-9

    sign_full = full(sign)
    arc_maximums = []
    for z in arc:
        modulation = np.exp(2j*np.pi * ((z*indices) % n) / n)
        image = sqrt(n) * ifft(sign_full * fft(u*modulation))
        arc_maximums.append(np.max(weights @ abs(image[support])**2) / sqrt(n))
    arc_mean = sum(arc_maximums) / len(arc)
    weighted_min_average = np.dot(min_weight, blurred[support]) / sqrt(n)
    assert arc_mean <= 2*weighted_min_average / (len(arc)*arc_floor) + 1e-9
    return dict(
        T=scale, block=block, tail_energy=norm**2, length=length, arc_count=len(arc),
        output_size=int(support.sum()), direction_order=int(n//np.gcd(direction, n)),
        pair_mass=pair_mass, direction_average_bound=average_bound,
        blurred_norm=np.linalg.norm(blurred)/sqrt(n),
        min_undilated=float(np.min(weights @ x[support]**2)/sqrt(n)),
        fejer_min_average=float(weighted_min_average), arc_mean_max=float(arc_mean),
        dilation_identity_residual=float(identity_residual),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--length-power", type=float, default=2.0)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not (args.eta > 0 and 0 < args.length_power <= 2.5):
        parser.error("use a positive threshold and length power in (0, 2.5]")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args.eta, args.length_power))), flush=True)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        for orientation in (1, -1):
            values = replay(n, orientation*sign[:n//2+1], args.eta, args.length_power)
            print(json.dumps(dict(order=root**2, orientation=orientation, **values)), flush=True)


if __name__ == "__main__":
    main()
