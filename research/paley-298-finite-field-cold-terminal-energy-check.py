"""Bounded physical cold-orbit checks for the terminal energy."""
import argparse
from math import sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from square_control import square_field_sign
from theta import paley_sign, prime_divisors


def window(n):
    t = 1
    while t**3 < n:
        t += 1
    return t


def floating(symbol, side, mark=0):
    n = len(symbol)
    assert symbol[0] == 0 and np.all(abs(symbol[1:]) == 1)
    assert np.array_equal(symbol[1:], symbol[:0:-1])
    half = side * symbol[:n // 2 + 1]
    t = window(n)
    x = np.zeros(n)
    mean_squared_sum = 0.0
    kinetic = 0.0
    for _ in range(4 * t):
        phi = abs(x)
        phi[mark] = np.hypot(x[mark], 2)
        nxt = (x + irfft(half * rfft(phi), n=n)) / 2
        velocity = nxt - x
        mean_squared_sum += phi.sum() ** 2 / (4 * n)
        kinetic += np.sum(velocity**2)
        x = nxt
    energy = np.sum(x**2)
    b = 4 * t
    assert abs(energy + 2 * mean_squared_sum + kinetic - 2 * b) < 1e-9
    assert kinetic <= 4 * sqrt(b)
    root_q = sqrt(2 * n + 1)
    upper = 2 * b - (root_q - 1) / (root_q + 1) * (b - 2) ** 2 / b
    assert energy <= upper
    return x, energy, energy / sqrt(t)


def extensions(p, degree):
    from flint import fq_default_ctx

    field = fq_default_ctx(p, degree, "a")
    g = field.gen()
    q = p**degree
    assert q % 4 == 1 and g ** (q - 1) == field.one()
    assert all(g ** ((q - 1) // ell) != field.one() for ell in prime_divisors(q - 1))
    n = (q - 1) // 2
    values = {field.zero(): 0, field.one(): 1, -field.one(): -1}
    return np.array([values[(field.one() - g ** (2 * i)) ** n] for i in range(n)])


def diagnostics():
    for kind, base, side in [
        ("prime", 10009, 1), ("square", 103, -1),
        ("prime", 10009, -1), ("square", 103, 1),
        ("prime", 5, 1), ("prime", 13, 1), ("square", 3, -1),
        ("square", 5, -1), ("prime", 100049, 1), ("square", 317, -1),
    ]:
        signs = paley_sign(base) if kind == "prime" else square_field_sign(base)
        x, e, r = floating(signs, side)
        other, _, _ = floating(signs, -side)
        assert np.max(abs(x + other)) < 1e-12
        if base in (10009, 103):
            shifted, _, _ = floating(signs, side, len(x) // 2)
            assert np.max(abs(shifted - np.roll(x, len(x) // 2))) < 1e-12
        print(kind, base, side, len(x), window(len(x)), f"{e:.10f}", f"{r:.10f}")
    for p, degree in [(3, 4), (5, 3), (3, 6), (3, 8), (3, 10)]:
        signs = extensions(p, degree)
        x, energy, ratio = floating(signs, 1)
        y, _, _ = floating(signs, -1)
        assert np.max(abs(x + y)) < 1e-12
        print(f"extension {p}^{degree} both", len(x), window(len(x)), f"{energy:.10f}", f"{ratio:.10f}")


def intervals():
    from flint import acb, arb, ctx

    ctx.prec = 768
    for name, signs, side, bounds in [
        ("1009", paley_sign(1009), 1, ("1.77446", "1.77448")),
        ("31^2", square_field_sign(31), -1, ("3.05869", "3.05871")),
        ("1009", paley_sign(1009), -1, ("1.77446", "1.77448")),
        ("31^2", square_field_sign(31), 1, ("3.05869", "3.05871")),
        ("3^4", extensions(3, 4), 1, ("3.44355", "3.44357")),
    ]:
        mult = [side * int(value) for value in signs]
        n = len(mult)
        t = window(n)
        root_n = arb(n).sqrt()
        x = [arb(0)] * n
        for step in range(4 * t):
            phi = [abs(v) for v in x]
            phi[0] = (x[0]**2 + 4).sqrt()
            if step == 1:
                # x_1=K e_0, hence (K x_1)(0)=1-1/n exactly.
                gap = arb(n - 1) / n - sum(phi) / root_n
                if name != "3^4":
                    assert gap > arb("0.012") and gap < arb("0.014")
            f = acb.dft(phi)
            field = acb.dft([s * v for s, v in zip(mult, f, strict=True)], inverse=True)
            x = [(u + v.real) / 2 for u, v in zip(x, field, strict=True)]
        energy = sum(v**2 for v in x)
        ratio = energy / arb(t).sqrt()
        assert ratio.rad() < arb("1e-16")
        assert arb(bounds[0]) < ratio < arb(bounds[1])
        print(name, side, n, t, 4 * t, energy.str(14), ratio.str(14), gap.str(14))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--interval", action="store_true")
    if parser.parse_args().interval:
        intervals()
    else:
        diagnostics()
