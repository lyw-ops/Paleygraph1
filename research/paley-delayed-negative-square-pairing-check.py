"""Replay the negative-sector clipped-square pairing on actual credit tails."""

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
sq = ORBIT["sq"]


def full(half):
    return np.r_[half, half[-2:0:-1]]


def direct_fibers(order, n):
    if order > 1100:
        return None
    generator = ORBIT["prime_field_generator"](order)
    squares = np.array([pow(generator, 2 * k, order) for k in range(n)])
    chi = np.full(order, -1, dtype=np.int8)
    chi[0] = 0
    chi[squares] = 1
    products = (squares - 1) * (squares - squares[:, None])
    return ifft(chi[products % order], axis=1)


def measure(n, scale, sign, kernel, receiver, source, gamma, fibers):
    energy = sq(receiver)
    if energy == 0:
        return dict(energy=0.0)
    r = sqrt(energy)
    u_half = receiver / r
    u = full(u_half)
    sign_full = full(sign)
    x = sqrt(n) * full(kernel(u_half))
    negative_output = np.maximum(-x, 0)
    source_full = full(source)
    a_hat = sqrt(n) * ifft(source_full)
    cap = gamma * r
    uncapped_part = np.minimum(negative_output, cap)
    excess = np.maximum(negative_output - cap, 0)
    clipped = uncapped_part**2 + 2 * cap * excess
    number_deleted = min(scale, n - 1)
    deleted_indices = np.argpartition(negative_output, n - number_deleted)[-number_deleted:]
    deleted_indices = np.union1d(deleted_indices, [0])
    deleted = np.zeros_like(clipped)
    deleted[deleted_indices] = clipped[deleted_indices]
    h = clipped - deleted
    coefficients = ifft(h)

    signed_u = sign_full * (sqrt(n) * ifft(u))
    quadratic = ifft(fft(signed_u)**2)
    positive_square = ifft(np.maximum(x, 0)**2)
    excess_square = ifft(excess**2)
    deleted_hat = ifft(deleted)
    split_residual = float(np.linalg.norm(coefficients - quadratic + positive_square + excess_square + deleted_hat))
    assert split_residual < 1e-8

    negative_sector = sign_full == -1
    positive_sector = sign_full == 1

    def pairing(profile, selection):
        return float(np.vdot(a_hat[selection], profile[selection]).real)

    full_pairing = float(np.dot(source_full, h) / sqrt(n))
    negative_pairing = pairing(coefficients, negative_sector)
    positive_pairing = pairing(coefficients, positive_sector)
    constant_pairing = float((a_hat[0].conjugate() * coefficients[0]).real)
    assert abs(full_pairing - negative_pairing - positive_pairing - constant_pairing) < 1e-8

    result = dict(
        energy=energy, receiver_size=int(np.count_nonzero(u)), cap=cap,
        deleted_outputs=len(deleted_indices), total_pairing=full_pairing,
        negative_pairing=negative_pairing, positive_pairing=positive_pairing,
        constant_pairing=constant_pairing,
        negative_sector_energy=float(np.vdot(coefficients[negative_sector], coefficients[negative_sector]).real),
        quadratic_pairing=pairing(quadratic, negative_sector),
        positive_output_debit=pairing(positive_square, negative_sector),
        excess_debit=pairing(excess_square, negative_sector),
        deleted_output_debit=pairing(deleted_hat, negative_sector),
        split_residual=split_residual,
    )
    if fibers is not None:
        grouped = np.zeros(n, dtype=complex)
        near = np.zeros(n, dtype=complex)
        for difference in range(n):
            contribution = fibers[:, difference] * (n * ifft(np.roll(u, -difference) * u))
            grouped += contribution
            if min(difference, n - difference) <= 2:
                near += contribution
        result["fiber_residual"] = float(np.linalg.norm(grouped - quadratic))
        result["near_difference_pairing"] = pairing(near, negative_sector)
        assert result["fiber_residual"] < 1e-8
    return result


def replay(n, sign, eta, gamma, fibers):
    scale = round(n ** (1 / 3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4 * scale
    d = b - a
    kernel = ORBIT["kernel"](n, sign)
    w, _ = DAMPED["solve"](kernel, len(sign), b)
    stationary_negative = (ORBIT["activation"](w) - w) / 2
    floors = np.full_like(w, 1 / (scale * n))
    floors[0] = 1
    state = np.zeros_like(w)
    credit = np.zeros_like(w)
    for t in range(b):
        phi = np.sqrt(state**2 + 4 * floors)
        if t == a:
            early = state.copy()
        if t > a:
            credit += (phi + state) / 2
        state = (state + kernel(phi)) / 2
    terminal_negative = (np.sqrt(state**2 + 4 * floors) - state) / 2
    tail = np.maximum(np.maximum(-state, 0) - np.abs(early) - credit - eta * d / sqrt(n), 0)
    tail[0] = 0
    overlap = np.minimum(tail, (d - 1) / (b + 1) * stationary_negative)
    return dict(
        T=scale, eta=eta, gamma=gamma, stationary_energy=sq(w),
        tail=measure(n, scale, sign, kernel, tail, terminal_negative, gamma, fibers),
        overlap=measure(n, scale, sign, kernel, overlap, stationary_negative, gamma, fibers),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--gamma", type=float, default=0.2)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if args.eta <= 0 or args.gamma <= 0:
        parser.error("eta and gamma must be positive")
    for order in args.primes:
        n, sign = ORBIT["field"](order)
        result = replay(n, sign, args.eta, args.gamma, direct_fibers(order, n))
        print(json.dumps(dict(order=order, **result)), flush=True)
    for root in args.square_roots:
        full_sign = DAMPED["square_field_sign"](root)
        n = len(full_sign)
        sign = full_sign[:n // 2 + 1]
        for direction in (1, -1):
            result = replay(n, direction * sign, args.eta, args.gamma, None)
            print(json.dumps(dict(order=root**2, square_root=root, direction=direction, **result)), flush=True)


if __name__ == "__main__":
    main()
