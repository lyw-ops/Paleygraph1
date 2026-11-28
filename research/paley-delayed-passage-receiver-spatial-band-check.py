"""Replay endpoint subtraction, blockwise spatial cuts, and localized Fourier power."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


GROWTH = runpy.run_path(str(Path(__file__).with_name("paley-delayed-passage-receiver-growth-check.py")))
ORBIT, states, dot, total = (GROWTH[key] for key in ("ORBIT", "states", "dot", "total"))
select_outputs, credit_pieces = GROWTH["select_outputs"], GROWTH["credit_pieces"]
full, geometric_power = (GROWTH["TEMPORAL"][key] for key in ("full", "geometric_power"))


def sample_rows(n, scale, a, r, times, smooth, band, floor, apply_k):
    period = len(band)
    offset = 5*scale-a
    coordinates = offset+times
    derivative = band-np.roll(band, 1)
    source = np.zeros((len(times), len(floor)))
    lagged = np.zeros_like(source)
    negative_average = np.zeros_like(source)
    endpoints = {}
    for t, _, positive, negative, _, _, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        if t in times:
            endpoints[t] = negative
        if t == a:
            start = negative
        distance = (coordinates-offset-t) % period
        lagged += derivative[distance, None]*negative
        if t > a:
            source += band[distance, None]*positive
            negative_average += smooth[distance, None]*negative

    source += band[(times-a) % period, None]*start
    source -= band[(times-r-1) % period, None]*negative
    left = smooth[(coordinates[:, None] - np.arange(offset+a+1)) % period].sum(axis=1)
    right = smooth[(coordinates[:, None] - np.arange(offset+r+1, period)) % period].sum(axis=1)
    negative_average += left[:, None]*start + right[:, None]*negative
    return source, lagged, negative_average, endpoints


def pair_test(u, v, times, a, r, n, negative_sector, rows, receiver, credit, ell, args):
    source, lagged, negative_average, endpoints = rows
    q = (r+1-a)/sqrt(n)
    f = np.where((endpoints[v] > endpoints[u]) & (receiver >= args.receiver_factor*q), receiver, 0)
    pieces = credit_pieces(f, credit, args.pieces)
    if not pieces:
        return dict(times=[u, v], pieces=0)
    left = int(np.searchsorted(times, u))+1
    right = int(np.searchsorted(times, v))+1
    spectral_rows = []
    probes = []
    scores = np.zeros(len(pieces))
    boundary_error = 0.0
    for row in range(left, right):
        frequencies = fft.ifft(full(lagged[row]), norm="ortho")*negative_sector
        reference = fft.ifft(full(source[row]), norm="ortho")*negative_sector
        boundary_error = max(boundary_error, np.linalg.norm(frequencies-reference))
        spectral_rows.append(frequencies)
        state = fft.fft(frequencies, norm="ortho").real[:len(f)]
        ratio = np.divide(negative_average[row], f, out=np.zeros_like(f), where=f > 0)
        probe = f*np.clip((ratio-args.theta)/args.theta, 0, 1)
        probes.append(probe)
        for index, locations in enumerate(pieces):
            localized = np.zeros_like(probe)
            localized[locations] = probe[locations]
            scores[index] += dot(localized, state)
    assert boundary_error < 1e-9
    selected = int(np.argmax(scores))
    mask = np.zeros(len(f), dtype=bool)
    mask[pieces[selected]] = True
    plain, weighted = full(mask), full(f*mask)
    weight_fourier = [fft.ifft(weight) for weight in (plain, weighted)]
    weight_sizes = [weight.sum()/n for weight in (plain, weighted)]
    cut_count = min(args.frequency_cut, np.count_nonzero(negative_sector)-1)
    cut_count = max(0, cut_count)
    band = np.stack(spectral_rows)
    observed_energy = np.zeros(2)
    diagonal = np.zeros(2)
    few_ratio_terms = np.zeros(2)
    retained_score = deletion_bound = 0.0
    power_error = ratio_error = maximum_height = 0.0
    block_length = ceil(ell)
    differences = (-2, -1, 0, 1, 2)
    for start in range(0, len(band), block_length):
        block = band[start:start+block_length]
        maxima = np.max(abs(block), axis=0)
        norms = np.linalg.norm(block, axis=1)
        variations = np.linalg.norm(np.diff(block, axis=0), axis=1)
        telescope = norms[0]**2 + np.dot(norms[1:]+norms[:-1], variations)
        assert np.dot(maxima, maxima) <= telescope+1e-9
        deleted = np.argsort(-maxima, kind="stable")[:cut_count]
        retained = block.copy()
        retained[:, deleted] = 0
        height = float(np.max(abs(retained)))
        maximum_height = max(maximum_height, height)
        assert cut_count*height**2 <= telescope+1e-9
        for j, values in enumerate(retained):
            signal = fft.fft(values, norm="ortho")
            probe = full(probes[start+j]*mask)
            retained_score += np.dot(probe, signal.real)
            deletion_bound += probe.sum()*sqrt(cut_count/n)*norms[j]
            product = abs(signal)**2
            correlation = fft.ifft(abs(fft.fft(values))**2).conj()
            energy = norms[j]**2
            explicit = np.array([np.dot(values, np.roll(values, -d).conj()) for d in differences])
            ratio_error = max(ratio_error, np.max(abs(explicit-correlation[list(differences)])))
            for index, (weight, coefficients, density) in enumerate(zip(
                (plain, weighted), weight_fourier, weight_sizes,
            )):
                power = np.dot(weight, product)
                spectral = np.dot(coefficients, correlation)
                power_error = max(power_error, abs(power-spectral))
                observed_energy[index] += power
                diagonal[index] += density*np.vdot(values, values).real
                slice_value = np.dot(coefficients[list(differences)], explicit)
                few_ratio_terms[index] += slice_value.real
                assert abs(slice_value) <= density*len(differences)*energy+1e-9
                assert abs(slice_value) <= density*len(differences)*n*height**2+1e-9

    assert max(power_error, ratio_error) < 1e-9
    assert abs(scores[selected]-retained_score) <= deletion_bound+1e-9
    return dict(
        times=[u, v], pieces=len(pieces), retained_score=retained_score, uncut_score=scores[selected],
        cut_count=int(cut_count), time_blocks=ceil(len(band)/block_length), maximum_height=maximum_height,
        local_power=observed_energy[0], weighted_power=observed_energy[1],
        diagonal=diagonal[0], weighted_diagonal=diagonal[1], five_ratio_terms=few_ratio_terms[0],
        boundary_error=boundary_error, power_error=power_error, ratio_error=ratio_error,
    )


def replay(order, args):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b, period = isqrt(scale), 4*scale, 16*scale
    r = b-1
    apply_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, _, receiver, _, _, _, _ = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    distance = min(ceil(args.distance_factor*sqrt(scale)), (r-a)//2)
    trim = min((distance-1)//2, max(1, int(args.trim_factor*sqrt(scale))))
    pairs = ((a+trim, a+distance-trim), (r-distance+trim, r-trim))
    times = np.unique(np.concatenate([np.arange(u, v+1) for u, v in pairs]))
    k = min(period//8, max(3, int(args.upper_factor*sqrt(scale))))
    m = min(k-2, max(1, int(args.low_factor*period/(distance-2*trim))))
    smooth = geometric_power(period, k)**2
    smooth /= smooth.sum()
    modes = np.arange(period//2+1)
    low_multiplier = 2*np.maximum(1-modes/(2*m), 0)-np.maximum(1-modes/m, 0)
    band = fft.irfft(fft.rfft(smooth)*(1-low_multiplier), n=period)
    rows = sample_rows(n, scale, a, r, times, smooth, band, floor, apply_k)
    negative_sector = full(multipliers) < 0
    return dict(order=order, T=scale, modes=[m+1, 2*(k-1)], reports=[
        pair_test(u, v, times, a, r, n, negative_sector, rows, receiver, credit, period/k, args)
        for u, v in pairs
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--distance-factor", type=float, default=2.0)
    parser.add_argument("--trim-factor", type=float, default=0.15)
    parser.add_argument("--upper-factor", type=float, default=8.0)
    parser.add_argument("--low-factor", type=float, default=0.1)
    parser.add_argument("--receiver-factor", type=float, default=0.002)
    parser.add_argument("--theta", type=float, default=0.1)
    parser.add_argument("--pieces", type=int, default=3)
    parser.add_argument("--frequency-cut", type=int, default=6)
    args = parser.parse_args()
    if min(args.pieces, args.theta, args.distance_factor, args.trim_factor, args.upper_factor,
           args.low_factor) <= 0 or args.frequency_cut < 0:
        parser.error("use positive time and partition parameters and a nonnegative frequency cut")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
