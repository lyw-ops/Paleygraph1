"""Replay the square-field finite mark criterion at the original horizon."""
from math import log, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path.cwd() / "python"))
from square_control import square_field_sign


def horizon(n):
    T = 1
    while T**3 < n:
        T += 1
    return T, 4*T


def floating(r):
    symbol = square_field_sign(r)
    n = len(symbol)
    T, b = horizon(n)
    half = symbol[:n//2+1]
    root_n = sqrt(n)
    beta = (r-1)/root_n
    center = log(beta)

    def apply_k(row):
        return irfft(half*rfft(row), n=n)

    root = np.zeros(n)
    root[0] = 1
    k = apply_k(root)
    j = np.full(n, 1/root_n)
    a = np.zeros(n)
    a[::r-1] = beta
    negative_projection = (root - j/root_n - k)/2
    other = j + beta*negative_projection
    assert abs(a[0]*other[0]-1) < 1e-12
    assert np.min(other) > -1e-13
    assert np.max(abs(apply_k(a) - a + j)) < 1e-12
    assert np.max(abs(apply_k(other) + other - j)) < 1e-12

    x = np.zeros(n)
    F = np.zeros(n)
    X = np.zeros(n)
    angles = []
    marked_budget = 0.
    for _ in range(b):
        angles.append(np.arcsinh(x[0]/2))
        phi = abs(x)
        phi[0] = np.hypot(x[0], 2)
        X += x/b
        F += phi/b
        marked_budget += np.dot(k, x)-phi.sum()/root_n
        x = (x+apply_k(phi))/2
    energy = np.dot(x, x)
    mu = F.sum()/(2*root_n)
    minus = (F-X)/2
    plus = (F+X)/2
    assert abs(np.dot(a,minus) - (mu+np.dot(a,x)/b)) < 2e-12
    assert abs(np.dot(other,plus) - (mu-np.dot(other,x)/b)) < 2e-12
    g = np.mean(np.cosh(np.array(angles)-center)-1)+1-mu
    end = np.dot(a-other,x)/(2*b)
    variance = np.var(angles)
    norm_sq = r-2+beta**2/2
    lower = 4*b*b*g*g/norm_sq
    assert -1e-13 <= g <= end+1e-12
    assert lower <= energy+1e-11
    assert abs(marked_budget/b-(F[0]-2*mu-2*np.dot(k,x)/b-2*mu/root_n)) < 2e-12
    print(
        f"{r}^2 T={T} b={b} mean={np.mean(angles):.9f} var={variance:.9f} "
        f"G={g:.9f} boundary={end:.9f} E_b/sqrt(T)={energy/sqrt(T):.9f} "
        f"lower/sqrt(T)={lower/sqrt(T):.9f} S_b/b={marked_budget/b:.9f}",
        flush=True,
    )


def interval():
    from flint import acb, arb, ctx

    ctx.prec = 160
    r = 31
    symbol = [int(value) for value in square_field_sign(r)]
    n = len(symbol)
    T, b = horizon(n)
    root_n = arb(n).sqrt()
    beta = arb(r-1)/root_n
    center = beta.log()
    row = [arb(0)]*n
    radius = arb(0)
    mean = arb(0)
    cosh_gap = arb(0)
    mu = arb(0)
    for _ in range(b):
        angle = ((row[0] + arb(0, radius))/2).asinh()
        mean += angle/b
        cosh_gap += ((angle-center).cosh()-1)/b
        phi = [abs(x) for x in row]
        phi[0] = (row[0]**2+4).sqrt()
        mu += (sum(phi)/(2*root_n)+arb(0, radius/2))/b
        image = acb.dft(
            [value*z for value, z in zip(symbol, acb.dft(phi))], inverse=True
        )
        updated = [(x+z.real)/2 for x, z in zip(row, image)]
        radius = (radius + root_n*max(z.rad() for z in updated)).upper()
        row = [x.mid() for x in updated]

    g = cosh_gap+1-mu
    lower = 4*b*b*g**2/(r-2+beta**2/2)/arb(T).sqrt()
    norm = sum(x*x for x in row).sqrt()+arb(0, radius)
    scaled_energy = norm**2/arb(T).sqrt()
    assert arb('0.13925783') < g < arb('0.13925785')
    assert arb('0.93807749') < lower < arb('0.93807751')
    assert arb('3.05869800') < scaled_energy < arb('3.05869803')
    print(f"31^2 160-bit mean {mean.str(22)}")
    print(f"31^2 160-bit G {g.str(22)}")
    print(f"31^2 160-bit lower/sqrt(T) {lower.str(22)}")
    print(f"31^2 160-bit E_b/sqrt(T) {scaled_energy.str(22)}")


if __name__ == "__main__":
    for field_base in (31, 103, 317, 1009):
        floating(field_base)
    interval()
