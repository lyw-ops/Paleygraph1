"""R304 isolated replay. Run with python -B from the packet root."""
from fractions import Fraction
from math import sqrt

import numpy as np
from flint import acb, arb, ctx, fmpz_poly, fq_default_ctx
from scipy.fft import rfft, irfft


def signs(p, h):
    """Generate all nonzero squares, checking the cycle length exactly."""
    field = fq_default_ctx(p, h, "a")
    one = field.one()
    n = (p**h - 1) // 2
    candidates = (field(i) for i in range(2, p)) if h == 1 else (field.gen(),)
    for g in candidates:
        u, step = one, g*g
        cycle = []
        while True:
            cycle.append(u)
            u *= step
            if u == one:
                break
        if len(cycle) == n:
            break
    else:
        raise ValueError("no generator of the square subgroup")
    squares = set(cycle)
    s = [0 if u == one else 1 if one - u in squares else -1 for u in cycle]
    assert s[1:] == s[:0:-1] and sum(s) == -1
    return s


def cyclic_square(coeff):
    poly = fmpz_poly(coeff)**2
    n = len(coeff)
    return [int(poly[i] + poly[i+n]) for i in range(n)]


def exact_controls(s):
    c = cyclic_square(s)
    assert c[0] == len(s) - 1
    quartic = cyclic_square(c)
    assert quartic[0] == sum(x*x for x in c)
    results = []
    for coeff in (c, quartic):
        modulus = max(abs(v) for v in coeff[1:])
        results.append(Fraction(modulus, coeff[0]))
        print("integer maximum, identity coefficient, reduced ratio:",
              modulus, coeff[0], results[-1])
    return results


def horizon(n):
    t = 1
    while t**3 < n:
        t += 1
    return t, 4*t


def update(x, sign_half):
    phi = abs(x)
    phi[0] = np.hypot(x[0], 2)
    field = irfft(sign_half * rfft(phi), n=len(x))
    return (x + field) / 2, phi


