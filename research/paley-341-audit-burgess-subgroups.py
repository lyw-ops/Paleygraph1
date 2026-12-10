#!/usr/bin/env python3
"""R341 line D audit. Independent scan of the S1 quantity at primes.

Written by the line D auditor, independently of the worker scripts (no import).

For a prime p = 1 mod 4, n = (p-1)/2, Q the nonzero squares, and every divisor m of n,
G_m is the subgroup of Q of order m, d = n/m its index in Q.  With
    tau(t) = sum_{c in F_p} chi(c (c-1) (c-t)),
the script computes
    M(m) = max over characters psi of G_m of Re sum_{t in G_m, t != 1} psi(t) tau(t).

Arithmetic.  The tau table is computed by one real FFT cross-correlation of the
integer sequences u(c) = chi(c(c-1)) and chi, then rounded; the script asserts that
every value was within 1e-6 of an integer, that tau(1) = -1, that |tau(t)| <= 2 sqrt p
for t != 0, 1 (Hasse), and that tau(t) = tau(1/t) on G_m.  With these checks the tau
table is exact.  The final DFT over G_m is binary64 (a sum of at most 4 sqrt(p)
integers of size at most 2 sqrt(p), so the absolute error is far below 1e-6 p).

Output (one line per prime, whitespace separated):
  p  wmax  m_at  d_at  w2max  nwin  dmax_le16...
where wmax is the max of M(m)/p over the S1 window sqrt(p)/2 <= m <= 4 sqrt(p),
(m_at, d_at) where it is attained, w2max the max over sqrt(p)/2 <= m < 2 sqrt(p),
nwin the number of divisors m in the window, and then 15 fields: max M(m)/p for
index d = 2, ..., 16 (or '-' when d does not divide n), over all of Q's subgroups
of that index (one per d).

Usage: paley-341-audit-burgess-subgroups.py PMIN PMAX [NPROC]
"""
import sys
import math
import numpy as np
from multiprocessing import Pool


def primes_1mod4(lo, hi):
    sieve = np.ones(hi + 1, dtype=bool)
    sieve[:2] = False
    for i in range(2, int(hi ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    return [int(x) for x in np.nonzero(sieve)[0] if x >= lo and x % 4 == 1]


def factor(m):
    fs, q = [], 2
    while q * q <= m:
        if m % q == 0:
            fs.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fs.append(m)
    return fs


def prim_root(p):
    fs = factor(p - 1)
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in fs):
        g += 1
    return g


def legendre_table(p):
    chi = -np.ones(p, dtype=np.int64)
    x = np.arange(1, p, dtype=np.int64)
    chi[(x * x) % p] = 1
    chi[0] = 0
    return chi


def tau_table(p, chi):
    c = np.arange(p, dtype=np.int64)
    u = chi * chi[(c - 1) % p]              # chi(c (c-1))
    # tau(t) = sum_c u(c) chi(c - t) = sum_x u(x + t) chi(x)
    F = np.fft.rfft(u.astype(float)) * np.conj(np.fft.rfft(chi.astype(float)))
    raw = np.fft.irfft(F, n=p)
    tau = np.rint(raw).astype(np.int64)
    assert np.max(np.abs(raw - tau)) < 1e-6
    assert tau[1] == -1
    lim = 2 * math.sqrt(p)
    assert np.all(np.abs(tau[2:]) <= lim + 1e-9)
    return tau


def subgroup_elements(p, g, m):
    h = pow(g, (p - 1) // m, p)
    el = np.empty(m, dtype=np.int64)
    x = 1
    for i in range(m):
        el[i] = x
        x = x * h % p
    return el


def run(p):
    n = (p - 1) // 2
    chi = legendre_table(p)
    tau = tau_table(p, chi)
    g = prim_root(p)
    rt = math.sqrt(p)
    res = {}
    divs = [m for m in range(2, n + 1) if n % m == 0]
    wanted = set(m for m in divs if 0.5 * rt <= m <= 4 * rt)
    wanted |= set(n // d for d in range(2, 17) if n % d == 0)
    for m in sorted(wanted):
        el = subgroup_elements(p, g, m)
        vals = tau[el].astype(float)
        inv = np.concatenate(([0], np.arange(m - 1, 0, -1)))
        assert np.array_equal(tau[el], tau[el][inv])   # tau(1/t) = tau(t)
        vals[0] = 0.0                                   # exclude t = 1
        res[m] = float(np.fft.fft(vals).real.max()) / p
    win = [(res[m], m) for m in res if 0.5 * rt <= m <= 4 * rt]
    win2 = [res[m] for m in res if 0.5 * rt <= m < 2 * rt]
    if win:
        wmax, mat = max(win)
        fields = ["%.6f" % wmax, str(mat), str(n // mat)]
    else:
        fields = ["-", "-", "-"]
    fields.append("%.6f" % max(win2) if win2 else "-")
    fields.append(str(len(win)))
    for d in range(2, 17):
        fields.append("%.6f" % res[n // d] if n % d == 0 else "-")
    return p, " ".join(fields)


def main():
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    nproc = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    ps = primes_1mod4(lo, hi)
    print("# p wmax m_at d_at w2max nwin maxM/p_at_d=2..16", flush=True)
    with Pool(nproc) as pool:
        for p, line in pool.imap(run, ps, chunksize=4):
            print(p, line, flush=True)


if __name__ == "__main__":
    main()
