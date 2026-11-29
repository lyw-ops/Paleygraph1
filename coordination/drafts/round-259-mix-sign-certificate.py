"""Outward enclosures of the signed R259 input variation at specified primes."""

import argparse
from math import isqrt

from flint import acb, arb, ctx


def symbol_on_squares(p):
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p) + 1))
    n = (p - 1) // 2
    generator = next(g for g in range(2, p)
                     if len({pow(g, j, p) for j in range(p - 1)}) == p - 1)
    values = [pow((1 - pow(generator, 2 * j, p)) % p, n, p) for j in range(n)]
    return [-1 if value == p - 1 else value for value in values]


def enclose(p, eta):
    symbol = symbol_on_squares(p)
    n = len(symbol)
    T = next(t for t in range(1, n + 1) if t**3 >= n)
    a, b = isqrt(T), 4 * T

    def K(row):
        spectrum = acb.dft(row)
        return [z.real for z in acb.dft(
            [sign * value for sign, value in zip(symbol, spectrum)], inverse=True)]

    def centered(row):
        mean = sum(row) / n
        return [value - mean for value in row]

    k = [z.real for z in acb.dft(symbol, inverse=True)]
    warm2 = [arb(4)] + [arb(4) / (n * T)] * (n - 1)
    cold2 = [arb(4)] + [arb(0)] * (n - 1)
    warm = [arb(0)] * n
    cold = [arb(0)] * n
    credit = [arb(0)] * n
    trajectory = []
    for t in range(b):
        if t == a:
            prefix = cold
        cold_phi = [abs(value) if i else (value**2 + cold2[0]).sqrt()
                    for i, value in enumerate(cold)]
        warm_phi = [(value**2 + offset).sqrt() for value, offset in zip(warm, warm2)]
        assert all(value > 0 for value in warm_phi)
        if t > a:
            plus = [(value + phi) / 2 for value, phi in zip(warm, warm_phi)]
            qplus = 1 / plus[0]
            lam = [1 / (1 + 4 * (qplus * value)**2 / offset)
                   for value, offset in zip(plus, warm2)]
            M = [value / phi for value, phi in zip(warm, warm_phi)]
            trajectory.append((M, lam, warm[0], warm_phi[0]))
            credit = [a + b for a, b in zip(credit, plus)]
        cold = [(value + image) / 2 for value, image in zip(cold, K(cold_phi))]
        warm = [(value + image) / 2 for value, image in zip(warm, K(warm_phi))]
        assert all(value.is_finite() for value in warm + cold)

    threshold = eta * (b - a) / arb(n).sqrt()
    margin = [-x - abs(y) - f - threshold for x, y, f in zip(cold, prefix, credit)]
    hinge = [arb(0)]
    for value in margin[1:]:
        assert value > 0 or value < 0
        hinge.append(value if value > 0 else arb(0))
    norm = sum(entry**2 for entry in hinge).sqrt()
    assert norm > 0
    terminal = [entry / norm for entry in hinge]
    variation = arb(0)
    for t in range(1, len(trajectory)):
        _, previous_lam, zroot, phi_root = trajectory[t - 1]
        _, current_lam, _, _ = trajectory[t]
        changed = [v * (x - y) for v, x, y in zip(terminal, previous_lam, current_lam)]
        u = centered(changed)
        for M, _, _, _ in reversed(trajectory[t:]):
            observed = K(u)
            slope_row = centered([m * h for m, h in zip(M, observed)])
            u = [(x + y) / 2 for x, y in zip(u, slope_row)]
        r = sum(k_i * u_i for k_i, u_i in zip(k, u))
        variation -= zroot * r + phi_root * u[0]
    return variation, sum(entry > 0 for entry in hinge)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--precision", type=int, default=1024)
    parser.add_argument("--primes", nargs="+", type=int, default=[2069, 2273])
    args = parser.parse_args()
    ctx.prec = args.precision
    for p in args.primes:
        variation, receiver_size = enclose(p, arb(1) / 200)
        assert variation < 0 or variation > 0
        print(f"{p} support={receiver_size} J_mix={variation.str(19)}", flush=True)


if __name__ == "__main__":
    main()
