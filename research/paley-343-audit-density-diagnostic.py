#!/usr/bin/env python3
"""R343 line N audit: the open lemma's finite diagnostic and related spectra.

Independent auditor script (Claude Opus subagent). Finite evidence only;
eigenvalues are binary64 (numpy eigh), row sums are exact integers.

For each prime p:
  1. lambda_max(M), lambda_min(M) on D = D_+.
  2. The exterior energy identity: for f on D,
       sum_{x in R} |(T f)(x)|^2 = ||f||^2 - ||M f||^2 - 3 |sum f|^2 / p,
     checked on random vectors; and the least exterior energy per unit norm,
     unfitted (lambda_min(A^T A), A = T restricted to R x D) and after
     removing the three exterior cell means (lambda_min(A^T Pi A)).
  3. The report's diagnostic for the open lemma of Section 6: for signed f,
     count(f) = |R| - sum over the three cells of the largest number of
     integer row sums S f(x) in an open interval of length 2 sqrt(m)/8,
     against the target p/32. Test vectors: random signs, signs of extreme
     eigenvectors, and a randomized local search that minimises count(f)
     over f in {0,+1,-1}^D with m >= |D|/25.
"""
import json
import math
import sys

import numpy as np


def legendre_table(p):
    t = np.zeros(p, dtype=bool)
    x = np.arange(1, p, dtype=np.int64)
    t[(x * x) % p] = True
    chi = np.where(t, 1, -1).astype(np.int64)
    chi[0] = 0
    return chi


def setup(p):
    chi = legendre_table(p)
    xs = np.arange(p)
    c0, c1 = chi, chi[(xs - 1) % p]
    D = xs[(c0 == 1) & (c1 == 1)]
    keys = [(1, -1), (-1, 1), (-1, -1)]
    cells = [xs[(c0 == a) & (c1 == b)] for a, b in keys]
    R = np.concatenate(cells)
    cellid = np.concatenate([np.full(len(c), i) for i, c in enumerate(cells)])
    SD = chi[(D[:, None] - D[None, :]) % p]
    SR = chi[(R[:, None] - D[None, :]) % p]
    return chi, D, R, cellid, SD, SR


def best_window(v_sorted, width):
    """max number of entries of a sorted array inside an open interval of
    the given length."""
    j = np.searchsorted(v_sorted, v_sorted + width, side="left")
    return int(np.max(j - np.arange(len(v_sorted))))


def count_far(Sf, cellid, m):
    width = 2 * math.sqrt(m) / 8
    agree = 0
    for c in range(3):
        agree += best_window(np.sort(Sf[cellid == c]), width)
    return len(Sf) - agree


def local_search(SR, cellid, d, rng, start, steps):
    f = start.copy()
    Sf = SR @ f
    m = int(np.count_nonzero(f))
    cur = count_far(Sf, cellid, m)
    best, bestf = cur, f.copy()
    mmin = math.ceil(d / 25)
    T0 = 3.0
    for t in range(steps):
        y = int(rng.integers(d))
        new = int(rng.choice([v for v in (-1, 0, 1) if v != f[y]]))
        m2 = m + (new != 0) - (f[y] != 0)
        if m2 < mmin:
            continue
        S2 = Sf + (new - f[y]) * SR[:, y]
        c2 = count_far(S2, cellid, m2)
        temp = T0 * (1 - t / steps) + 1e-9
        if c2 <= cur or rng.random() < math.exp(-(c2 - cur) / temp):
            f[y], Sf, m, cur = new, S2, m2, c2
            if cur < best:
                best, bestf = cur, f.copy()
    return best, bestf


def run(p, search_steps, restarts):
    chi, D, R, cellid, SD, SR = setup(p)
    d = len(D)
    sq = math.sqrt(p)
    M = SD / sq
    ev, V = np.linalg.eigh(M.astype(float))
    A = SR / sq
    # exterior identity on random vectors
    rng = np.random.default_rng(p)
    maxerr = 0.0
    for _ in range(3):
        f = rng.standard_normal(d)
        lhs = float(np.sum((A @ f) ** 2))
        rhs = float(f @ f - np.sum((M @ f) ** 2) - 3 * f.sum() ** 2 / p)
        maxerr = max(maxerr, abs(lhs - rhs) / (f @ f))
    G = A.T @ A
    unfit = float(np.linalg.eigvalsh(G)[0])
    # remove cell means: Pi = I - sum_c 1_c 1_c^T / |c|
    Af = A.copy()
    for c in range(3):
        sel = cellid == c
        Af[sel] -= Af[sel].mean(axis=0)
    fit = float(np.linalg.eigvalsh(Af.T @ Af)[0])
    row = {"p": p, "d": d, "R": len(R), "lambda_max_M": round(float(ev[-1]), 6),
           "lambda_min_M": round(float(ev[0]), 6),
           "exterior_identity_rel_err": maxerr,
           "min_unit_exterior_energy_unfitted": round(unfit, 6),
           "min_unit_exterior_energy_three_cells_fitted": round(fit, 6),
           "target_p/32": p / 32.0}
    tests = {}
    for s in range(5):
        f = rng.choice([-1, 1], size=d).astype(np.int64)
        tests[f"random_signs_{s}"] = count_far(SR @ f, cellid, d)
    for name, vec in [("sign_top_eigvec_M", V[:, -1]), ("sign_bottom_eigvec_M", V[:, 0])]:
        f = np.where(vec >= 0, 1, -1).astype(np.int64)
        tests[name] = count_far(SR @ f, cellid, d)
    tests["all_ones_1_D"] = count_far(SR @ np.ones(d, dtype=np.int64), cellid, d)
    wf, Wf = np.linalg.eigh(Af.T @ Af)
    row["overlap_min_fitted_eigvec_with_u"] = round(abs(float(Wf[:, 0].sum())) / math.sqrt(d), 4)
    f = np.where(Wf[:, 0] >= 0, 1, -1).astype(np.int64)
    tests["sign_min_fitted_exterior_eigvec"] = count_far(SR @ f, cellid, d)
    row["full_support_m=d_counts"] = tests
    starts = [np.where(V[:, -1] >= 0, 1, -1), np.where(V[:, 0] >= 0, 1, -1),
              np.where(Wf[:, 0] >= 0, 1, -1)]
    while len(starts) < restarts:
        starts.append(rng.choice([-1, 1], size=d))
    results = []
    for st in starts[:restarts]:
        b, bf = local_search(SR, cellid, d, rng, st.astype(np.int64), search_steps)
        results.append({"min_count": b, "m": int(np.count_nonzero(bf))})
    row["local_search_steps"] = search_steps
    row["local_search"] = results
    row["local_search_min"] = min(r["min_count"] for r in results)
    return row


if __name__ == "__main__":
    plan = [(1009, 20000, 4), (4001, 20000, 4), (9001, 6000, 2)]
    if len(sys.argv) > 1:
        plan = [(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))]
    for p, steps, rs in plan:
        print(json.dumps(run(p, steps, rs)), flush=True)
