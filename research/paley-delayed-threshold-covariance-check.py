"""Evaluate the genuine shifted covariance at all receiver breakpoints."""

import argparse
from fractions import Fraction
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import dct


PRODUCTS = runpy.run_path(str(Path(__file__).with_name("paley-delayed-covariance-products-check.py")))
ORBIT = PRODUCTS["ORBIT"]
TIME_KERNEL = PRODUCTS["TEMPORAL"]["time_kernel"]


def receiver_data(p, unfiltered):
    n, sign = ORBIT["field"](p)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    d = b - a
    kernel = ORBIT["kernel"](n, sign)
    z = np.zeros(len(sign))
    offsets = np.full(len(sign), 4 / (T * n))
    offsets[0] = 4
    activations = np.empty((d, len(sign)))
    credit = np.zeros_like(z)
    output_sum = np.zeros_like(z)
    square_change = np.zeros_like(z)
    state_sum = np.zeros_like(z)
    speed_squared_sum = np.zeros_like(z)
    for t in range(b):
        phi = np.sqrt(z*z + offsets)
        image = kernel(phi)
        if t == a:
            initial = z
        if t >= a:
            activations[t-a] = phi
            if unfiltered:
                output_sum += image
                square_change += image**2 - phi**2
                state_sum += z
                speed_squared_sum += ((image - z) / 2)**2
        if t > a:
            credit += (phi + z) / 2
        z = (z + image) / 2

    counts = np.full(len(sign), 2)
    counts[[0, -1]] = 1
    if unfiltered:
        activation_mean = activations.mean(axis=0)
        site_gap = square_change / d - (output_sum / d)**2 + activation_mean**2
        curvature = (d-1) * (initial + z) - 2 * (state_sum - initial)
        velocity_variance = speed_squared_sum / d - ((z - initial) / d)**2
        overlap = (activation_mean**2 - (state_sum / d)**2) / 4
        curvature_balance = (
            4 * (overlap - offsets / 4)
            + 2 * velocity_variance - 2 * (initial - z) * curvature / d**2
        )
        assert np.max(np.abs(site_gap - curvature_balance)) < 1e-10
    else:
        ell = min(d // 4, max(1, round(sqrt(T))))
        eigenvalues, _ = TIME_KERNEL(d, ell)
        coefficients = dct(activations, axis=0, norm="ortho", overwrite_x=True) / sqrt(d)
        active = slice(1, 3 * ell - 1)
        weighted = eigenvalues[active, None] * coefficients[active]
        images = np.stack([kernel(mode) for mode in weighted])
        centered = weighted - (weighted @ counts / n)[:, None]
        site_gap = (images**2 - centered**2).sum(axis=0)
    scale = sqrt(n) / d
    height = scale * (-z - np.abs(initial) - credit)
    height[0] = 0
    denominator = scale * (-z + initial)
    return T, height, denominator, counts * site_gap


def examine(p, eta_min, unfiltered=False):
    T, height, denominator, site_gap = receiver_data(p, unfiltered)
    active = np.flatnonzero(height > eta_min)
    if not len(active):
        return dict(p=p, T=T, even_coordinates=0, greatest_gap=0.0, greatest_tail_sum=0.0)
    selected = active[np.argsort(-height[active], kind="stable")]
    h = height[selected]
    coefficient = sqrt(T) * site_gap[selected] / denominator[selected]
    # Between consecutive breakpoints, the derivative is the negative prefix sum.
    prefix = np.cumsum(coefficient)
    endpoints = np.r_[h, eta_min]
    values = np.r_[0, np.cumsum((endpoints[:-1] - endpoints[1:]) * prefix)]
    sample_index = int(np.argmax(values))
    test_eta = endpoints[sample_index]
    brute = np.maximum(h - test_eta, 0) @ coefficient
    assert abs(brute - values[sample_index]) < 1e-10
    distinct_intervals = endpoints[:-1] > endpoints[1:]
    largest_tail_sum = float(max(prefix[distinct_intervals]))
    return dict(
        p=p, T=T, even_coordinates=int(len(selected)), greatest_gap=float(values[sample_index]),
        max_gap_eta=float(test_eta), greatest_tail_sum=largest_tail_sum,
        largest_height=float(h[0]), top_site=int(selected[0]),
        top_site_gap=float(site_gap[selected[0]]),
    )


def exact_filter_eigenvalues(ell):
    triangle = ell - np.abs(np.arange(1 - ell, ell))
    cubed = np.convolve(np.convolve(triangle, triangle), triangle)
    center = len(cubed) // 2
    polynomial = np.r_[cubed[center:], 0, 0]
    cosine_coefficients = [
        Fraction(int(polynomial[j-1] - polynomial[j+1]), j) for j in range(1, center + 2)
    ]
    constant = sum((-1)**j * value for j, value in enumerate(cosine_coefficients))
    return [value / (2 * constant) for value in cosine_coefficients]


def certify_positive_gap():
    from flint import acb, arb, ctx

    p, site, T, a, b, ell = 12553, 863, 19, 4, 76, 4
    n, sign_half = ORBIT["field"](p)
    sign = [int(value) for value in PRODUCTS["expand_even"](sign_half)]
    d = b - a
    eigenvalues = exact_filter_eigenvalues(ell)
    with ctx.workprec(160):
        offsets = [arb(4)] + [arb(4) / (T * n)] * (n - 1)
        grid = 2**54
        z = [arb(0)] * n
        distance = arb(0)
        credit = [arb(0)] * n
        credit_error = arb(0)
        inputs, means, outputs = [], [], []
        for t in range(b):
            phi = [(value**2 + offset).sqrt() for value, offset in zip(z, offsets)]
            transformed = [s * value for s, value in zip(sign, acb.dft(phi))]
            image = [value.real for value in acb.dft(transformed, inverse=True)]
            if t == a:
                initial = z
                initial_distance = distance
            if t >= a:
                point_error = arb(0, distance.upper())
                inputs.append(phi[site] + point_error)
                means.append(sum(phi) / n + arb(0, (distance / arb(n).sqrt()).upper()))
                outputs.append(image[site] + point_error)
            if t > a:
                credit = [cost + (u + v) / 2 for cost, u, v in zip(credit, phi, z)]
                credit_error += distance
            update = [(old + new) / 2 for old, new in zip(z, image)]
            z = [arb(round(float(value.mid()) * grid)) / grid for value in update]
            defect = sum(abs(u - v).upper()**2 for u, v in zip(update, z)).sqrt()
            distance = (distance + defect).upper()

        threshold = arb(23 * d) / (1000 * arb(n).sqrt())
        hinge_error = arb(0, (distance + initial_distance + credit_error).upper())
        hinges = [
            -endpoint - abs(start) - cost - threshold + hinge_error
            for endpoint, start, cost in zip(z, initial, credit)
        ]
        support = {site, n - site}
        assert all(hinges[i] > 0 for i in support)
        assert all(hinges[i] < 0 for i in range(1, n) if i not in support)
        denominator = -z[site] + initial[site] + arb(0, (distance + initial_distance).upper())
        receiver = hinges[site] / denominator
        raw_site_gap = arb(0)
        shifted_site_gap = arb(0)
        for j, eigenvalue in enumerate(eigenvalues, start=1):
            scale = arb(eigenvalue.numerator) * arb(2).sqrt() / (eigenvalue.denominator * d)
            weights = [(arb(j * (2 * t + 1)) / (2 * d)).cos_pi() * scale for t in range(d)]
            input_mode = sum(w * value for w, value in zip(weights, inputs))
            mean_mode = sum(w * value for w, value in zip(weights, means))
            output_mode = sum(w * value for w, value in zip(weights, outputs))
            raw_site_gap += output_mode**2 - input_mode**2
            shifted_site_gap += output_mode**2 - (input_mode - mean_mode)**2
        # Both sites have the same values by even symmetry.
        factor = 2 * receiver * arb(T).sqrt()
        raw = factor * raw_site_gap
        shifted = factor * shifted_site_gap
        unfiltered = factor * (
            sum(y**2 - x**2 for x, y in zip(inputs, outputs)) / d
            - (sum(outputs) / d)**2 + (sum(inputs) / d)**2
        )
        assert arb("2.77e-6") < raw < arb("2.78e-6")
        assert arb("2.56e-6") < shifted < arb("2.57e-6")
        assert arb("-7.37e-6") < unfiltered < arb("-7.36e-6")
        return dict(
            p=p, eta="23/1000", support=sorted(support), receiver=receiver.str(19),
            terminal_distance_upper=distance.str(19), raw_scaled_gap=raw.str(19),
            shifted_scaled_gap=shifted.str(19), unfiltered_scaled_gap=unfiltered.str(19),
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="*")
    parser.add_argument("--through", type=int)
    parser.add_argument("--eta-min", type=float, default=0.0)
    parser.add_argument("--unfiltered", action="store_true")
    parser.add_argument("--certify-positive-gap", action="store_true")
    args = parser.parse_args()
    if args.eta_min < 0 or not (args.primes or args.through or args.certify_positive_gap):
        parser.error("supply target primes or a scan limit and a nonnegative threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("supply primes congruent to 1 modulo 4")
    for p in args.primes:
        print(json.dumps(examine(p, args.eta_min, args.unfiltered)), flush=True)
    if args.through is not None:
        records = [
            examine(p, args.eta_min, args.unfiltered)
            for p in range(5, args.through + 1, 4) if ORBIT["prime"](p)
        ]
        positive = sorted(
            (r for r in records if r["greatest_gap"] > 1e-12),
            key=lambda r: r["greatest_gap"], reverse=True,
        )
        summary = dict(
            through=args.through, eta_min=args.eta_min, unfiltered=args.unfiltered, primes=len(records),
            nonempty=sum(r["even_coordinates"] > 0 for r in records),
            positive_gap_primes=len(positive),
            positive_tail_sum_primes=sum(r["greatest_tail_sum"] > 1e-12 for r in records),
            largest_positive_gaps=positive[:8],
        )
        print(json.dumps(summary), flush=True)
    if args.certify_positive_gap:
        print(json.dumps(certify_positive_gap()), flush=True)


if __name__ == "__main__":
    main()
