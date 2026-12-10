#!/usr/bin/env python3
"""R341 line B, second audit: explicit thresholds for the conversions.

Exact integer arithmetic.  For a prime p, m = floor(0.99 sqrt p) =
isqrt(floor(9801 p / 10000)), M = m^2, g = M - m, L = m(m-1), n = (p-1)/2.

(1)   budget per column  b1(k) = p - g + 2k - 1   (the report)
(1')  budget per column  b2(k) = p - g +  k - 1   (this audit)

C25:   10 m (n - b(5m-1)) > 2 m^3, with 2(5m-1) < g.
4.4:   with X = max over admissible k of (k+1)(n - b(k)), every m-set has
       B (L - B) >= X for the number B of ordered pairs of either sign, so
       min(B, L - B) >= Bmin(X) = least integer B <= L/2 with B(L-B) >= X.
       The report takes k = floor(p/10) and claims Bmin >= p/40.

The script scans all primes p = 1 mod 4 below PMAX and prints the last
failure of each statement, then a table at selected primes.
"""
import json
import sys
from math import isqrt


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(n) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def bmin(X, L):
    """Least integer B in [0, L/2] with B (L - B) >= X, or None."""
    if X <= 0:
        return 0
    if 4 * X > L * L:
        return None  # impossible: no m-set could exist (never happens)
    lo, hi = 0, L // 2
    if hi * (L - hi) < X:
        return None
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * (L - mid) >= X:
            hi = mid
        else:
            lo = mid + 1
    return lo


def data(p):
    m = isqrt(9801 * p // 10000)
    M = m * m
    g = M - m
    L = g
    n = (p - 1) // 2
    out = {"p": p, "m": m, "g": g}
    if m < 2 or M >= p:
        return None
    # C25
    k = 5 * m - 1
    for tag, c in (("1", 2), ("1prime", 1)):
        ok = 2 * k < g and 10 * m * (n - (p - g + c * k - 1)) > 2 * m ** 3
        out["C25_via_" + tag] = ok
        out["C25_bound_" + tag] = 10 * m * (n - (p - g + c * k - 1)) if 2 * k < g else None
    out["two_m_cubed"] = 2 * m ** 3
    # Section 4.4 with the report's k and with the best k
    kr = p // 10
    if 2 * kr < g:
        X = (kr + 1) * (n - (p - g + 2 * kr - 1))
        out["B_min_report_k"] = bmin(X, L)
    else:
        out["B_min_report_k"] = 0
    for tag, c in (("1", 2), ("1prime", 1)):
        best = 0
        for kk in range((g - 1) // 2 + 1):
            X = (kk + 1) * (n - (p - g + c * kk - 1))
            if X > best:
                best = X
        out["X_best_" + tag] = best
        out["B_min_best_" + tag] = bmin(best, L)
    return out


def main(pmax):
    last_fail = {"C25_via_1": None, "C25_via_1prime": None, "p40_report_k": None,
                 "p40_best_1": None, "p40_best_1prime": None, "any_wrong_pair_1prime": None}
    table = []
    show = {101, 401, 1009, 2017, 4001, 10009, 40009, 100049}
    for p in primes_upto(pmax):
        if p % 4 != 1:
            continue
        d = data(p)
        if d is None:
            continue
        if not d["C25_via_1"]:
            last_fail["C25_via_1"] = p
        if not d["C25_via_1prime"]:
            last_fail["C25_via_1prime"] = p
        if 40 * d["B_min_report_k"] < p:
            last_fail["p40_report_k"] = p
        if 40 * d["B_min_best_1"] < p:
            last_fail["p40_best_1"] = p
        if 40 * d["B_min_best_1prime"] < p:
            last_fail["p40_best_1prime"] = p
        if d["B_min_best_1prime"] == 0:
            last_fail["any_wrong_pair_1prime"] = p
        if p in show:
            table.append(d)
    for d in table:
        print(json.dumps(d))
    print(json.dumps({"summary": "thresholds", "pmax": pmax,
                      "last_prime_1_mod_4_where_statement_fails": last_fail}))


if __name__ == "__main__":
    main(int(sys.argv[1]))
