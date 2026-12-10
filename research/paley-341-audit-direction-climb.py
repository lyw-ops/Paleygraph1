#!/usr/bin/env python3
"""R341 audit, line B: adversarial search against inequality (1) at moderate k.

Hill-climbing (single-point swaps, accept if not worse) maximising
  max over 1 <= k with 2k < g of LHS_k / RHS_k,  LHS_k = sum_u (k+1-j(u))_+,
with RHS_k the sharpened budget (k+1)(p-g+k-1) (which is at most the worker's (k+1)(p-g+2k-1)).
Starts from arithmetic progressions, 2D progressions and random sets. Exact integers; the ratio is
only the search objective. Any ratio > 1 would refute both (1) and the sharpened form.
"""
import json
import sys

import numpy as np

RNG = np.random.default_rng(34101)


def jvec(p, A):
    A = np.asarray(A, dtype=np.int64)
    U = np.arange(p, dtype=np.int64)
    V = (A[None, :, None] - U[:, None, None] * A[None, None, :]) % p
    V = V.reshape(p, -1)
    V.sort(axis=1)
    return len(A) ** 2 - (1 + np.count_nonzero(np.diff(V, axis=1), axis=1))


def objective(p, m, j):
    g = m * m - m
    best = (-1.0, 0, 0, 0)
    for k in range(1, (g - 1) // 2 + 1):
        lhs = int(np.maximum(k + 1 - j, 0).sum())
        rs = (k + 1) * (p - g + k - 1)
        rc = (k + 1) * (p - g + 2 * k - 1)
        if lhs / rs > best[0]:
            best = (lhs / rs, k, lhs, rs, rc)
    return best


def climb(p, m, A, iters):
    A = np.array(A, dtype=np.int64)
    cur = objective(p, m, jvec(p, A))
    for _ in range(iters):
        B = A.copy()
        outside = np.setdiff1d(np.arange(p), A)
        B[RNG.integers(m)] = RNG.choice(outside)
        val = objective(p, m, jvec(p, B))
        if val[0] >= cur[0]:
            A, cur = B, val
    return A, cur


def main():
    out = open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout
    for p in [53, 101, 103, 197, 199, 401, 409]:
        mm = int(np.sqrt(p))
        while mm * mm >= p:
            mm -= 1
        for m in sorted({mm, mm - 1, max(3, mm // 2)}):
            starts = {"AP": list(range(m)), "random": RNG.choice(p, m, replace=False).tolist()}
            a = int(np.ceil(np.sqrt(m)))
            st = sorted({(i + 11 * jj) % p for i in range(a) for jj in range(a)})
            if len(st) >= m:
                starts["2DAP"] = st[:m]
            for name, A in starts.items():
                A2, best = climb(p, m, A, 400 if p < 300 else 150)
                out.write(json.dumps(dict(p=p, m=m, start=name, max_ratio_sharp=best[0], k=best[1], lhs=best[2],
                                          rhs_sharp=best[3], rhs_claimed=best[4],
                                          violated_claimed=best[2] > best[4], violated_sharp=best[2] > best[3],
                                          set=[int(x) for x in sorted(A2)])) + "\n")
                out.flush()
    out.close()


if __name__ == "__main__":
    main()
