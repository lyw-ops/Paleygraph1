"""Replay the aligned lag sector and signed time-covariance identities."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft
from scipy.special import expit


NEARBY = runpy.run_path(str(Path(__file__).with_name(
    "paley-delayed-passage-receiver-nearby-time-modes-check.py"
)))
ORBIT, states, select_outputs = (NEARBY[name] for name in ("ORBIT", "states", "select_outputs"))


def cutoff(distance, width):
    x = distance/width-1
    values = (x <= 0).astype(float)
    transition = (x > 0) & (x < 1)
    y = x[transition]
    values[transition] = expit(1/y-1/(1-y))
    return values


def covariance(values, multiplier, center, width):
    period = len(multiplier)
    times = np.arange(period)
    window = abs(np.exp(2j*np.pi/period*(times-center)[:, None]*np.arange(width)).mean(axis=1))**4
    band = fft.ifft(fft.fft(values, axis=0)*multiplier[:, None], axis=0).real
    product = window[:, None]*band
    derivative = product-np.roll(product, 1, axis=0)
    kernel = fft.ifft(multiplier).real
    kernel_matrix = kernel[(times[:, None]-times) % period]
    weighted = window[:, None]*kernel_matrix
    coefficients = weighted-np.roll(weighted, 1, axis=0)
    coefficient_error = np.max(abs(derivative-coefficients@values))
    assert np.max(abs(coefficients.sum(axis=1))) < 1e-11

    frequencies = fft.fft(derivative, axis=0, norm="ortho")
    phase = np.exp(2j*np.pi/period*times)
    inverse = phase[1:]**center/(sqrt(period)*(1-phase[1:].conj()))
    recovered = (inverse @ frequencies[1:]).real
    inverse_error = np.max(abs(recovered-band[center]))

    gram = coefficients.T @ coefficients
    squares = np.sum(values**2, axis=1)
    distances = squares[:, None]+squares-2*values@values.T
    pairing = -0.5*gram*distances
    direct = np.sum(derivative**2)
    covariance_error = abs(direct-pairing.sum())
    delta = abs(times[:, None]-times)
    near = np.minimum(delta, period-delta) <= max(1, period//(4*np.count_nonzero(multiplier)))
    errors = (coefficient_error, inverse_error, covariance_error)
    assert max(errors) < 1e-11, errors
    return dict(coefficient_error=coefficient_error, inverse_error=inverse_error,
                covariance_error=covariance_error, power=direct, near_pairing=pairing[near].sum())


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r, period, offset = isqrt(T), 4*T-1, 16*T, 5*T
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r+1, apply_k, args)
    actual = [(positive, negative) for t, _, positive, negative, _, _, _ in states(n, floor, apply_k, r)
              if t >= a]
    positive, negative = (np.stack(column) for column in zip(*actual))
    prefix = np.vstack((np.zeros(positive.shape[1]), np.cumsum(positive, axis=0)))
    span = min(ceil(4*sqrt(T)), (r-a)//2)
    H = span-2
    difference = negative[H:]-negative[:-H]
    positive_lag = prefix[H+1:]-prefix[1:-H]
    drive = fft.dct(difference, type=1, axis=1)
    credit = fft.dct(positive_lag, type=1, axis=1)
    sector = sign < 0
    sector_error = np.max(abs(drive[:, sector]-credit[:, sector]))/n
    assert sector_error < 1e-11
    chosen = np.flatnonzero(sector)
    cut = chosen[np.argsort(-np.sum(abs(drive[:, chosen])**2, axis=0), kind="stable")[:args.frequency_cut]]
    sector[cut] = False
    drive[:, ~sector] = 0
    credit[:, ~sector] = 0
    drive = fft.dct(drive, type=1, axis=1)/n
    credit = fft.dct(credit, type=1, axis=1)/n
    sector_error = max(sector_error, np.max(abs(drive-credit)))
    assert sector_error < 1e-11

    pairs = ((0, 1), (0, min(H-1, len(drive)-1)), (0, len(drive)-1))
    strip_error = 0.0
    for s, t in pairs:
        d = min(t-s, H)
        strips = (prefix[t+H+1]-prefix[t+H-d+1])-(prefix[s+d+1]-prefix[s+1])
        strip_error = max(strip_error, np.max(abs(positive_lag[t]-positive_lag[s]-strips)))
    assert strip_error < 1e-11

    times = np.arange(period)
    distance = np.minimum(times, period-times)
    starts = times-offset
    clamped = np.clip(starts, 0, len(drive)-1)
    taper = np.maximum(1-abs(starts-clamped)/H, 0) if args.extension == "tapered" else np.ones(period)
    widths = [max(2, int(0.15*period/H))]
    while 2*widths[-1] <= min(period//8, args.max_width):
        widths.append(2*widths[-1])
    assert len(widths) > 1
    filters = np.array([cutoff(distance, width) for width in widths])
    bands = np.diff(filters, axis=0)
    reports = []
    for u in (a+1, r-span+1):
        v, center = u+H, offset+u-a
        weight = np.where(difference[u-a] > 0, receiver, 0)
        weight[0] = 0
        support = np.argsort(-weight, kind="stable")[:max(1, int(0.1*sqrt(n)))]
        weights = weight[support]*np.where(support == n//2, 1, 2)
        assert weights.sum() > 0
        test = taper*(drive[clamped][:, support] @ weights)
        spectrum = fft.fft(test)
        phases = np.exp(2j*np.pi*times*center/period)/period
        band_scores = ((bands @ (phases*spectrum)).real)
        telescope_error = abs(band_scores.sum()-np.dot(filters[-1]-filters[0], phases*spectrum).real)
        assert telescope_error < 1e-11
        selected = int(np.argmax(band_scores))
        values = taper[:, None]*credit[clamped][:, support]*np.sqrt(weights)
        result = covariance(values, bands[selected], center, max(2, widths[selected]//5))
        reports.append(dict(times=[u, v], band=widths[selected+1], signed_score=band_scores[selected],
                            telescope_error=telescope_error, **result))
    return dict(prime=prime, T=T, extension=args.extension, sector_error=sector_error,
                strip_error=strip_error, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--extension", choices=("tapered", "clamped"), default="tapered")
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
