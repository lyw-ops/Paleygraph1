"""Replay the localized endpoint source and its centered spatial split."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, full, dot, total = (TEMPORAL[key] for key in ("ORBIT", "states", "full", "dot", "total"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]
geometric_power = TEMPORAL["geometric_power"]


def split_scores(n, sign, weight, source, apply_k, polarity, partition_count):
    rng = np.random.default_rng(0)
    trials = []
    for keep in rng.integers(0, 2, size=(partition_count, len(weight)), dtype=np.int8).astype(bool):
        local_weight = weight*keep
        exterior = source*~keep
        assert np.all(local_weight*exterior == 0)
        trials.append(polarity*(0.5*dot(local_weight, source)-dot(local_weight, apply_k(exterior))))
    index = np.arange(n)
    reverse = (-index) % n
    column = fft.irfft(sign, n=n)
    full_source = full(source)
    exceptional = column[0]*full_source+(index != reverse)*column[(2*index) % n]*full_source[reverse]
    diagonal_correction = 0.25*polarity*np.dot(full(weight), exceptional)
    expectation = 0.25*polarity*dot(weight, source-apply_k(source))+diagonal_correction
    return expectation, max(trials), diagonal_correction


def replay(n, sign, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, r = isqrt(scale), 4*scale-1
    length = r-a
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, credit, _, maximum, _, _, _, growth, decline = select_outputs(
        n, sign, scale, a, r+1, apply_k, args,
    )
    high_credit = credit >= args.split_factor*scale**(1/12)*maximum
    probes = [growth*high_credit, decline*high_credit]
    projected = [(w-total(w)/n-apply_k(w))/2 for w in probes]

    kernel_width = max(2, min(ceil(2*sqrt(scale)), (2*length-1)//4))
    folded = geometric_power(2*length, kernel_width)[:length+1]**2
    folded[1:-1] *= 2
    h = min(ceil(args.distance_factor*sqrt(scale)), (length+1)//2)
    near = np.zeros(length+1)
    far = np.zeros_like(near)
    near[:h] = folded[:h]/folded[:h].sum()
    far[h:2*h] = 1/h
    time_weights = np.cumsum(near-far)[:-1]
    assert time_weights.min() >= -1e-12 and time_weights.max() <= 1+1e-12
    assert abs(time_weights[h-1]-1) < 1e-12
    assert np.all(abs(time_weights[2*h-1:]) < 1e-12)
    time_weights[2*h-1:] = 0

    values = np.zeros((2, length+1))
    sources = np.zeros((2, len(sign)))
    for t, _, positive, negative, _, _, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        values[:, t-a] = [dot(w, negative) for w in projected]
        if t > a:
            sources[0] += time_weights[r-t]*positive
            sources[1] += time_weights[t-a-1]*positive
    reports = []
    for i, polarity in enumerate((1, -1)):
        profile = values[i, ::-1] if polarity == 1 else values[i]
        time_pairing = np.dot(near-far, profile)
        source = sources[i]
        assert np.all(source >= -1e-10) and np.all(source <= credit+1e-10)
        probe, projected_probe = probes[i], projected[i]
        flux_pairing = polarity*dot(projected_probe, source)
        identity_error = abs(time_pairing-flux_pairing)
        full_pairing = dot(projected_probe, credit)
        assert identity_error < 1e-9
        assert abs(full_pairing-(values[i, -1]-values[i, 0])) < 1e-9

        beta = source[0]/credit[0]
        centered = source-beta*credit
        assert abs(centered[0]) < 1e-10
        bulk_mean = (total(centered)-centered[0])/(n-1)
        centered[0] = 0
        centered[1:] -= bulk_mean
        assert abs(total(centered)) < 1e-9
        centered_pairing = polarity*dot(projected_probe, centered)
        correction = polarity*(beta*full_pairing+bulk_mean*(total(projected_probe)-projected_probe[0]))
        centering_error = abs(centered_pairing+correction-flux_pairing)
        assert centering_error < 1e-9
        mean, best, diagonal_correction = split_scores(
            n, sign, probe, centered, apply_k, polarity, args.partitions,
        )
        split_error = abs(mean-centered_pairing/2-diagonal_correction)
        assert split_error < 1e-9
        reports.append(dict(
            sign="growth" if polarity == 1 else "decline",
            sites=int(total((probe > 0).astype(float))), time_pairing=time_pairing,
            flux=flux_pairing, beta=beta, centered_pairing=centered_pairing,
            partition_expectation=mean, best_sampled_partition=best,
            identity_error=identity_error, centering_error=centering_error, split_error=split_error,
        ))
    return dict(T=scale, near_width=h, source_length=2*h-1, signs=reports)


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
    parser.add_argument("--split-factor", type=float, default=0.15)
    parser.add_argument("--distance-factor", type=float, default=2.0)
    parser.add_argument("--partitions", type=int, default=24)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.distance_factor, args.split_factor, args.partitions) <= 0:
        parser.error("use positive distance, credit and partition cutoffs")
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
