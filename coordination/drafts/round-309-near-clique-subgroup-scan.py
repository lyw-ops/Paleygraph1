"""Scan real primes for near-coherent multiplicative subgroups (exact integer arithmetic).

For every prime p = 1 mod 4 up to --limit, n = (p-1)/2, and every divisor d of n
with sqrt(n) < d <= 2 sqrt(n), let U be the subgroup of order d of F_p^* and
count k = #{u in U, u != 1 : chi(1-u) = -1}. The localization experiment
(round-309-localization-experiment.md) says a subgroup comb can only run away
when d > sqrt(n) and the defect count min(k, d-1-k) is below about d/T,
T = ceil(n^(1/3)). This script reports how far real primes are from that.
"""
import argparse
import json
from math import isqrt

import numpy as np


def modpow(base, exponent, p):
    result = np.ones_like(base)
    base = base % p
    while exponent:
        if exponent & 1:
            result = result * base % p
        base = base * base % p
        exponent >>= 1
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=2_000_000)
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()
    N = args.limit
    spf = np.arange(N + 1, dtype=np.int64)            # smallest prime factor
    for q in range(2, isqrt(N) + 1):
        if spf[q] == q:
            block = spf[q * q::q]
            block[block == np.arange(q * q, N + 1, q)] = q
    cases = []
    for p in range(5, N + 1, 4):
        if spf[p] != p:
            continue
        n = (p - 1) // 2
        factors, rest = {}, n
        while rest > 1:
            q = int(spf[rest])
            factors[q] = factors.get(q, 0) + 1
            rest //= q
        divisors = [1]
        for q, e in factors.items():
            divisors = [x * q ** i for x in divisors for i in range(e + 1)]
        window = [d for d in divisors if n < d * d <= 4 * n]
        if not window:
            continue
        T = round(n ** (1 / 3))
        T += (T ** 3 < n)
        for d in window:
            a = 2
            while True:                                   # an element of exact order d
                h = pow(a, (p - 1) // d, p)
                if all(pow(h, d // q, p) != 1 for q in factors if d % q == 0):
                    break
                a += 1
            exponents = np.arange(1, d, dtype=np.int64)
            # u = h^e for e = 1..d-1, built by repeated doubling of the exponent list
            u = np.ones(d - 1, dtype=np.int64)
            power, bit = h, 0
            while (1 << bit) < d:
                u = np.where((exponents >> bit) & 1, u * power % p, u)
                power = power * power % p
                bit += 1
            sign = modpow((1 - u) % p, n, p)              # 1 or p-1
            k = int((sign == p - 1).sum())
            assert k + int((sign == 1).sum()) == d - 1
            defects = min(k, d - 1 - k)
            cases.append((p, n, d, T, k, defects))
    arr = np.array(cases, dtype=np.int64)
    p, n, d, T, k, defects = arr.T
    ratio = d / np.sqrt(n)
    lam = 1 - 2 * k / (d - 1)
    needed = d / T                                        # defect count the model calls dangerous
    out = {"limit": N, "pairs": int(len(arr)), "primes_with_a_window_divisor": int(len(set(p.tolist()))),
           "bands": [], "extreme": []}
    for lo, hi in [(5, 10**3), (10**3, 10**4), (10**4, 10**5), (10**5, 10**6), (10**6, N + 1)]:
        for name, part in (("sqrt(n) < d <= sqrt(2n)", ratio <= np.sqrt(2)), ("sqrt(2n) < d <= 2 sqrt(n)", ratio > np.sqrt(2))):
            sel = (p >= lo) & (p < hi) & part
            if sel.any():
                out["bands"].append({"p_range": [lo, hi], "window": name, "pairs": int(sel.sum()),
                                     "max_abs_lambda": float(np.abs(lam[sel]).max()),
                                     "median_abs_lambda": float(np.median(np.abs(lam[sel]))),
                                     "max_abs_lambda_times_sqrt_d": float((np.abs(lam[sel]) * np.sqrt(d[sel])).max()),
                                     "min_defects": int(defects[sel].min()),
                                     "min_defects_over_d_over_T": float((defects[sel] / needed[sel]).min())})
    order = np.argsort(defects / needed)
    for i in order[: args.top]:
        out["extreme"].append({"p": int(p[i]), "n": int(n[i]), "d": int(d[i]), "d_over_sqrt_n": float(ratio[i]),
                               "T": int(T[i]), "k": int(k[i]), "defects": int(defects[i]),
                               "lambda": float(lam[i]), "defects_over_d_over_T": float(defects[i] / needed[i])})
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
