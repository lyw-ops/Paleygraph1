"""Binary64 replay of the R302 clipped short prefix on the frozen field symbols."""
from argparse import ArgumentParser
from math import sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import dct, irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from square_control import square_field_sign
from theta import paley_sign


def ceil_root(value, degree):
    lo, hi = 0, 1
    while hi ** degree < value:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid ** degree < value:
            lo = mid
        else:
            hi = mid
    return hi


def screen(symbol, side, diagnostics=False):
    n = len(symbol)
    T = ceil_root(n, 3)
    a = ceil_root(T ** 3, 4)
    cap_sq = T / n
    sign = side * symbol[:n // 2 + 1]
    k = irfft(sign, n)
    kernels = [rfft(k ** j) for j in (2, 3, 4)]
    x = np.zeros(n)
    Q = B = full = C = D = 0.
    if diagnostics:
        order = np.argsort(np.abs(k), kind="stable")
        count = np.searchsorted(np.cumsum(np.abs(k[order])), .5, side="right")
        removed = np.zeros(n)
        removed[order[:count]] = k[order[:count]]
        removed_symbol = rfft(removed)
        witness = n * np.abs(k) / sqrt(2 * n + 1)
        removed_work = tensor_test = 0.
    for t in range(a):
        v = np.abs(x)
        mark = np.hypot(2., x[0])
        v[0] = 0.
        y = irfft(sign * rfft(v), n)
        phi = v.copy()
        phi[0] = mark
        forcing = irfft(sign * rfft(phi), n)
        np.testing.assert_allclose(forcing, y + mark * k, atol=2e-13, rtol=0.)
        nxt = (x + forcing) / 2
        psi = nxt * np.minimum(nxt ** 2, cap_sq)
        Q += n * np.dot(nxt, psi)
        B += n * np.dot(y, psi)
        full += n * np.dot(forcing, psi)

        w = v - v.mean()
        if diagnostics:
            removed_work += n * np.dot(psi, irfft(removed_symbol * rfft(v), n))
            if t >= (a + 9) // 10:
                z = witness * w / sqrt(n)
                s1, s2 = z.sum(), np.dot(z, z)
                s3, s4 = (z ** 3).sum(), np.dot(z ** 2, z ** 2)
                tensor_test += s1 ** 4 - 6 * s1 ** 2 * s2 + 3 * s2 ** 2 + 8 * s1 * s3 - 6 * s4
        u2, u3, u4 = [irfft(kernel * rfft(w ** j), n)
                      for j, kernel in zip((2, 3, 4), kernels)]
        y2 = y ** 2
        repeated = n * np.sum(6 * u2 * y2 - 8 * u3 * y - 3 * u2 ** 2 + 6 * u4)
        raw = n * np.dot(y2, y2)
        clip_loss = n * np.dot(y2, np.maximum(y2 - cap_sq, 0.))
        clipped = n * np.dot(y2, np.minimum(y2, cap_sq))
        np.testing.assert_allclose(raw - clip_loss, clipped, atol=1e-10, rtol=2e-13)
        C += clipped
        D += (raw - repeated) - clip_loss
        x = nxt
    assert Q - 1e-10 <= full <= 3 * Q + 1e-10
    if diagnostics:
        assert abs(removed_work) <= .5 * Q + 1e-10
        print(f"  removed={count} removed/sqrt(n)={count/sqrt(n):.4f} "
              f"removed_B/Q={removed_work/Q:.8f} tail_witness/n^2={tensor_test/(a+1):.8g}")
    return T, a, np.array([Q, B, full, C, D]) / ((a + 1) * sqrt(T))


def check_last_square():
    """Use the inversion-even grid, its counting weights, and C minus repeats."""
    symbol = square_field_sign(1009)
    n = len(symbol)
    sign = symbol[:n // 2 + 1].astype(float)
    T, a = ceil_root(n, 3), ceil_root(ceil_root(n, 3) ** 3, 4)
    k = dct(sign, type=1) / n
    kernels = [dct(k ** j, type=1) for j in (2, 3, 4)]

    def total(z):
        return z[0] + z[-1] + 2 * z[1:-1].sum()

    def convolve(z, spectrum):
        return dct(spectrum * dct(z, type=1), type=1) / n

    result = 0.
    x = np.zeros_like(k)
    for t in range(a):
        mark = np.hypot(x[0], 2.)
        v = np.abs(x)
        v[0] = 0.
        w = v - total(v) / n
        y = convolve(w, sign)
        u2, u3, u4 = [convolve(w ** j, spec) for j, spec in zip((2, 3, 4), kernels)]
        y2 = y ** 2
        result += n * total(y2 * np.minimum(y2, T / n) - 6 * u2 * y2
                            + 8 * u3 * y + 3 * u2 ** 2 - 6 * u4)
        x = (x + y + mark * k) / 2
    print(f"1009^2 DCT-I D/sqrtT={result / ((a + 1) * sqrt(T)):.12f}")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--large", action="store_true", help="include the third pair")
    parser.add_argument("--diagnostics", action="store_true", help="test the deletion and tensor witness")
    parser.add_argument("--check-last-square", action="store_true", help="only run the even-grid cross-check")
    args = parser.parse_args()
    if args.check_last_square:
        check_last_square()
        return
    pairs = [(10009, 103), (100049, 317)]
    if args.large:
        pairs.append((1032193, 1009))
    print("order side T a Q/sqrtT B/sqrtT Bfull/sqrtT C/sqrtT D/sqrtT", flush=True)
    for prime, base in pairs:
        for order, symbol in ((prime, paley_sign(prime)), (base ** 2, square_field_sign(base))):
            assert symbol[0] == 0 and np.array_equal(symbol[1:], symbol[:0:-1])
            forward = None
            for side in (1, -1):
                T, a, metrics = screen(symbol, side, args.diagnostics and side == 1)
                print(order, side, T, a, *(f"{x:.8f}" for x in metrics), flush=True)
                if side == 1:
                    forward = metrics
                else:
                    np.testing.assert_allclose(metrics, forward, atol=1e-12, rtol=0.)


if __name__ == "__main__":
    main()
