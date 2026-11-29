"""Outward sign checks for cold visits on the original charged receiver."""

import argparse
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, ctx


def certify(p, symbol_on_squares):
    symbol = symbol_on_squares(p)
    n = len(symbol)
    T = next(t for t in range(1, n + 1) if t**3 >= n)
    a, b = isqrt(T), 4 * T

    def K(row):
        spectrum = acb.dft(row)
        return [z.real for z in acb.dft(
            [s * f for s, f in zip(symbol, spectrum)], inverse=True)]

    width2 = [arb(4)] + [arb(4) / (n * T)] * (n - 1)
    cold = [arb(0)] * n
    warm = [arb(0)] * n
    cold_radius = arb(0)
    warm_radius = arb(0)
    warm_credit = [arb(0)] * n
    cold_rows = []

    def enclosure(center, radius):
        return [arb(value, radius) for value in center]

    def advance(center, radius, phi):
        image = [(x + value) / 2 for x, value in zip(center, K(phi))]
        assert all(value.is_finite() for value in image)
        defect = sum(value.rad()**2 for value in image).sqrt().upper()
        # The exact midpoint update is 1-Lipschitz in the counting norm.
        return [value.mid() for value in image], (radius + defect).upper()

    for t in range(b):
        if t == a:
            prefix = enclosure(cold, cold_radius)
        phi_c = [(cold[0]**2 + 4).sqrt()] + [abs(x) for x in cold[1:]]
        phi_w = [(x**2 + w).sqrt() for x, w in zip(warm, width2)]
        if t > a:
            cold_rows.append(enclosure(cold, cold_radius))
            # A_+ is 1-Lipschitz in its actual input coordinate.
            warm_credit = [debit + arb(0, warm_radius) + (x + f) / 2
                           for debit, x, f in zip(warm_credit, warm, phi_w)]
        cold, cold_radius = advance(cold, cold_radius, phi_c)
        warm, warm_radius = advance(warm, warm_radius, phi_w)
    threshold = arb(b - a) / (200 * arb(n).sqrt())
    margins = [-x - abs(y) - f - threshold
               for x, y, f in zip(enclosure(cold, cold_radius), prefix, warm_credit)]
    assert all(margin > 0 or margin < 0 for margin in margins[1:])
    support = [i for i in range(1, n) if margins[i] > 0]
    assert support
    events = []
    for t, row in enumerate(cold_rows, start=a + 1):
        assert all(row[i] > 0 or row[i] < 0 for i in support)
        for i in support:
            if row[i] > 0:
                events.append((t, i, row[i].str(17), margins[i].str(17)))
    print(f"p={p} support={len(support)} a+1={a+1} strict_positive_cold_events={events}",
          flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=256)
    parser.add_argument("--primes", nargs="+", type=int, default=[5077, 6257, 8669])
    args = parser.parse_args()
    ctx.prec = args.precision
    source = Path(__file__).with_name("round-259-mix-sign-certificate.py")
    symbol_on_squares = run_path(str(source))["symbol_on_squares"]
    for p in args.primes:
        certify(p, symbol_on_squares)


if __name__ == "__main__":
    main()
