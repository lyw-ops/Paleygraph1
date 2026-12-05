"""Replay the affine overlap inequalities and sample them on the R296 receiver."""

import argparse
from math import isqrt, log, sqrt
from runpy import run_path

from flint import acb, arb, ctx


def square_norm(values):
    return sum((squared_magnitude(value) for value in values), arb(0))


def squared_magnitude(value):
    return value.real*value.real + value.imag*value.imag


def close(left, right):
    error = left - right
    assert error.contains(0) and abs(error) < arb("1e-50")


def check_field(q, symbol):
    signs = [int(s) for s in symbol]
    n = len(signs)
    for x, sign in enumerate(signs):
        assert sign * signs[(x+n//2) % n] == signs[2*x % n]

    round_trips = 0
    f = [acb((j % 7) - 2 if j % 2 else (j % 5) - 1) for j in range(n)]
    h = [acb((j % 11) - 5) for j in range(n)]
    fourier = acb.dft(f)
    h_fourier = acb.dft(h)
    positive_norm = (square_norm(z for z, s in zip(fourier, signs) if s == 1)/n).sqrt()
    h_error = (square_norm(z for z, s in zip(h_fourier, signs) if s != -1)/n).sqrt()
    parity_norm = min(square_norm(f[::2]), square_norm(f[1::2])).sqrt()
    for t in (0, 1, 3, n//2):
        phase = acb.dft([int(j == t) for j in range(n)])
        roots = [acb(0) for _ in range(n)]
        for x, (z, shift) in enumerate(zip(fourier, phase)):
            roots[2*x % n] += z * shift
        pulled = [f[(2*j-t) % n] for j in range(n)]
        for actual, expected in zip(acb.dft(pulled), roots):
            close(actual, expected)
            round_trips += 1
        compressed_squared = square_norm(z for z, s in zip(roots, signs) if s == -1)/n
        projected_bound = 2*positive_norm + arb(2).sqrt()*parity_norm
        assert compressed_squared < projected_bound*projected_bound + arb("1e-50")
        paired = abs(sum((u.conjugate()*v for u, v in zip(h, pulled)), acb(0)))
        bound = square_norm(h).sqrt()*projected_bound + arb(2).sqrt()*square_norm(f).sqrt()*h_error
        assert paired < bound + arb("1e-50")

    m = max(1, round(n/sqrt(q)))
    m_cr = n/arb(q).sqrt()
    sets = [set(range(m)), {(2*i) % n for i in range(m)}, {(j*j+j) % n for j in range(m)}]
    inequalities = 0
    for sites in sets:
        size = len(sites)
        powers = acb.dft([int(j in sites) for j in range(n)])
        signed_energy = sum((squared_magnitude(z)*s for z, s in zip(powers, signs)), arb(0))/(n*size)
        minority = min(sum(j % 2 == 0 for j in sites), sum(j % 2 == 1 for j in sites))
        for t in (0, 1, 2, m//4, m//2, n//2):
            r = arb(sum((j+t) % n not in sites for j in sites))/size
            slope = (1-2*size/m_cr*r).max(arb(0))
            lower = r*slope*slope/8
            for side in (-1, 1):
                assert lower < 1-side*signed_energy + arb("1e-50")
                inequalities += 1
            returns = arb(sum((2*j-t) % n in sites for j in sites))/size
            upper = (arb(2*minority)/size).sqrt()+2*(2*(1+signed_energy)).sqrt()
            assert returns < upper + arb("1e-50")
            inequalities += 1
    progressions = 0
    for period in range(1, n+1):
        if n % period:
            continue
        length = min(period, int(9*n/(8*sqrt(q))))
        if length < 3:
            continue
        step = n//period
        transform = acb.dft([int(j % step == 0 and j//step < length) for j in range(n)])
        energy = sum((squared_magnitude(z)*s for z, s in zip(transform, signs)), arb(0))/(n*length)
        assert 1+energy > arb(1)/512
        progressions += 1
    return round_trips, inequalities, progressions


def check_square_controls(control):
    for r in (13, 41, 103):
        symbol = control["square_symbol"](r)
        n = len(symbol)
        step = r-1
        comb = range(0, n, step)
        assert step % 2 == 0 and all((2*j) % n in comb for j in comb)
        assert list(symbol[::len(comb)]) == [0]+[1]*(step-1)
        ordinary = 2-arb(1)/step
        reverse = arb(1)/step
        assert 2*(2*reverse).sqrt() < 1
        print(f"{r}^2 subfield comb, affine return 1, "
              f"ordinary deficit {ordinary.str(12)}, reversed deficit {reverse.str(12)}")


def receiver_probe(control, kind, base, side):
    import numpy as np
    from scipy.fft import irfft, rfft

    q = base if kind == "prime" else base**2
    symbol = control[f"{kind}_symbol"](base)
    n = len(symbol)
    T = control["window"](n)
    a, b = isqrt(T), 4*T
    lag, aperture = int(a/log(T+2)), int(T**0.15)
    multiplier = side*symbol[:n//2+1]

    def K(row):
        return irfft(multiplier*rfft(row), n=n)

    last, first, A, A0, omega, *_ = control["endpoints"](n, T, a, b, lag, aperture, K)
    threshold = (b-a)/(200*sqrt(n))
    hinge = np.maximum(-last-np.abs(first)-omega-threshold, 0)
    hinge[0] = 0
    sites = hinge > 0
    m = int(sites.sum())
    print(f"{kind} {q} side {side:+d}: m={m}, m/m_cr={m*sqrt(q)/n:.8f}, "
          f"H/N={np.linalg.norm(hinge)/T**0.25:.9f}")
    if not m:
        return
    for name, vector in (("indicator", sites.astype(float)), ("receiver_depth", (A-A0)*sites)):
        vector /= np.linalg.norm(vector)
        parity_mass = min(vector[::2]@vector[::2], vector[1::2]@vector[1::2])
        dilation = np.zeros(n)
        np.add.at(dilation, (2*np.arange(n)) % n, vector)
        best_return = float(irfft(rfft(dilation)*rfft(vector).conj(), n=n).max())
        excess = best_return-sqrt(2*parity_mass)
        phase = float(vector@(vector+K(vector)))
        print(f"  {name}: minority={parity_mass:.9f}, "
              f"return={best_return:.9f}, deficit={phase:.9f}, "
              f"ordinary_lower={max(excess, 0)**2/8:.9f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receiver", action="store_true")
    args = parser.parse_args()
    control = run_path("coordination/drafts/round-296-square-order-control-check.py")
    if args.receiver:
        for kind, base, side in (("prime", 10009, 1), ("prime", 1032193, 1),
                                 ("prime", 1032193, -1), ("square", 103, 1),
                                 ("square", 103, -1), ("square", 317, -1),
                                 ("square", 1009, 1), ("square", 1009, -1)):
            receiver_probe(control, kind, base, side)
    else:
        ctx.prec = 1024
        cases = [(p, control["prime_symbol"](p)) for p in (181, 401, 433, 601)]
        cases += [(r*r, control["square_symbol"](r)) for r in (13, 29, 41)]
        counts = [check_field(q, symbol) for q, symbol in cases]
        identities, inequalities, progressions = (sum(col) for col in zip(*counts))
        check_square_controls(control)
        print(f"{identities} affine pullback coefficient identities, "
              f"{inequalities} overlap inequalities, {progressions} progression gaps")
