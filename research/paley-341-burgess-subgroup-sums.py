#!/usr/bin/env python3
"""R341 line D (Claude Opus re-dispatch). Numerical test [N] of the open lemma D1.

For a prime p = 1 mod 4, n = (p-1)/2, Q the nonzero squares (cyclic of order n), and
each divisor m of n, let G_m be the subgroup of Q of order m (index d = n/m in Q).
With tau(t) = sum_{c in F_p} chi(c (c-1) (c-t)) (exact integers), compute

    M(m) = max over characters psi of G_m of  Re sum_{t in G_m, t != 1} psi(t) tau(t),

and print M(m)/p.  D1 asks M(m) <= (1 - delta) p uniformly for m in a window
[kappa sqrt p, p^(1 - eta)].  By the identity proved in the report,
M(m)/p = max over the d characters k of Q in one coset of ann(G_m) of the coset
average of (2 X_k^2 - 1), up to O(1/p).  The tau table is exact; the FFT over G_m is
binary64.  Diagnostics only.

Usage: paley-341-burgess-subgroup-sums.py PMIN PMAX [KEEP]
"""
import sys
import math
import importlib.util
import os
import numpy as np

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "cs", os.path.join(_here, "paley-341-burgess-completion-structure.py"))
cs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cs)


def is_prime(m):
    if m < 2:
        return False
    r = int(math.isqrt(m))
    return all(m % q for q in range(2, r + 1))


def run(p):
    n, g, a, chi, s = cs.setup(p)
    tau = cs.tau_table(p, a, chi).astype(float)
    tau[0] = 0.0                      # exclude t = 1
    out = []
    for m in range(2, n + 1):
        if n % m:
            continue
        d = n // m
        vals = tau[::d]               # tau on G_m in cyclic order
        M = np.fft.fft(vals).real.max()
        out.append((m, d, M / p))
    return n, out


def main():
    pmin, pmax = int(sys.argv[1]), int(sys.argv[2])
    keep = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    primes = [q for q in range(pmin, pmax + 1) if q % 4 == 1 and is_prime(q)][::keep]
    print("# p  window maxima of M(m)/p:  [0.5,1) sqrt p | [1,2) sqrt p | [2 sqrt p, n/64] | "
          "(n/64, n/8] | (n/8, n]   (- = no divisor)", flush=True)
    for p in primes:
        n, out = run(p)
        rt = math.sqrt(p)
        bins = [(0.5 * rt, rt), (rt, 2 * rt), (2 * rt, n / 64 + 1e-9), (n / 64 + 1e-9, n / 8 + 1e-9),
                (n / 8 + 1e-9, n + 1)]
        row = []
        for lo, hi in bins:
            v = [x for (m, d, x) in out if lo <= m < hi]
            row.append("%.3f(%d)" % (max(v), len(v)) if v else "-")
        print(p, " ".join(row), flush=True)


if __name__ == "__main__":
    main()
