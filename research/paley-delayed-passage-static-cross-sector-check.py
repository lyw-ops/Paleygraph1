"""Replay disjoint outputs and opposite Paley sectors on the endpoint orbit."""

import argparse
from itertools import product
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
GRAM = runpy.run_path(str(HERE / "paley-delayed-passage-gram-check.py"))
ORBIT, states, full = (GRAM[name] for name in ("ORBIT", "states", "full"))
select_outputs, square_field_sign = GRAM["select_outputs"], GRAM["square_field_sign"]


def replay(n, sign, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, gain_w, decline_w = select_outputs(
        n, sign, scale, a, b, apply_half, args,
    )
    f = full(receiver)
    m = max(1, isqrt(scale)//2)
    length = ceil(scale**0.25*sqrt(m))
    early_sum = np.zeros_like(floor)
    endpoints = {}
    for t, _, _, negative, _, _, _ in states(n, floor, apply_half, r):
        if a <= t < a+length:
            early_sum += negative
        if t in (a, r):
            endpoints[t] = full(negative)
    difference = endpoints[r]-endpoints[a]
    average = full(early_sum)/length
    mask = (full(gain_w > 0) & (difference > 0)) | (full(decline_w > 0) & (difference < 0))

    def apply_k(row):
        return fft.irfft(sign*fft.rfft(row), n=n)

    indices = np.arange(n)
    reflected = (-indices) % n
    orbit = np.minimum(indices, reflected)
    orbit_count = len(sign)
    column = fft.irfft(sign, n=n)
    original = -np.dot(apply_k(f), difference*mask)
    excluded = column[0]*f+(indices != reflected)*column[(2*indices) % n]*f[reflected]
    expectation = (original+np.dot(excluded, difference*mask))/4
    rng = np.random.default_rng(0)
    exhaustive = orbit_count <= 10
    partitions = product((False, True), repeat=orbit_count) if exhaustive else rng.integers(
        0, 2, size=(args.partitions, orbit_count), dtype=np.int8,
    )
    scores = []
    best = -np.inf
    for partition in partitions:
        keep = np.asarray(partition, dtype=bool)[orbit]
        trial_f = f*keep
        trial_y = apply_k(trial_f)
        trial_mask = mask & ~keep
        score = -np.dot(trial_y, trial_mask*difference)
        scores.append(score)
        if score > best:
            best = score
            chosen_f, y = trial_f, trial_y
            chosen_mask = trial_mask & (trial_y*difference < 0)
    if exhaustive:
        assert abs(np.mean(scores)-expectation) < 1e-10
    assert not np.any(chosen_mask & (chosen_f != 0))
    assert np.array_equal(chosen_mask, chosen_mask[reflected])
    disjoint_score = -np.dot(y, chosen_mask*difference)
    assert disjoint_score >= best-1e-10

    d = difference.copy()
    d[0] = 0
    d[abs(d) > args.source_height*scale**(-1/4)] = 0
    kd = apply_k(d)
    d_plus = (d-d.mean()+kd)/2
    d_minus = (d-d.mean()-kd)/2
    f_plus = (chosen_f-chosen_f.mean()+y)/2
    cross = np.dot(chosen_mask*f_plus, d_minus)
    two_pass = np.dot(y*chosen_mask, kd)
    plus_error = np.dot(y*chosen_mask, d_plus)
    mean_error = chosen_f.mean()*np.sum(chosen_mask*d_minus)
    residual = abs(two_pass+2*cross-plus_error+mean_error)
    assert residual < 1e-9

    mu = fft.fft(chosen_mask)/n
    correlations = n*fft.ifft(f_plus*d_minus)
    f_hat = fft.fft(f_plus, norm="ortho")
    d_hat = fft.fft(d_minus, norm="ortho")
    correlation_error = max(
        abs(correlations[h]-np.vdot(f_hat, np.roll(d_hat, h)))
        for h in sorted({0, 1, n//3})
    )
    fourier_error = abs(cross-np.dot(mu, correlations))
    assert max(correlation_error, abs(correlations[0]), fourier_error) < 1e-9

    largest = np.argpartition(abs(d_hat), -m)[-m:]
    frequency_norm = np.linalg.norm(d_hat[largest])
    terminal_average = endpoints[r]-average
    frequency_bound = (
        np.linalg.norm(average-endpoints[a])
        + sqrt(m/n)*(np.linalg.norm(terminal_average, ord=1)+np.linalg.norm(d-difference, ord=1))
    )
    assert frequency_norm <= frequency_bound+1e-9
    return dict(
        T=scale, original=original, expected_partition=expectation, sampled_partitions=len(scores),
        partition_best=best, disjoint_sites=int(chosen_mask.sum()), disjoint_pairing=disjoint_score,
        two_pass=two_pass, opposite_sectors=-2*cross, plus_error=plus_error, mean_error=mean_error,
        identity_residual=residual, fourier_residual=fourier_error, correlation_residual=correlation_error,
        mean_frequency_residual=abs(correlations[0]), removed_source_norm=np.linalg.norm(d-difference),
        frequency_count=m, frequency_norm=frequency_norm, frequency_bound=frequency_bound,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--source-height", type=float, default=0.05)
    parser.add_argument("--partitions", type=int, default=24)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.source_height, args.partitions) <= 0:
        parser.error("use a positive source height and partition count")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], args)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
