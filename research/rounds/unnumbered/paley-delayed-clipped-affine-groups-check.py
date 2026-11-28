"""Replay joint difference and affine-parameter bounds on credit tails."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy
import sys

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
DAMPED = runpy.run_path(str(HERE / "paley-damped-window-certificate.py"))
ORBIT = DAMPED["ORBIT"]


def full(half):
    return np.r_[half, half[-2:0:-1]]


def orbit(n, sign, eta):
    scale = round(n ** (1 / 3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4 * scale
    q = (b - a) / sqrt(n)
    kernel = ORBIT["kernel"](n, sign)
    floors = np.full(len(sign), 1 / (scale * n))
    floors[0] = 1
    state = np.zeros(len(sign))
    credit = np.zeros_like(state)
    for t in range(b):
        phi = np.sqrt(state**2 + 4 * floors)
        if t == a:
            early = state.copy()
        if t > a:
            credit += (phi + state) / 2
        state = (state + kernel(phi)) / 2

    source = (np.sqrt(state**2 + 4 * floors) - state) / 2
    tail = np.maximum(np.maximum(-state, 0) - np.abs(early) - credit - eta * q, 0)
    tail[0] = 0
    return scale, q, kernel, source, tail


def clipped_weight(n, scale, q, kernel, source, tail, gamma, sigma, source_ceiling):
    norm = sqrt(ORBIT["sq"](tail))
    u = full(tail / norm)
    x = sqrt(n) * full(kernel(tail / norm))
    source = full(source)
    negative = np.maximum(-x, 0)
    cap = gamma * norm
    h = np.minimum(negative, cap)**2 + 2 * cap * np.maximum(negative - cap, 0)
    keep = (negative >= sigma * norm) & (source <= source_ceiling * q)
    delete_count = min(scale, n - 1)
    keep[np.argpartition(negative, n - delete_count)[-delete_count:]] = False
    keep[0] = False
    weight = np.zeros(n)
    weight[keep] = source[keep] * h[keep] / negative[keep]**2
    clipped_value = np.dot(source[keep], h[keep]) / sqrt(n)
    assert np.isclose(np.dot(weight, x**2) / sqrt(n), clipped_value, atol=1e-11)
    return u, weight, float(clipped_value)


def dense_replay(p, n, scale, sign, u, weight, clipped_value):
    indices = np.arange(n)
    difference = (indices[:, None] - indices) % n
    generator = ORBIT["prime_field_generator"](p)
    powers = np.array([pow(generator, i, p) for i in range(p - 1)])
    squares = powers[::2]
    chi = np.full(p, -1, dtype=np.int64)
    chi[0] = 0
    chi[squares] = 1
    np.testing.assert_array_equal(sign, chi[(1 - squares) % p])

    u_hat = sqrt(n) * ifft(u)
    w_hat = sqrt(n) * ifft(weight)
    covariance = w_hat[difference].conj()
    matrix = (u_hat[:, None] * u_hat.conj()) * covariance
    assert np.isclose(np.vdot(sign, matrix @ sign).real, clipped_value, atol=1e-10)

    length = min(max(1, isqrt(scale)), n // 2)
    seed = np.zeros(n)
    seed[:length] = 1
    probability = np.abs(fft(seed))**2 / (n * length)
    rotations = u_hat[(indices[:, None] + indices) % n]
    average = (rotations.T @ (probability[:, None] * rotations.conj())) * covariance
    cyclic_distance = np.minimum(difference, n - difference)
    modifier = np.maximum(1 - cyclic_distance / length, 0)
    average_by_pairs = fft(ifft((u[:, None] * u) * modifier, axis=0), axis=1) * covariance
    cutoff_residual = float(np.linalg.norm(average - average_by_pairs))
    assert cutoff_residual < 1e-9
    retained = (matrix - average)[1:, 1:]
    retained_value = float(np.vdot(sign[1:], retained @ sign[1:]).real)

    inverse = np.zeros(p, dtype=np.int64)
    inverse[1:] = [pow(i, -1, p) for i in range(1, p)]
    row, column = squares[1:, None], squares[None, 1:]
    distinct = row != column
    parameter = ((column - 1) * inverse[(column - row) % p]) % p
    parameters = np.arange(p)
    f = chi[(parameters * (parameters - 1)) % p]
    np.testing.assert_array_equal(f[parameter[distinct]], (sign[1:, None] * sign[None, 1:])[distinct])
    profile = np.zeros(p, dtype=complex)
    np.add.at(profile, parameter[distinct], retained[distinct])
    z = p * ifft(profile)
    additive_terms = fft(f)[1:] * z[1:] / p
    affine_value = np.trace(retained) - z[0] / p + additive_terms.sum()
    affine_residual = float(abs(affine_value - retained_value))
    assert affine_residual < 1e-9

    logs = np.zeros(p, dtype=int)
    logs[powers] = np.arange(p - 1)
    translated = np.zeros((p - 1, p - 1), dtype=complex)
    translated_indices = logs[squares[1:] - 1]
    translated[np.ix_(translated_indices, translated_indices)] = retained
    eigen_masses = np.diag(fft(ifft(translated, axis=1), axis=0)).copy()
    from_characters = np.zeros(p, dtype=complex)
    from_characters[inverse[(1 - powers[1:]) % p]] = ((p - 1) * ifft(eigen_masses))[1:]
    character_residual = float(np.linalg.norm(p * ifft(from_characters) - z))
    assert character_residual < 1e-8
    observed_square = np.vdot(z, z).real
    predicted_square = p * ((p - 1) * np.vdot(eigen_masses, eigen_masses).real - abs(eigen_masses.sum())**2)
    assert np.isclose(observed_square, predicted_square, atol=1e-8, rtol=1e-10)
    assert np.isclose((p - 1) * eigen_masses[(p - 1) // 2], retained_value, atol=1e-9)
    return dict(
        fejer_length=length, retained_value=retained_value,
        discarded_difference_pairing=clipped_value - retained_value,
        affine_baseline=float((np.trace(retained) - z[0] / p).real),
        affine_term_square=float(np.vdot(additive_terms, additive_terms).real),
        affine_residual=affine_residual, cutoff_residual=cutoff_residual,
        character_residual=character_residual,
        character_power_residual=float(abs(predicted_square - observed_square)),
    )


def interval_retained(n, scale, sign, args):
    from flint import acb, arb, ctx

    ctx.prec = 512
    eta, gamma, sigma, source_ceiling = [arb(str(value)) for value in (
        args.eta, args.gamma, args.sigma, args.source_ceiling,
    )]
    a, b = isqrt(scale), 4 * scale
    q = arb(b - a) / arb(n).sqrt()
    zero = arb(0)
    column = [entry.real for entry in acb.dft(list(map(int, sign)), inverse=True)]
    floor = [arb(1)] + [arb(1) / (scale * n)] * (n - 1)
    state = [zero] * n
    credit = [zero] * n
    for t in range(b):
        phi = [(entry**2 + 4 * w).sqrt() for entry, w in zip(state, floor)]
        if t == a:
            early = state
        if t > a:
            credit = [c + (f + z) / 2 for c, f, z in zip(credit, phi, state)]
        transformed = [int(s) * value for s, value in zip(sign, acb.dft(phi))]
        state = [(z + value.real) / 2 for z, value in zip(state, acb.dft(transformed, inverse=True))]

    source = [((z*z + 4*w).sqrt() - z) / 2 for z, w in zip(state, floor)]
    tail = [((-z).max(zero) - abs(e) - c - eta*q).max(zero) for z, e, c in zip(state, early, credit)]
    tail[0] = zero
    if all(entry.is_zero() for entry in tail):
        return zero
    norm = sum(entry**2 for entry in tail).sqrt()
    assert norm > 0
    u = [entry / norm for entry in tail]
    transformed = [int(s) * value for s, value in zip(sign, acb.dft(u))]
    x = [arb(n).sqrt() * value.real for value in acb.dft(transformed, inverse=True)]
    negative = [(-entry).max(zero) for entry in x]
    delete_count = min(scale, n - 1)
    order = sorted(range(n), key=lambda i: (-float(negative[i].mid()), i))
    # Inversion pairs are exactly equal on the even orbit.
    assert all(negative[i] >= negative[j] or (i + j) % n == 0
               for i in order[:delete_count] for j in order[delete_count:])
    deleted = set(order[:delete_count]) | {0}

    fejer_length = min(max(1, isqrt(scale)), n // 2)
    cap = gamma * norm
    result = zero
    for h in range(n):
        if h in deleted or negative[h] < sigma * norm or source[h] > source_ceiling * q:
            continue
        assert negative[h] >= sigma * norm and source[h] <= source_ceiling * q
        h_value = negative[h]**2 - (negative[h] - cap).max(zero)**2
        weight = source[h] * h_value / negative[h]**2
        blurred_output = n * sum(
            arb(fejer_length - abs(gap)) / fejer_length
            * u[i] * u[(i + gap) % n] * column[(h - i) % n] * column[(h - i - gap) % n]
            for gap in range(1 - fejer_length, fejer_length) for i in range(n)
        )
        result += weight * (x[h]**2 - blurred_output)
    return result / arb(n).sqrt()


def replay(order, n, sign, args, prime_order):
    scale, q, kernel, source, tail = orbit(n, sign, args.eta)
    energy = ORBIT["sq"](tail)
    result = dict(order=order, T=scale, tail_energy=energy)
    if prime_order and args.interval_check:
        result["retained_interval"] = interval_retained(n, scale, full(sign), args).str(18)
    if energy == 0:
        return result
    u, weight, value = clipped_weight(n, scale, q, kernel, source, tail, args.gamma, args.sigma, args.source_ceiling)
    result.update(clipped_pairing=value, masked_mass=float(weight.sum() / sqrt(n)))
    if prime_order and order <= 1100:
        result.update(dense_replay(order, n, scale, full(sign), u, weight, value))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--gamma", type=float, default=0.2)
    parser.add_argument("--sigma", type=float, default=0.05)
    parser.add_argument("--source-ceiling", type=float, default=4.0)
    parser.add_argument("--interval-check", action="store_true", help="enclose retained values for small primes")
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.eta, args.gamma, args.sigma, args.source_ceiling) <= 0:
        parser.error("thresholds and cutoffs must be positive")
    if args.interval_check and any(order > 1100 for order in args.primes):
        parser.error("the interval replay is limited to prime orders up to 1100")
    for order in args.primes:
        n, sign = ORBIT["field"](order)
        print(json.dumps(replay(order, n, sign, args, prime_order=True)), flush=True)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        for direction in (1, -1):
            result = replay(root**2, n, direction * sign[:n // 2 + 1], args, prime_order=False)
            print(json.dumps(dict(result, direction=direction)), flush=True)


if __name__ == "__main__":
    main()
