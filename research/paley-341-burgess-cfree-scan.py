#!/usr/bin/env python3
"""R341 line D. Floating-point LP scan of the free codegree completion cost.

For a prime p = 1 mod 4 this solves the circulant dual LP of the free
completion (R201, R202 audit, "Consequence for subsequent work"):

    c_free(p) = max  sum_k w(k) H_k
    over probabilities w on the characters of Q = squares of F_p^*,
    w(k) = w(-k), whose inverse transform f vanishes on every nonedge
    position a (a in Q, chi(1-a) = -1).

Here H_0 = -h - n/2, H_k = p(2 X_k^2 - 1)/8 + 7/8 + 1/n for k != 0,
X_k = sum_{a in Q} chi(1-a) k(a) / sqrt(p), n = (p-1)/2, h = n/4 - 1/n.

Everything here is binary64 (HiGHS through SciPy). The numbers are
diagnostics [N], not certified intervals. Output: one line per prime.

Usage: paley-341-burgess-cfree-scan.py PMIN PMAX [STEP_KEEP] [NPROC]
"""
import sys
import math
import numpy as np
from scipy.optimize import linprog
from multiprocessing import Pool


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    r = int(math.isqrt(m))
    for d in range(3, r + 1, 2):
        if m % d == 0:
            return False
    return True


def primitive_root(p):
    fac = []
    m = p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    g = 2
    while True:
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
        g += 1


def setup(p):
    n = (p - 1) // 2
    g = primitive_root(p)
    g2 = g * g % p
    chi = np.zeros(p, dtype=np.int64)
    x = 1
    for j in range(p - 1):
        chi[x] = 1 if j % 2 == 0 else -1
        x = x * g % p
    a = np.empty(n, dtype=np.int64)
    x = 1
    for j in range(n):
        a[j] = x
        x = x * g2 % p
    sigma = chi[(1 - a) % p].astype(float)  # sigma[0] = 0
    return n, g, a, chi, sigma


def solve(p):
    n, g, a, chi, sigma = setup(p)
    # X_k for all k via FFT (sigma is real and inversion-even)
    X = np.fft.fft(sigma).real / math.sqrt(p)
    half = n // 2
    ks = np.arange(0, half + 1)
    mult = np.where((ks == 0) | (ks == half), 1.0, 2.0)
    h = n / 4 - 1 / n
    H = p * (2 * X[ks] ** 2 - 1) / 8 + 7 / 8 + 1 / n
    H[0] = -h - n / 2
    hstar = p / 8 + 7 / 8 + 1 / n
    js = np.arange(1, half + 1)
    nonedge = js[sigma[js] < 0]
    edge = js[sigma[js] > 0]
    # equality rows: f(0) = 1, f(j) = 0 on nonedge representatives
    rows = np.concatenate(([0], nonedge))
    Aeq = np.cos(2 * np.pi * np.outer(rows, ks) / n) * mult[None, :]
    beq = np.zeros(len(rows))
    beq[0] = 1.0
    res = linprog(-(H * mult), A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
    if res.status != 0:
        return (p, None)
    w = res.x  # weight per representative (multiply by mult for mass)
    mass = w * mult
    cfree = float(mass @ H)
    # structure of the optimizer
    f_all = np.cos(2 * np.pi * np.outer(np.arange(n), ks) / n) @ mass
    l1 = float(np.abs(f_all[1:]).sum())
    l2 = float((f_all ** 2).sum())
    theta_val = n * w[0]
    X2 = X[ks] ** 2
    m90 = float(mass[X2 >= 0.81].sum())
    m99 = float(mass[X2 >= 0.9801].sum())
    mplus = float(mass[X[ks] > 0].sum())
    supp = int((mass > 1e-12).sum())
    maxdens = float(n * w.max())
    chi2 = int(chi[2])
    return (p, chi2, cfree / p, (hstar - cfree) / p, theta_val / math.sqrt(p),
            l1 / math.sqrt(p), l2, m90, m99, mplus, supp, maxdens)


def main():
    pmin = int(sys.argv[1])
    pmax = int(sys.argv[2])
    keep = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    nproc = int(sys.argv[4]) if len(sys.argv) > 4 else 8
    primes = [q for q in range(pmin, pmax + 1) if q % 4 == 1 and is_prime(q)]
    primes = primes[::keep]
    print("# p chi(2) c_free/p deficit/p theta/sqrt(p) l1(f)/sqrt(p) l2(f)^2 "
          "mass(X^2>=.81) mass(X^2>=.9801) mass(X>0) support max_density",
          flush=True)
    with Pool(nproc) as pool:
        for r in pool.imap(solve, primes):
            if r[1] is None:
                print(r[0], "LP failed", flush=True)
            else:
                print("%d %+d %.6f %.6f %.4f %.4f %.3f %.4f %.4f %.4f %d %.2f" % r,
                      flush=True)


if __name__ == "__main__":
    main()
