"""Replay the twisted cubic identity and its actual short-block comparisons."""

import argparse
from itertools import product
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-static-diagonals-check.py"))
ORBIT, states, full, select_outputs = (BASE[key] for key in ("ORBIT", "states", "full", "select_outputs"))


def twist_bound(prime, n):
    return (prime / n)**1.5 * (3 / sqrt(prime) + 6 / (prime - 1))


def check_columns(prime):
    n, sign = ORBIT["field"](prime)
    order = 2 * n
    log = np.arange(order)
    primitive = ORBIT["prime_field_generator"](prime)
    field = np.array([pow(primitive, j, prime) for j in range(order)])
    additive = np.exp(2j * np.pi * field / prime) / sqrt(prime)
    gamma = fft.ifft(additive) * order
    prefactor = gamma[n].real * sqrt(prime / n)
    kernel = sqrt(n) * fft.ifft(full(sign)).real
    kernel_error = reduction_error = mellin_error = 0.0
    for centers in ((0, 0, 0), (0, 0, 3), (0, 1, 3), (1, 3, n - 1)):
        upper = -np.array(centers) % order
        lower = (upper + n) % order
        columns = gamma[(log + upper[:, None]) % order]
        columns *= gamma[(log + lower[:, None]) % order].conj()
        direct = np.prod([np.roll(kernel, a) for a in centers], axis=0)
        kernel_error = max(kernel_error, np.max(abs(direct - prefactor**3 * np.prod(columns.real[:, :n], axis=0))))
        twist = fft.fft(direct) / n
        assert np.max(abs(twist)) <= twist_bound(prime, n) + 1e-11
        for reversals in product((False, True), repeat=3):
            top = list(np.where(reversals, lower, upper))
            bottom = list(np.where(reversals, upper, lower))
            monomial = (np.prod(gamma[(log + np.array(top)[:, None]) % order], axis=0) *
                        np.prod(gamma[(log + np.array(bottom)[:, None]) % order].conj(), axis=0))
            for common in set(top) & set(bottom):
                copies = min(top.count(common), bottom.count(common))
                for _ in range(copies):
                    top.remove(common)
                    bottom.remove(common)
            assert top and bottom and set(top).isdisjoint(bottom)
            a = additive * np.exp(2j * np.pi * (np.array(top)[:, None] * log % order) / order)
            b = additive * np.exp(2j * np.pi * (np.array(bottom)[:, None] * log % order) / order)
            a = fft.ifft(np.prod(fft.fft(a, axis=1), axis=0))
            b = fft.ifft(np.prod(fft.fft(b, axis=1), axis=0))
            reduced = (np.prod(gamma[(log + np.array(top)[:, None]) % order], axis=0) *
                       np.prod(gamma[(log + np.array(bottom)[:, None]) % order].conj(), axis=0))
            for mode in (0, 1, n // 3, n - 1):
                direct_sum = np.vdot(np.roll(b, 2 * mode), a)
                phase = np.exp(-2j * np.pi * (2 * mode * log % order) / order)
                lifted_sum = np.dot(monomial, phase) / order
                reduced_sum = np.dot(reduced, phase) / order
                difference = abs(direct_sum - lifted_sum)
                reduction_error = max(reduction_error, difference)
                mellin_error = max(mellin_error, abs(direct_sum - reduced_sum))
                assert difference <= 3 / order + 1e-11
                assert abs(direct_sum) <= len(top) / sqrt(prime) + 1e-11
    assert max(kernel_error, mellin_error) < 1e-11
    return dict(kernel_error=float(kernel_error), mellin_error=float(mellin_error),
                exceptional_lift_difference=float(reduction_error))


def replay(prime, args):
    n, half_sign = ORBIT["field"](prime)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, r = isqrt(T), 4 * T - 1
    apply_half = ORBIT["kernel"](n, half_sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, half_sign, T, a, r + 1, apply_half, args)
    lag = min(ceil(2 * sqrt(T)), (r - a) // 3)
    start = a + 1
    needed = {start, start + 1, start + lag, start + lag + 1}
    rows = {t: (full(positive), full(negative))
            for t, _, positive, negative, _, _, _ in states(n, floor, apply_half, r) if t in needed}
    sign = full(half_sign)
    kernel = fft.ifft(sign).real
    initial = rows[start + lag][1] - rows[start][1]
    f = full(receiver) * (initial > 0)
    f[0] = 0
    support = np.argsort(-f * initial, kind="stable")[:max(1, int(.06 * sqrt(n)))]
    support = support[f[support] > 0]
    assert len(support)
    g = np.zeros(n)
    local = kernel[(support[:, None] - support) % n]
    g[support] = np.linalg.solve(np.eye(len(support)) + local, f[support])
    h = fft.ifft(sign * fft.fft(g)).real
    cube = h**3
    spectrum = fft.fft(cube)
    maximum = np.max(abs(spectrum))
    bound = twist_bound(prime, n) * np.linalg.norm(g, 1)**3 / sqrt(n)
    assert maximum <= bound + 1e-15

    laws = []
    for t in (start, start + 1):
        u, v = rows[t]
        u_next, v_next = rows[t + lag]
        raw = np.maximum(-h * (v_next - v), 0)
        raw[np.maximum(u, u_next) > args.height_factor / T] = 0
        raw[np.r_[support, 0]] = 0
        assert raw.sum() > 0
        laws.append(raw / raw.sum())

    zeta = np.sign(h) * laws[0]
    spectrum *= fft.fft(zeta).conj()
    local_score = np.dot(abs(h)**3, laws[0])
    error = abs(fft.ifft(spectrum)[0].real - local_score)
    block_mean = (rows[start + lag][1] + rows[start + lag + 1][1]) / 2
    partners = (laws[1], block_mean / block_mean.sum())
    averages = []
    for b in partners:
        translated = fft.ifft(spectrum * fft.fft(b))
        supremum = np.max(abs(translated))
        assert supremum <= maximum * np.linalg.norm(zeta) * np.linalg.norm(b) + 1e-15
        averages.append(float(supremum / local_score))
    assert error < 1e-15
    return dict(same_position_error=float(error), normalized_fourier_maximum=float(maximum / bound),
                source_and_mean_average_ratios=averages)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--columns", type=int, nargs="+", default=[29, 97, 997])
    parser.add_argument("--height-factor", type=float, default=.08)
    parser.add_argument("--eta", type=float, default=.001)
    parser.add_argument("--level", type=float, default=0)
    parser.add_argument("--credit-cap", type=float, default=.35)
    parser.add_argument("--relative-credit", type=float, default=4)
    parser.add_argument("--comparability", type=float, default=.01)
    parser.add_argument("--band-factor", type=float, default=512)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    for prime in args.columns:
        print(json.dumps(dict(column_prime=prime, **check_columns(prime))), flush=True)
    for prime in args.primes:
        print(json.dumps(dict(orbit_prime=prime, **replay(prime, args))), flush=True)


if __name__ == "__main__":
    main()
