"""Replay near-diagonal temporal localization and spatial deletions by time mode."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


GROWTH = runpy.run_path(str(Path(__file__).with_name("paley-delayed-passage-receiver-growth-check.py")))
ORBIT, states, total = (GROWTH[key] for key in ("ORBIT", "states", "total"))
select_outputs, credit_pieces = GROWTH["select_outputs"], GROWTH["credit_pieces"]
full, geometric_power = (GROWTH["TEMPORAL"][key] for key in ("full", "geometric_power"))


def subtract_plus(row, n, apply_k):
    image = apply_k(row.real) + 1j*apply_k(row.imag)
    mass = total(row.real) + 1j*total(row.imag)
    return (row-mass/n-image)/2


def inner(left, right):
    endpoints = np.vdot(left[[0, -1]], right[[0, -1]])
    return endpoints + 2*np.vdot(left[1:-1], right[1:-1])


def band_rows(negative, offset, period, modes, multiplier):
    band = np.empty((len(modes), negative.shape[1]), dtype=complex)
    for start in range(0, negative.shape[1], 2048):
        stop = min(start+2048, negative.shape[1])
        padded = np.zeros((period, stop-start))
        padded[offset:offset+len(negative)] = negative[:, start:stop]
        spectrum = fft.fft(padded, axis=0, norm="ortho")
        band[:, start:stop] = multiplier[modes, None]*spectrum[modes]
    return band


def temporal_pair(u, v, a, r, n, offset, smooth, original_modes, spectrum, negative,
                  credit, receiver, spatial_sector, apply_k, args):
    period = len(smooth)
    times = np.arange(u+1, v+1)
    q = (r+1-a)/sqrt(n)
    f = np.where((negative[v-a] > negative[u-a]) & (receiver >= args.receiver_factor*q), receiver, 0)
    pieces = credit_pieces(f, credit, args.pieces)
    if not pieces:
        return dict(times=[u, v], pieces=0)
    coordinates = offset+times-a
    center = (coordinates[0]+coordinates[-1])/2
    width = max(2, int(args.window_factor*period/len(times)))
    phases = 2j*np.pi/period
    circle = np.arange(period)
    window = (np.exp(phases*(circle[:, None]-center)*np.arange(width)).mean(axis=1))**2
    kernel, prior_kernel = window[coordinates], window[coordinates-1]
    far = np.minimum(circle, period-circle) > 2*(width-1)
    near_diagonal_error = np.max(abs(fft.fft(abs(window)**2)[far])/period, initial=0.0)
    assert near_diagonal_error < 1e-10
    assert np.min(abs(kernel)) > 0.5

    def evaluate(sample_times, modes, rows):
        return (np.exp(phases*sample_times[:, None]*modes)/sqrt(period)) @ rows

    current = evaluate(coordinates, original_modes, spectrum)
    previous = evaluate(coordinates-1, original_modes, spectrum)
    derivative = current-previous
    distance = (coordinates[:, None] - (offset+np.arange(len(negative)))) % period
    smoothed_negative = smooth[distance] @ negative
    left = smooth[(coordinates[:, None]-np.arange(offset)) % period].sum(axis=1)
    right = smooth[(coordinates[:, None]-np.arange(offset+len(negative), period)) % period].sum(axis=1)
    smoothed_negative += left[:, None]*negative[0]+right[:, None]*negative[-1]
    ratio = np.divide(smoothed_negative, f, out=np.zeros_like(smoothed_negative), where=f > 0)
    probes = f*np.clip((ratio-args.theta)/args.theta, 0, 1)
    projected = np.array([subtract_plus(row, n, apply_k) for row in derivative])
    scores = []
    for indices in pieces:
        probe = np.zeros_like(probes)
        probe[:, indices] = probes[:, indices]
        scores.append(sum(inner(a_row, b_row).real for a_row, b_row in zip(probe, projected)))
    selected = int(np.argmax(scores))
    mask = np.zeros(len(f), dtype=bool)
    mask[pieces[selected]] = True
    test = probes*mask/kernel.conj()[:, None]

    shifts = np.arange(2*width-1)
    coefficients = np.minimum(shifts+1, 2*width-1-shifts)/width**2
    modes = np.unique(((original_modes[:, None]+shifts) % period).ravel())
    packet = np.zeros((len(modes), spectrum.shape[1]), dtype=complex)
    for shift, value in zip(shifts, coefficients):
        targets = np.searchsorted(modes, (original_modes+shift) % period)
        packet[targets] += value*np.exp(-phases*shift*center)*spectrum
    packet *= (1-np.exp(-phases*modes))[:, None]
    expected = kernel[:, None]*current-prior_kernel[:, None]*previous
    packet_error = np.max(abs(evaluate(coordinates, modes, packet)-expected))
    assert packet_error < 1e-9

    weight = full(f*mask)
    weight_fourier = fft.ifft(weight)
    weight_sup = weight.sum()/n
    time_probe = (np.exp(-phases*modes[:, None]*coordinates)/sqrt(period)) @ test
    local_power = diagonal = score = retained_score = 0.0
    localization_error = ratio_error = 0.0
    probe_max_power = packet_power = 0.0
    largest_packet = 0.0
    cut = max(0, min(args.frequency_cut, np.count_nonzero(spatial_sector)-1))
    for x_row, y_row in zip(packet, time_probe):
        x = fft.ifft(full(x_row), norm="ortho")*spatial_sector
        y = fft.ifft(full(y_row), norm="ortho")
        score += np.vdot(y, x).real
        norm = np.linalg.norm(x)
        probe_max_power += np.max(abs(y))**2
        packet_power += norm**2
        deletion = np.argsort(-abs(x), kind="stable")[:cut]
        x[deletion] = 0
        assert cut*np.max(abs(x))**2 <= norm**2+1e-10
        retained_score += np.vdot(y, x).real
        power = np.dot(weight, abs(fft.fft(x, norm="ortho"))**2)
        correlation = fft.ifft(abs(fft.fft(x))**2).conj()
        expected_ratio = np.vdot(np.roll(x, -1), x)
        ratio_error = max(ratio_error, abs(expected_ratio-correlation[1]))
        localization_error = max(localization_error, abs(power-np.dot(weight_fourier, correlation)))
        local_power += power
        diagonal += weight_sup*np.vdot(x, x).real
        largest_packet = max(largest_packet, norm)

    direct_score = sum(inner(y, subtract_plus(x, n, apply_k)).real for x, y in zip(expected, test))
    score_error = abs(score-direct_score)
    commutator = abs(direct_score-scores[selected])
    commutator_bound = sum(
        sqrt(inner(row, row).real)*sqrt(inner(z, z).real)*abs(d-prev)
        for row, z, d, prev in zip(test, previous, kernel, prior_kernel)
    )
    assert max(score_error, localization_error, ratio_error) < 1e-9
    assert commutator <= commutator_bound+1e-9
    assert abs(score-retained_score) <= sqrt(cut*probe_max_power*packet_power)+1e-9
    mixed_bound = total(np.sqrt(np.sum(abs(test)**2, axis=0)))/sqrt(n)
    assert probe_max_power <= mixed_bound**2+1e-9
    return dict(
        times=[u, v], pieces=len(pieces), width=width, rows=len(modes), cut=int(cut),
        unwindowed_score=scores[selected], temporal_score=score, retained_score=retained_score,
        weighted_power=local_power, diagonal=diagonal, commutator=commutator,
        largest_packet=largest_packet, packet_error=packet_error, near_diagonal_error=near_diagonal_error,
        score_error=score_error, localization_error=localization_error, ratio_error=ratio_error,
    )


def replay(order, args):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b, period = isqrt(scale), 4*scale, 16*scale
    r, offset = b-1, 5*scale
    apply_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, _, receiver, _, _, _, _ = select_outputs(
        n, multipliers, scale, a, b, apply_k, args,
    )
    span = min(ceil(args.distance_factor*sqrt(scale)), (r-a)//2)
    trim = min((span-1)//2, max(1, int(args.trim_factor*sqrt(scale))))
    pairs = ((a+trim, a+span-trim), (r-span+trim, r-trim))
    k = min(period//8, max(3, int(args.upper_factor*sqrt(scale))))
    m = min(k-2, max(1, int(args.low_factor*period/(span-2*trim))))
    smooth = geometric_power(period, k)**2
    smooth /= smooth.sum()
    frequencies = np.arange(period)
    distances = np.minimum(frequencies, period-frequencies)
    low_multiplier = 2*np.maximum(1-distances/(2*m), 0)-np.maximum(1-distances/m, 0)
    original_modes = np.flatnonzero((distances > m) & (distances <= 2*(k-1)))
    multiplier = fft.fft(smooth)*(1-low_multiplier)
    negative = np.array([row for t, _, _, row, _, _, _ in states(n, floor, apply_k, r) if t >= a])
    spectrum = band_rows(negative, offset, period, original_modes, multiplier)
    return dict(order=order, T=scale, reports=[
        temporal_pair(u, v, a, r, n, offset, smooth, original_modes, spectrum, negative,
                      credit, receiver, full(multipliers) < 0, apply_k, args)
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
    parser.add_argument("--upper-factor", type=float, default=5.0)
    parser.add_argument("--low-factor", type=float, default=0.2)
    parser.add_argument("--window-factor", type=float, default=0.05)
    parser.add_argument("--receiver-factor", type=float, default=0.002)
    parser.add_argument("--theta", type=float, default=0.1)
    parser.add_argument("--pieces", type=int, default=3)
    parser.add_argument("--frequency-cut", type=int, default=6)
    args = parser.parse_args()
    if min(args.pieces, args.upper_factor, args.low_factor, args.window_factor, args.theta,
           args.distance_factor, args.trim_factor) <= 0 or args.frequency_cut < 0:
        parser.error("use positive window and probe parameters and a nonnegative frequency cut")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
