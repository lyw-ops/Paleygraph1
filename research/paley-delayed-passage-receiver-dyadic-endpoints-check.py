"""Replay the dyadic receiver endpoint identities on actual negative states."""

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
ORBIT, states, full = (NEARBY[name] for name in ("ORBIT", "states", "full"))
select_outputs, band_rows = (NEARBY[name] for name in ("select_outputs", "band_rows"))


def low_multiplier(distances, width):
    return np.clip(2-distances/width, 0, 1)


def endpoint_rows(spectrum, modes, period, center, width, sector):
    phase = 2j*np.pi/period
    shifts = np.arange(2*width-1)
    coefficients = np.minimum(shifts+1, 2*width-1-shifts)/width**2
    targets = (modes[:, None]+shifts) % period
    combined = np.unique(targets)
    assert np.min(np.minimum(combined, period-combined)) > 0
    packet = np.zeros((len(combined), spectrum.shape[1]), dtype=complex)
    for shift, coefficient in enumerate(coefficients):
        packet[np.searchsorted(combined, targets[:, shift])] += (
            coefficient*np.exp(-phase*shift*center)*spectrum
        )
    derivative = 1-np.exp(-phase*combined)
    packet *= derivative[:, None]
    spatial = np.concatenate((packet, packet[:, -2:0:-1]), axis=1)
    spatial = fft.ifft(spatial, axis=1, norm="ortho")
    spatial[:, ~sector] = 0
    coefficient = np.exp(phase*center*combined)/(sqrt(period)*derivative)
    return spatial, coefficient


def replay(order, args):
    n, sign = ORBIT["field"](order)
    T = round(n**(1/3))
    T += T**3 < n
    a, b, period, offset = isqrt(T), 4*T, 16*T, 5*T
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, b, apply_half, args)
    negative = np.array([row for t, _, _, row, _, _, _ in states(n, floor, apply_half, r) if t >= a])
    span = min(ceil(4*sqrt(T)), (r-a)//2)
    endpoint_pairs = ((a+1, a+span-1), (r-span+1, r-1))
    H = span-2
    scales = [max(2, int(0.15*period/H))]
    while 2*scales[-1] <= min(period//8, args.max_width):
        scales.append(2*scales[-1])
    assert len(scales) > 1

    indices = np.arange(n)
    full_sign = full(sign)
    sector = full_sign < 0
    column = fft.ifft(full_sign).real
    time = np.arange(period)
    distances = np.minimum(time, period-time)
    modes = np.flatnonzero(distances <= 2*scales[-1])
    base = band_rows(negative, offset, period, modes, np.ones(period))
    filters = np.array([low_multiplier(distances[modes], k) for k in scales])
    bands = np.diff(filters, axis=0)
    reports = []
    for u, v in endpoint_pairs:
        weight = full(np.where(negative[v-a] > negative[u-a], receiver, 0))
        weight[0] = 0
        weight[np.argsort(-weight, kind="stable")[max(1, int(0.2*sqrt(n))):]] = 0
        support = np.flatnonzero(weight)
        assert len(support) > 0
        e_u, e_v = offset+u-a, offset+v-a
        e_u_phase = np.exp(2j*np.pi*modes*e_u/period)/sqrt(period)
        e_v_phase = np.exp(2j*np.pi*modes*e_v/period)/sqrt(period)
        endpoint_phase = e_v_phase-e_u_phase
        weight_fourier = fft.ifft(weight, norm="ortho")
        projected_weight = fft.fft(weight_fourier*sector, norm="ortho")
        paired_weight = projected_weight[:len(sign)].copy()
        paired_weight[1:-1] += projected_weight[:len(sign)-1:-1]
        base_score = base @ paired_weight.conj()
        scale_scores = (bands @ (endpoint_phase*base_score)).real
        telescoped = np.dot(filters[-1]-filters[0], endpoint_phase*base_score).real
        telescope_error = abs(telescoped-scale_scores.sum())
        selected = int(np.argmax(scale_scores))
        scale = scales[selected+1]
        width = max(2, scales[selected]//4)
        band_mask = bands[selected] != 0
        source = bands[selected, band_mask, None]*base[band_mask]
        u_rows, u_factors = endpoint_rows(source, modes[band_mask], period, e_u, width, sector)
        v_rows, v_factors = endpoint_rows(source, modes[band_mask], period, e_v, width, sector)
        rows = np.concatenate((u_rows, v_rows))
        factors = np.r_[-u_factors, v_factors]
        reconstructed = np.dot(factors, rows @ weight_fourier.conj()).real
        endpoint_error = abs(reconstructed-scale_scores[selected])

        row_norm = np.linalg.norm(rows)
        cut = np.argsort(-np.sum(abs(rows)**2, axis=0), kind="stable")[:args.frequency_cut]
        rows[:, cut] = 0
        physical = fft.fft(rows, axis=1, norm="ortho")
        retained_score = np.dot(factors, physical @ weight).real
        cut_bound = sqrt(len(cut))*np.max(abs(weight_fourier))
        cut_bound *= np.linalg.norm(factors)*row_norm
        assert abs(retained_score-reconstructed) <= cut_bound+1e-11

        high_sites = np.flatnonzero(np.linalg.norm(physical, axis=0) > 4*np.linalg.norm(physical)*n**(-0.25))
        holes = np.union1d(np.r_[0, support], high_sites)
        gram = (np.eye(len(holes))-1/n+column[(holes[:, None]-holes) % n])/2
        assert np.linalg.eigvalsh(gram)[0] > 0.1
        lift = np.zeros(physical.shape, dtype=complex)
        lift[:, holes] = np.linalg.solve(gram, physical[:, holes].T).T
        image = fft.ifft(fft.fft(lift, axis=1)*full_sign, axis=1)
        representative = physical-(lift-lift.mean(axis=1, keepdims=True)+image)/2
        hole_error = np.max(abs(representative[:, holes]))
        image = fft.ifft(fft.fft(representative, axis=1)*full_sign, axis=1)
        power = abs(physical[:, support])**2 @ weight[support]
        power_error = abs((abs(image[:, support])**2 @ weight[support]).sum()-4*power.sum())
        kernels = column[(support[:, None]-indices) % n]
        differences = (0, 1, n//2, n-1)
        direct = []
        for d in differences:
            gram_diagonal = weight[support] @ (kernels*np.roll(kernels, -d, axis=1))
            by_site = np.sum(representative.conj()*np.roll(representative, -d, axis=1), axis=0)
            direct.append(gram_diagonal @ by_site)
        assert abs(direct[1]-direct[-1].conjugate()) < 1e-11
        errors = (telescope_error, endpoint_error, hole_error, power_error)
        assert direct[0].real >= 0 and max(errors) < 1e-11, errors
        reports.append(dict(times=[u, v], band_count=len(bands), selected_scale=scale, window=width,
                            signed_score=reconstructed, retained_score=retained_score,
                            weighted_power=power.sum(), telescope_error=telescope_error,
                            endpoint_error=endpoint_error, hole_error=hole_error, power_error=power_error))
    return dict(order=order, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--frequency-cut", type=int, default=6)
    parser.add_argument("--max-width", type=int, default=48)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if args.frequency_cut < 0 or args.max_width < 4:
        parser.error("use a nonnegative frequency cut and a maximum width of at least four")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
