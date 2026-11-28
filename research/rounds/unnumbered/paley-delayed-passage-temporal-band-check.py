"""Replay the endpoint band of the actual high relative-credit activation."""

import argparse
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
dot, total = (GRAM["PASSAGE"][name] for name in ("dot", "total"))


def geometric_power(n, width):
    pulse = np.zeros(n)
    pulse[:width] = 1
    return abs(fft.fft(pulse))**2


def replay(n, sign, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, credit, _, maximum, _, _, _, growth, decline = select_outputs(
        n, sign, scale, a, b, apply_k, args,
    )
    high_credit = credit >= args.split_factor*scale**(1/12)*maximum
    weights = [row*high_credit for row in (growth, decline)]
    weight_mass = [total(row)/n for row in weights]
    projected_weights = [(row-mass-apply_k(row))/2 for row, mass in zip(weights, weight_mass)]
    values = np.zeros((2, r-a+1))
    projected_values = np.zeros_like(values)
    flux = np.zeros((2, r-a))
    for t, _, positive, negative, _, _, _ in states(n, floor, apply_k, r):
        if t < a:
            continue
        for i, (weight, projected) in enumerate(zip(weights, projected_weights)):
            values[i, t-a] = dot(weight, negative)
            projected_values[i, t-a] = dot(projected, negative)
            if t > a:
                flux[i, t-a-1] = dot(projected, positive)

    period = 2*(r-a)
    high_width = max(2, min(ceil(args.upper_factor*sqrt(scale)), (period-1)//4))
    low_width = min(args.low_modes, high_width-1)
    assert low_width >= 1
    jackson = geometric_power(period, high_width)**2
    assert abs(jackson.sum()-period*(2*high_width**3+high_width)/3) < 1e-8*jackson.sum()
    jackson /= jackson.sum()
    low = 2*geometric_power(period, 2*low_width)/(period*2*low_width)
    low -= geometric_power(period, low_width)/(period*low_width)
    low_smoothed = fft.irfft(fft.rfft(jackson)*fft.rfft(low), n=period)
    band = jackson-low_smoothed
    k = np.arange(period)
    distance = np.minimum(k, period-k)
    selected = (distance > low_width) & (distance <= 2*(high_width-1))
    band_transform = fft.fft(band)
    denominator = 1-np.exp(-2j*np.pi*k[selected]/period)
    assert np.max(abs(band_transform[~selected])) < 1e-10
    assert np.abs(band).sum() <= 4+1e-10

    reports = []
    for i, (polarity, endpoint) in enumerate((("growth", r-a), ("decline", 0))):
        reflected = full(values[i])
        projected = full(projected_values[i])
        actual_flux = np.r_[-flux[i, 0], flux[i], -flux[i, :0:-1]]
        telescope_error = np.max(abs(actual_flux-(projected-np.roll(projected, 1))))
        assert telescope_error < 1e-9
        at_endpoint = (endpoint-k) % period
        endpoint_profile = reflected[at_endpoint]
        smooth = np.dot(jackson, endpoint_profile)
        sqrt_distance = np.sqrt(distance)
        holder = np.max(abs(endpoint_profile[1:]-endpoint_profile[0])/sqrt_distance[1:])
        assert abs(smooth-endpoint_profile[0]) <= holder*np.dot(jackson, sqrt_distance)+1e-9
        low_value = np.dot(low_smoothed, reflected[at_endpoint])
        assert abs(low_value) <= 5*low_width*reflected.mean()+1e-9
        smoothed_projected = np.dot(band, projected[at_endpoint])
        flux_mode = fft.fft(actual_flux)[selected]
        coefficients = band_transform[selected]/denominator
        reconstructed = np.dot(np.exp(2j*np.pi*k[selected]*endpoint/period), coefficients*flux_mode)/period
        fourier_error = abs(smoothed_projected-reconstructed)
        assert fourier_error < 1e-9
        power = np.dot(abs(flux_mode), abs(flux_mode))/period
        bound = sqrt(power/period)*np.linalg.norm(coefficients)
        assert abs(smoothed_projected) <= bound+1e-9
        reports.append(dict(
            sign=polarity, sites=int(total((weights[i] > 0).astype(float))), endpoint=reflected[endpoint],
            mean=reflected.mean(), smoothed=smooth, low=low_value, band=smooth-low_value,
            projected_band=smoothed_projected, flux_band_power=power, power_bound=bound,
            telescope_error=telescope_error, fourier_error=fourier_error,
        ))
    return dict(T=scale, low_modes=low_width, upper_modes=2*(high_width-1), signs=reports)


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
    parser.add_argument("--upper-factor", type=float, default=2.0)
    parser.add_argument("--low-modes", type=int, default=1)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.split_factor, args.upper_factor, args.low_modes) <= 0:
        parser.error("use positive band and relative-credit cutoffs")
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
