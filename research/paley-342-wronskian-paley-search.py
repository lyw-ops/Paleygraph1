"""R342 line A2: heuristic search at primes (binary64, seeded, time-limited).

For a prime p = 1 mod 4 and K, simulated annealing over sets S in F_p with
|S| = round(K sqrt p) for a large value of lambda_max(T_S), T = [chi(x-y)/sqrt p]
(this bounds from above the Rayleigh quotient of every f supported on S, in
particular of every two-level f).  Also, for the best S found, the best two-level
vector: the top eigenvector rounded to two absolute levels by a 1D threshold
scan (signs kept).  These are lower bounds for the true maxima; the search is
heuristic and its output depends on wall-clock time.

Usage:  .venv/bin/python -B research/paley-342-wronskian-paley-search.py p K seconds seed
"""
import json
import sys
import time

import numpy as np


def main():
    p, K, secs, seed = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
    rng = np.random.default_rng(seed)
    chi = -np.ones(p)
    chi[(np.arange(1, p) ** 2) % p] = 1
    chi[0] = 0
    n = int(round(K * np.sqrt(p)))

    def mat(S):
        S = np.asarray(S)
        return chi[(S[:, None] - S[None, :]) % p] / np.sqrt(p)

    def lam(S):
        return np.linalg.eigvalsh(mat(S))[-1]

    S = [0]
    while len(S) < n:
        best, bv = None, -9.0
        for c in rng.choice(p, 200, replace=False):
            if int(c) in S:
                continue
            v = lam(S + [int(c)])
            if v > bv:
                bv, best = v, int(c)
        S.append(best)
    cur = lam(S)
    best_val, best_S = cur, list(S)
    t0 = time.time()
    while time.time() - t0 < secs:
        T = 0.02 * (1 - (time.time() - t0) / secs) + 1e-4
        i = int(rng.integers(n))
        c = int(rng.integers(p))
        if c in S:
            continue
        S2 = list(S)
        S2[i] = c
        v = lam(S2)
        if v > cur or rng.random() < np.exp((v - cur) / T):
            S, cur = S2, v
            if cur > best_val:
                best_val, best_S = cur, list(S)
    M = mat(best_S)
    w, V = np.linalg.eigh(M)
    f = V[:, -1]
    best2 = -9.0
    for thr in np.unique(np.abs(f)):
        for th in np.linspace(0, 1, 41):
            g = np.sign(f) * np.where(np.abs(f) >= thr, 1.0, th)
            q = g @ M @ g / (g @ g)
            best2 = max(best2, q)
    print(json.dumps({"p": p, "K": K, "n": n, "lambda_max_found": round(float(best_val), 4),
                      "two_level_rq_found": round(float(best2), 4), "seconds": secs, "seed": seed}))


if __name__ == "__main__":
    main()
