from fractions import Fraction
from math import sqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, ctx
import numpy as np
from scipy.fft import fft, ifft

root = Path.cwd()
finite_fields = run_path(root / "research/paley-298-finite-field-cold-terminal-energy-check.py")
square_field_sign = finite_fields["square_field_sign"]
paley_sign = finite_fields["paley_sign"]
extensions = finite_fields["extensions"]
window = finite_fields["window"]


def cycle_convolution(x, y):
    out = np.convolve(x, y)
    out[:len(x)-1] += out[len(x):]
    return out[:len(x)]


def shift_deficits(weights, row):
    spectrum = abs(fft(row))**2
    return 2*(np.dot(row, row)-np.dot(weights, ifft(spectrum).real))


def finite(symbol, side, weights):
    n = len(symbol)
    b = 4*window(n)
    row = np.zeros(n)
    uniform = np.full(n, 1/n)
    uniform_deficit = weighted_difference = 0.
    for _ in range(b):
        phi = abs(row)
        phi[0] = np.hypot(row[0], 2.)
        after = (row + ifft(side * symbol * fft(phi)).real)/2
        v = after-row
        uniform_deficit += 1-phi.sum()**2/(4*n)
        weighted_difference += (shift_deficits(weights, v)-shift_deficits(uniform, v))/4
        row = after
    weighted_difference += (shift_deficits(weights, row)-shift_deficits(uniform, row))/4
    return uniform_deficit, weighted_difference


def small_interval():
    ctx.prec = 192
    base_symbol = [0, 1, -1, -1, -1, 1]
    n = len(base_symbol)
    b = 4*window(n)
    for side in (1, -1):
        symbol = [side*value for value in base_symbol]
        kernel = [v.real for v in acb.dft(symbol, inverse=True)]
        powers = [value**4 for value in kernel]
        scale = sum(powers)
        correction = [y/scale - arb(1)/n for y in powers]
        row = [arb(0)]*n
        delta = arb(0)
        for _ in range(b):
            phi = [abs(v) for v in row]
            phi[0] = (row[0]**2+4).sqrt()
            positive = [(a+x)/2 for a, x in zip(phi, row)]
            negative = [(a-x)/2 for a, x in zip(phi, row)]
            delta -= sum(correction[d]*sum(positive[i]*negative[(i-d)%n] for i in range(n)) for d in range(n))
            row = [(x+v.real)/2 for x,v in zip(row, acb.dft([z*sign for z, sign in zip(acb.dft(phi), symbol)], inverse=True))]
        assert delta > arb("0.10901132") and delta < arb("0.10901134")
        print("192-bit outward p=13", side, delta.str(30))


def half_displacement(symbol, side):
    n = len(symbol)
    assert n%2 == 0
    T = window(n)
    b = 4*T
    rho = (b-1)/b
    horizon = 40*b
    row = np.zeros(n)
    total = 0.
    weight = 1/b
    for _ in range(horizon):
        phi = abs(row)
        phi[0] = np.hypot(row[0], 2.)
        after = (row + ifft(side*symbol*fft(phi)).real)/2
        v = after-row
        dz = row - np.roll(row, n//2)
        dv = v - np.roll(v, n//2)
        total += weight*(np.dot(dz, dz)/(b-1) + np.dot(dv, dv))/4
        weight *= rho
        row = after
    tail_bound = sqrt(T)*rho**horizon*(2*(horizon+b-1)/(b-1)+1)
    return T, b, horizon, sqrt(T)*total, tail_bound


for label, raw, ratio, expected in (
    ("13", paley_sign(13), None, 0.10901133),
    ("1009", paley_sign(1009), Fraction(11396,126671), -0.041833672502),
    ("31^2", square_field_sign(31), Fraction(37948,349245), -0.192199293352),
    ("17^3", extensions(17,3), Fraction(426716,9121325), -0.025623453931),
):
    symbol = np.asarray(raw, dtype=np.int64)
    c = cycle_convolution(symbol, symbol)
    cc = cycle_convolution(c, c)
    assert c[0] == len(c)-1 and cc[0] == np.dot(c, c)
    actual = Fraction(int(max(abs(cc[1:]))), int(cc[0]))
    if ratio is not None:
        assert actual == ratio, (label, actual, ratio)
    powers = ifft(symbol).real**4
    weights = powers/powers.sum()
    assert np.max(abs(fft(weights).real-cc/cc[0]))<1e-12
    for side in (1, -1):
        gap, error = finite(symbol, side, weights)
        assert abs(error-expected)<2e-8
        print("exact Fourier and binary64 finite", label, side, actual, f"uniform={gap:.12f}", f"weighted-minus-uniform={error:.12f}")

small_interval()
for label, symbol, expected in (
    ("103^2", square_field_sign(103), 0.162785),
    ("10009", paley_sign(10009), 0.201594),
):
    for side in (1,-1):
        T, b, horizon, normalized, tail = half_displacement(symbol, side)
        assert abs(normalized-expected)<2e-6
        print("binary64 Abel and exact-trajectory tail bound formula", label, side, T, b, horizon, f"{normalized:.12f}", f"{tail:.3g}")