def finite(s, side):
    n = len(s)
    _, b = horizon(n)
    half = side * np.array(s[:n//2 + 1])
    k = irfft(half, n=n)
    nu = k**4
    nu /= nu.sum()
    weight = nu - 1/n
    x = np.zeros(n)
    diff = 0.
    form_diff = 0.
    uniform = 0.
    kinetic = 0.

    def correction(y):
        autocorr = irfft(abs(rfft(y))**2, n=n)
        return -np.dot(weight, autocorr) / 2

    for _ in range(b):
        nxt, phi = update(x, half)
        pos, neg = (phi + x)/2, (phi - x)/2
        contact = irfft(rfft(pos) * rfft(neg).conj(), n=n)
        diff -= np.dot(weight, contact)
        uniform += 1 - phi.sum()**2 / (4*n)
        v = nxt - x
        kinetic += np.dot(v, v)
        form_diff += correction(v)
        x = nxt
    assert abs(diff - form_diff - correction(x)) < 2e-11
    assert abs(2*uniform - np.dot(x, x) - kinetic) < 2e-11
    print(f"finite q={2*n+1} side={side:+} b={b} quartic-uniform={diff:.14f}")
    return diff


def interval13(s, side):
    """Exact cosine pairs for Z/6; Arb direct contact sum, no FFT."""
    assert s == [0, 1, -1, -1, -1, 1]
    n = len(s)
    twocos = [2, 1, -1, -2, -1, 1]
    k = [arb(side * sum(val * twocos[i*j % n] for j, val in enumerate(s)))
         / (2*n) for i in range(n)]
    mass = sum(v**4 for v in k)
    nu = [v**4 / mass for v in k]
    x = [arb(0)] * n
    diff = arb(0)
    for _ in range(8):
        phi = [abs(v) for v in x]
        phi[0] = (x[0]*x[0] + 4).sqrt()
        pos = [(u+v)/2 for u, v in zip(phi, x)]
        neg = [(u-v)/2 for u, v in zip(phi, x)]
        corr = [sum(pos[i]*neg[(i-d) % n] for i in range(n)) for d in range(n)]
        diff += sum(phi)**2 / (4*n) - sum(w*c for w, c in zip(nu, corr))
        x = [(x[i] + sum(k[(i-j) % n]*v for j, v in enumerate(phi)))/2
             for i in range(n)]
    assert arb("0.10901132") < diff < arb("0.10901134")
    print(f"outward p=13 side={side:+}:", diff.str(22))


def interval_finite(s, expected):
    """Enclose the centered endpoint and kinetic Fourier forms on the plus side."""
    n = len(s)
    row = cyclic_square(cyclic_square(s))
    # DFT is unnormalized, so Parseval needs 1/n. The zeroth mode cancels.
    coef = [arb(0)] + [-arb(z)/(2*n*row[0]) for z in row[1:]]

    def correction(y):
        return sum(c * (z.real*z.real + z.imag*z.imag) for c, z in zip(coef, acb.dft(y)))

    _, b = horizon(n)
    x = [arb(0)] * n
    total = arb(0)
    with ctx.workprec(2048 if n == 2456 else 640):
        for _ in range(b):
            phi = [abs(u) for u in x]
            phi[0] = (x[0]*x[0] + 4).sqrt()
            kphi = acb.dft([u*z for u, z in zip(s, acb.dft(phi))], inverse=True)
            nxt = [(u + z.real)/2 for u, z in zip(x, kphi)]
            total += correction([v-u for u, v in zip(x, nxt)])
            x = nxt
        total += correction(x)
        assert total < 0 and abs(total - arb(str(expected))) < arb("6e-13")
        print(f"outward q={2*n+1} plus:", total.str(22))


def half_turn(s, side):
    n = len(s)
    t, b = horizon(n)
    r = 1 - 1/b
    count = 36*b
    half = side * np.array(s[:n//2+1])
    x = np.zeros(n)
    direct = 0.
    positive = 0.
    for step in range(count):
        nxt, phi = update(x, half)
        v = nxt - x
        pos, neg = (phi + x)/2, (phi - x)/2
        contact = np.dot(pos, np.roll(neg, n//2))
        weight = r**step / b
        direct += weight * (1 - contact)
        dx = x - np.roll(x, n//2)
        dv = v - np.roll(v, n//2)
        positive += weight * (np.dot(dx, dx)/(b-1) + np.dot(dv, dv))/4
        x = nxt
    # The omitted direct tail is <= r^count (count + b) before scaling.
    # Prove its printed ceiling with exact rational arithmetic (sqrt(T) < 5).
    assert t < 25
    assert 5 * Fraction(b-1, b)**count * (count+b) < Fraction(3, 10**12)
    assert abs(direct - positive) * sqrt(t) < 1e-11
    print(f"half-turn q={2*n+1} side={side:+} T={t} b={b} N={count}",
          f"scaled direct={sqrt(t)*direct:.12f} form={sqrt(t)*positive:.12f}")
    return sqrt(t)*direct


def main():
    ctx.prec = 192
    small = signs(13, 1)
    for side in (1, -1):
        interval13(small, side)
    cases = [(1009, 1, Fraction(11396, 126671), -0.041833672502),
             (31, 2, Fraction(37948, 349245), -0.192199293352),
             (17, 3, Fraction(426716, 9121325), -0.025623453931)]
    for p, h, ratio, difference in cases:
        s = signs(p, h)
        print(f"q={p}^{h}, n={len(s)}")
        assert exact_controls(s)[1] == ratio
        interval_finite(s, difference)
        for side in (1, -1):
            assert abs(finite(s, side) - difference) < 6e-13
    for p, h, side, quoted in [(103, 2, -1, 0.162785), (10009, 1, 1, 0.201594)]:
        s = signs(p, h)
        if h == 2:
            stride = len(s) // (p-1)
            assert stride == 52 and all(i % 2 == 0 for i in range(0, len(s), stride))
        assert abs(half_turn(s, side) - quoted) < 5e-7


if __name__ == "__main__":
    main()
