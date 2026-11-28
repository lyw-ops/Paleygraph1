"""Check shifted covariance identities on the orbit and a prescribed Paley mode."""

import argparse
import json
from math import sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


PRODUCTS = runpy.run_path(str(Path(__file__).with_name("paley-delayed-covariance-products-check.py")))
ORBIT = PRODUCTS["ORBIT"]


def covariance_matrix(modes, mask):
    indices = np.arange(len(mask))
    differences = (indices - indices[:, None]) % len(mask)
    positions = ifft(modes, axis=1, norm="ortho")
    return (positions.T @ positions.conj()) * ifft(mask)[differences]


def sum_by_ratio(matrix, ratio_indices, order):
    entries = matrix.ravel()
    return (
        np.bincount(ratio_indices, weights=entries.real, minlength=order)
        + 1j * np.bincount(ratio_indices, weights=entries.imag, minlength=order)
    )


def shifted_gap(weighted, images, receiver):
    centered_modes = weighted - weighted.mean(axis=1, keepdims=True)
    return (images**2 - centered_modes**2).sum(axis=0) @ receiver


def check_covariance(D, ratios, units, inverse, chi, quadratic_sums, direct):
    p = len(chi)
    P = p - 1
    D_without_one = D[1:, 1:]
    trace = D_without_one.trace().real
    debit = D.sum().real
    dilation_diagonals = sum_by_ratio(D_without_one, ratios, P)
    weights = fft(dilation_diagonals) / P
    assert np.max(np.abs(weights.imag)) < 1e-10
    weights = weights.real
    assert weights.min() >= -1e-10
    trivial = weights[0]
    quadratic = weights[P // 2]
    fields = inverse[(1 - units[1:]) % p]
    bins = np.zeros(p, dtype=complex)
    bins[fields] = dilation_diagonals[1:]
    products = p * ifft(bins)
    contributions = (quadratic_sums[1:].conj() * products[1:]).real / p
    other_characters = (
        contributions.sum() - quadratic * np.vdot(quadratic_sums[1:], quadratic_sums[1:]).real / p
    )
    expected_other = -(1 + 1 / p) * (trace - quadratic) + P / p * trivial
    debit_gap = debit - P * trivial
    root = D[0, 0].real
    assert abs(debit_gap) <= 2 * sqrt(max(root * debit, 0)) + root + 1e-10
    errors = (
        abs(weights.sum() - trace),
        abs(products[0] - (P * trivial - trace)),
        abs(contributions.sum() - (P * quadratic - trace + products[0] / p)),
        abs(np.vdot(products[1:], products[1:]).real / p
            - (P * (weights @ weights) - trace**2 - abs(products[0])**2 / p)),
        abs(other_characters - expected_other),
        abs((P * quadratic - debit) - direct),
        abs(-2 * dilation_diagonals[chi[units] == -1].real.sum() - P * (quadratic - trivial)),
        abs(P * trivial - D_without_one.sum().real),
    )
    assert max(errors) < 1e-10
    return dict(
        trace=trace, debit=debit, quadratic_weight=quadratic, shifted_trivial_weight=trivial,
        debit_gap=debit_gap, max_identity_error=max(errors),
    ), products, contributions


def check_prime(p, eta):
    T, weighted, images, receiver, _ = PRODUCTS["filtered_orbit"](p, eta)
    generator = ORBIT["prime_field_generator"](p)
    P = p - 1
    n = P // 2
    units = np.array([pow(generator, j, p) for j in range(P)])
    chi = np.zeros(p, dtype=int)
    chi[units[::2]], chi[units[1::2]] = 1, -1
    logs = np.zeros(p, dtype=int)
    logs[units] = np.arange(P)
    inverse = np.r_[0, [pow(h, -1, p) for h in range(1, p)]]
    shifted_squares = (units[2::2] - 1) % p
    ratios = logs[shifted_squares[:, None] * inverse[shifted_squares] % p].ravel()
    t = np.arange(p)
    quadratic_sums = p * ifft(chi[t * (t - 1) % p])

    actual_covariance = (images**2 - weighted**2).sum(axis=0) @ receiver
    actual, _, _ = check_covariance(
        covariance_matrix(weighted, receiver), ratios, units, inverse, chi, quadratic_sums,
        actual_covariance,
    )
    matrix_gap = P * (actual["quadratic_weight"] - actual["shifted_trivial_weight"])
    assert abs(matrix_gap - shifted_gap(weighted, images, receiver)) < 1e-10
    actual["covariance_scaled"] = sqrt(T) * actual_covariance

    _, sign = ORBIT["field"](p)
    kernel = ORBIT["kernel"](n, sign)
    impulse = np.zeros(len(sign))
    impulse[-1] = 1
    alpha = T**(-0.25)
    mode = alpha * kernel(impulse)
    image = kernel(mode)
    model_covariance = image[-1]**2 - mode[-1]**2
    assert abs(model_covariance - alpha**2 * (1 - 2 / n)) < 1e-10
    expand = PRODUCTS["expand_even"]
    model, products, contributions = check_covariance(
        covariance_matrix(expand(mode)[None, :], expand(impulse)), ratios, units, inverse,
        chi, quadratic_sums, model_covariance,
    )

    # Check the exact integer formula for M(c) before comparing complex sums.
    counts = np.bincount(ratios, minlength=P)
    c = units[1:]
    expected_four_counts = p - 6 - chi[c] - chi[(1 - c) % p] - chi[(1 - inverse[c]) % p]
    assert counts[0] == n - 1
    assert np.array_equal(4 * counts[1:], expected_four_counts)
    q0 = alpha**2 * p / (4 * n**2)
    remainder = np.abs(products[1:] - q0 * quadratic_sums[1:]).max()
    exact_bound = alpha**2 / n**2 * np.abs(counts[1:] - p / 4).sum()
    assert remainder <= exact_bound + 1e-10
    assert abs(model["trace"] - alpha**2 * (n - 1) / n**2) < 1e-10
    model.update(
        covariance_scaled=sqrt(T) * model_covariance,
        fraction_groups_above_tenth_trace=float(np.mean(contributions >= model["trace"] / 10)),
    )
    return dict(p=p, T=T, eta=eta, actual=actual, prescribed=model)


def scan_gap(through, eta):
    checked = 0
    nonempty = 0
    positive_at_tolerance = 0
    largest = None
    for p in range(5, through + 1, 4):
        if not ORBIT["prime"](p):
            continue
        checked += 1
        T, weighted, images, receiver, _ = PRODUCTS["filtered_orbit"](p, eta)
        if not np.any(receiver > 0):
            continue
        nonempty += 1
        gap = sqrt(T) * shifted_gap(weighted, images, receiver)
        positive_at_tolerance += int(gap > 1e-12)
        observation = (float(gap), p)
        largest = observation if largest is None else max(largest, observation)
    return dict(
        through=through, eta=eta, checked=checked, nonempty=nonempty,
        positive_at_tolerance=positive_at_tolerance, largest_nonempty_scaled_gap=largest,
    )


def certify_pointwise_example():
    from flint import acb, arb, ctx

    p, index = 1597, 252
    T, a, b = 10, 3, 40
    d = b - a
    n, half_sign = ORBIT["field"](p)
    sign = [int(value) for value in PRODUCTS["expand_even"](half_sign)]
    with ctx.workprec(768):
        offsets = [arb(4)] + [arb(4) / (T * n)] * (n - 1)
        z = [arb(0)] * n
        positive_credit = arb(0)
        time_inputs, time_outputs = [], []
        for t in range(b):
            phi = [(value**2 + offset).sqrt() for value, offset in zip(z, offsets)]
            shifted_spectrum = [s * c for s, c in zip(sign, acb.dft(phi))]
            image = [value.real for value in acb.dft(shifted_spectrum, inverse=True)]
            if t == a:
                initial = z[index]
            if t >= a:
                time_inputs.append(phi[index] - sum(phi) / n)
                time_outputs.append(image[index])
            if t > a:
                positive_credit += (phi[index] + z[index]) / 2
            z = [(old + new) / 2 for old, new in zip(z, image)]
        hinge = -z[index] - abs(initial) - positive_credit - arb(d) / (200 * arb(n).sqrt())

        # The seven nonconstant coefficients of the ell=3 filter have denominator 394.
        eigenvalue_numerators = (357, 266, 161, 77, 28, 7, 1)
        gap = arb(0)
        for j, numerator in enumerate(eigenvalue_numerators, start=1):
            weights = [
                (arb(j * (2 * t + 1)) / (2 * d)).cos_pi() * numerator * arb(2).sqrt() / (394 * d)
                for t in range(d)
            ]
            input_mode = sum(x * w for x, w in zip(time_inputs, weights))
            output_mode = sum(x * w for x, w in zip(time_outputs, weights))
            gap += output_mode**2 - input_mode**2
        assert arb("0.00000977") < gap < arb("0.00000978")
        assert arb("0.01239") < hinge < arb("0.01240")
        return dict(p=p, index=index, eta="1/200", hinge=hinge.str(22), shifted_site_gap=gap.str(22))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes", type=int, nargs="*")
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--scan-through", type=int)
    parser.add_argument("--certify-pointwise-example", action="store_true")
    args = parser.parse_args()
    if (
        args.eta <= 0 or not all(ORBIT["prime"](p) for p in args.primes)
        or not (args.primes or args.scan_through or args.certify_pointwise_example)
        or (args.scan_through is not None and args.scan_through < 5)
    ):
        parser.error("supply target primes and a positive receiver threshold")
    for p in args.primes:
        print(json.dumps(check_prime(p, args.eta)), flush=True)
    if args.scan_through is not None:
        print(json.dumps(scan_gap(args.scan_through, args.eta)), flush=True)
    if args.certify_pointwise_example:
        print(json.dumps(certify_pointwise_example()), flush=True)


if __name__ == "__main__":
    main()
