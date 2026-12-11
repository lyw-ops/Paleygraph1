#!/usr/bin/env python3
"""R343 line N audit: square control for the open lemma (Section 6).

Independent auditor script (Claude Opus subagent). Finite evidence only;
eigenvalues binary64, row sums exact integers.

On q = r^2 (F_q = F_r[i], i^2 = nu a nonsquare) with D = {chi(x) = chi(1-x) = 1}
and R the three exterior cells, report:
  - lambda_max(M), the second eigenvalue, lambda_min(M);
  - the least exterior energy per unit norm after fitting the three cell
    means, over all f and over f orthogonal to the top eigenvector of M;
  - the three-cell count of the open lemma (threshold sqrt(m)/8, target q/32)
    for the subfield vector 1_{F_r minus {0,1}} (m = r - 2, compared with
    |D|/25), for random signs, all ones, and after a randomized local search
    over f in {0,+1,-1}^D with m >= |D|/25.
"""
import importlib.util
import json
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "diag", os.path.join(HERE, "paley-343-audit-density-diagnostic.py"))
diag = importlib.util.module_from_spec(spec)
spec.loader.exec_module(diag)


def legendre_table(p):
    t = np.zeros(p, dtype=bool)
    x = np.arange(1, p, dtype=np.int64)
    t[(x * x) % p] = True
    chi = np.where(t, 1, -1).astype(np.int64)
    chi[0] = 0
    return chi


def run(r, steps, restarts):
    leg = legendre_table(r)
    nu = next(x for x in range(2, r) if leg[x] == -1)
    q = r * r
    a = np.arange(q) // r
    b = np.arange(q) % r

    def chi_of(da, db):
        nrm = (da * da - nu * db * db) % r
        c = leg[nrm]
        return np.where((da % r == 0) & (db % r == 0), 0, c)

    one_a, one_b = 1, 0
    c0 = chi_of(a, b)
    c1 = chi_of(a - one_a, b - one_b)
    xs = np.arange(q)
    D = xs[(c0 == 1) & (c1 == 1)]
    keys = [(1, -1), (-1, 1), (-1, -1)]
    cells = [xs[(c0 == s) & (c1 == t)] for s, t in keys]
    R = np.concatenate(cells)
    cellid = np.concatenate([np.full(len(c), i) for i, c in enumerate(cells)])
    SD = chi_of(a[D][:, None] - a[D][None, :], b[D][:, None] - b[D][None, :])
    SR = chi_of(a[R][:, None] - a[D][None, :], b[R][:, None] - b[D][None, :])
    d = len(D)
    M = SD / r
    ev, V = np.linalg.eigh(M.astype(float))
    A = SR / r
    Af = A.copy()
    for c in range(3):
        sel = cellid == c
        Af[sel] -= Af[sel].mean(axis=0)
    G = Af.T @ Af
    fit_all = float(np.linalg.eigvalsh(G)[0])
    v = V[:, -1]
    P = np.eye(d) - np.outer(v, v)
    w = np.linalg.eigvalsh(P @ G @ P)
    fit_perp = float(np.sort(w)[1])  # skip the zero along v
    sub = np.isin(D, xs[b == 0]).astype(np.int64)
    rng = np.random.default_rng(q)
    tests = {
        "subfield_vector": {"m": int(sub.sum()), "count": diag.count_far(SR @ sub, cellid, int(sub.sum()))},
        "all_ones_1_D": diag.count_far(SR @ np.ones(d, dtype=np.int64), cellid, d),
        "random_signs_0": diag.count_far(SR @ rng.choice([-1, 1], size=d), cellid, d),
        "random_signs_1": diag.count_far(SR @ rng.choice([-1, 1], size=d), cellid, d),
        "sign_top_eigvec_M": diag.count_far(SR @ np.where(v >= 0, 1, -1), cellid, d),
    }
    res = []
    starts = [np.where(v >= 0, 1, -1)] + [rng.choice([-1, 1], size=d) for _ in range(restarts - 1)]
    for st in starts:
        bst, bf = diag.local_search(SR, cellid, d, rng, st.astype(np.int64), steps)
        res.append({"min_count": bst, "m": int(np.count_nonzero(bf))})
    return {"q": q, "r": r, "d": d, "d/25": d / 25,
            "lambda_max_M": round(float(ev[-1]), 6), "lambda_2_M": round(float(ev[-2]), 6),
            "lambda_min_M": round(float(ev[0]), 6),
            "min_unit_fitted_exterior_energy_all": round(fit_all, 6),
            "min_unit_fitted_exterior_energy_perp_top": round(fit_perp, 6),
            "target_q/32": q / 32.0, "tests": tests,
            "local_search_steps": steps, "local_search": res}


if __name__ == "__main__":
    for r, steps, rs in [(31, 20000, 3), (59, 20000, 3), (61, 20000, 3), (103, 3000, 2)]:
        print(json.dumps(run(r, steps, rs)), flush=True)
