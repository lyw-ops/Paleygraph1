"""Round 195 audit: smoothing brackets of theta_+ / theta_- at primes matched in n to the
new non-square orders of the call ns-regime-scan.

SELECTION RULE (fixed in this docstring before any value was computed, 2026-11-24 ~23:50
local): for each of the 11 new non-square orders q of the call
  53^3 61^3 13^5 73^3 89^3 97^3 101^3 109^3 17^5 113^3 5^9
take the FOUR least primes p = 1 (mod 4) with p > q.  Phase 1 = the two least for each q
(22 primes), phase 2 = the third and fourth (22 primes).  No prime is dropped or added
after seeing a value.  If the time budget ends before phase 2 finishes, the primes that
finished are reported together with the list of those that did not.

PLAN OF USE (fixed at the same time): with d = midpoint of the enclosure of
theta_+ - sqrt n,
  A1  Mann-Whitney two-sided on |d|: these large primes against the benchmark P438
      (rows p >= 101 of research/paley-194-pscan-paley.csv).  Reads on: does the spread
      of delta_p change between n <= 10^4 and n ~ 10^5..10^6?
  A2  Mann-Whitney two-sided on |d|: the 11 new non-square orders against these primes.
      Reads on: non-square versus prime at matched n.
  Also RMS of d in each group, and the same with enclosure extremes.  Descriptive
  audit computations, not a new pre-registered study; alpha quoted as 0.025 like the call.

METHOD: sign array by my own vectorised construction (least primitive root g, powers of
g^2 by doubling, quadratic character by Euler's criterion), compared entry by entry with
theta.paley_sign(p); fixed point by smoothing.smoothing (shared tool, unmodified) at
tau = 1e-4, tolerance 1e-10; lower bounds by smoothing.certify (shared tool: integer row
at scale 10^12, interval DFT python-flint 96 bits); upper bounds by theta_+ theta_- = n.
The lower bounds are therefore rational bounds proved by the shared tool's certificate.
Witness rows are NOT saved (file-size limit of the audit); replay regenerates them.

Usage:  .venv/bin/python -B research/paley-195-audit-primes.py --workers 11 >> research/paley-195-audit-primes.csv
"""

import argparse
import csv
import os
import sys
import time
from fractions import Fraction
from math import isqrt
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

ORDERS = [("53^3", 53**3), ("61^3", 61**3), ("13^5", 13**5), ("73^3", 73**3), ("89^3", 89**3),
          ("97^3", 97**3), ("101^3", 101**3), ("109^3", 109**3), ("17^5", 17**5),
          ("113^3", 113**3), ("5^9", 5**9)]


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            return False
        d += 2
    return True


def selection():
    out = []
    for name, q in ORDERS:
        found, p = 0, q + 1
        while found < 4:
            if p % 4 == 1 and is_prime(p):
                found += 1
                out.append((1 if found <= 2 else 2, name, found, p))
            p += 1
    return out


def prime_factors(m):
    fs, d = [], 2
    while d * d <= m:
        if m % d == 0:
            fs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


def my_prime_sign(p):
    """s(j) = chi(1 - g^(2j)), j = 0..n-1, g the least primitive root; own code path."""
    n = (p - 1) // 2
    fs = prime_factors(p - 1)
    g = next(c for c in range(2, p) if all(pow(c, (p - 1) // r, p) != 1 for r in fs))
    pw = np.ones(n, dtype=np.int64)
    length, cur = 1, g * g % p
    while length < n:
        m = min(length, n - length)
        pw[length:length + m] = pw[:m] * cur % p
        length += m
        cur = cur * cur % p
    x = (1 - pw) % p
    res = np.ones(n, dtype=np.int64)
    base, e = x.copy(), (p - 1) // 2
    while e:
        if e & 1:
            res = res * base % p
        base = base * base % p
        e >>= 1
    sign = np.where(res == 1, 1, np.where(res == p - 1, -1, 0)).astype(np.int8)
    assert sign[0] == 0 and np.count_nonzero(sign == 0) == 1
    return sign, g


def run(task):
    import smoothing as S
    from theta import paley_sign

    phase, name, rank, p, tau = task
    t0 = time.time()
    sign, g = my_prime_sign(p)
    n = len(sign)
    ref = np.asarray(paley_sign(p))
    same = bool(np.array_equal(ref, sign))
    sym = bool(np.array_equal(sign[1:], sign[1:][::-1]))
    t1 = time.time()
    vector, metrics = S.smoothing(sign, tau, 1e-10, 200000)
    t2 = time.time()
    lo_p, up_p, lo_m, up_m = S.certify(sign, vector, tau)
    up_p, up_m = Fraction(n) / lo_m, Fraction(n) / lo_p
    t3 = time.time()
    # enclosure of sqrt n with 20 decimals
    s_lo = Fraction(isqrt(n * 10**40), 10**20)
    s_hi = s_lo + Fraction(1, 10**20)
    d_lo, d_hi = lo_p - s_hi, up_p - s_lo
    return [phase, name, rank, p, n, g, tau, metrics[-1], metrics[-2], int(same), int(sym),
            int(np.count_nonzero(sign == 1)), int(np.count_nonzero(sign == -1)),
            f"{lo_p.numerator}/{lo_p.denominator}", f"{lo_m.numerator}/{lo_m.denominator}",
            float(lo_p), float(up_p), float(lo_m), float(up_m), float(d_lo), float(d_hi),
            float((d_lo + d_hi) / 2), round(t1 - t0, 1), round(t2 - t1, 1), round(t3 - t2, 1)]


HEADER = ["phase", "matched_order", "rank_above", "p", "n", "generator", "tau", "steps", "residual",
          "sign_equals_theta_paley_sign", "sign_symmetric", "count_plus", "count_minus",
          "plus_lower", "minus_lower", "plus_lower_dec", "plus_upper_dec", "minus_lower_dec",
          "minus_upper_dec", "delta_lower", "delta_upper", "delta_mid",
          "seconds_sign", "seconds_iterate", "seconds_certify"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--tau", type=float, default=1e-4)
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--phase", type=int, nargs="*", default=[1, 2])
    ap.add_argument("--only", type=int, nargs="*", help="restrict to these primes (still from the rule)")
    args = ap.parse_args()
    sel = selection()
    if args.list:
        for row in sel:
            print(*row)
        return
    tasks = [(ph, name, rank, p, args.tau) for ph, name, rank, p in sel if ph in args.phase]
    if args.only:
        tasks = [t for t in tasks if t[3] in args.only]
    tasks.sort(key=lambda t: (t[0], -t[3]))
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(HEADER)
    sys.stdout.flush()
    from multiprocessing import Pool
    with Pool(args.workers, maxtasksperchild=1) as pool:
        for row in pool.imap_unordered(run, tasks, chunksize=1):
            w.writerow(row)
            sys.stdout.flush()


if __name__ == "__main__":
    main()
