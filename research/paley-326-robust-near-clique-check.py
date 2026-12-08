#!/usr/bin/env python3
"""R326 checker for research/claude-robust-near-clique-326.md.

Exact modular arithmetic only (ranks over F_p by Gaussian elimination), plus
one seeded greedy search. Nothing here proves an asymptotic statement. Rows:

  span_lemma      Lemma 3 (dimension of sum_a (x-a)^e P_{<D} + P_{<H}) on random
                  instances over prime fields, and its failure for A = F_r
                  inside F_{r^2} (the polynomials lie in F_r[x], so the rank
                  over F_r equals the rank over F_{r^2}).
  biclique        Lemma 2 (bi-independent pairs of a perfect matching), brute force.
  stepanov        Section 5 experiment: smallest n at which the forced-vanishing
                  Stepanov ansatz has a nonzero solution on the grid n*Dt <= d
                  with n*m >= degree bound (injectivity of the parametrization is
                  checked on the instance, not proved), for abstract sets A with an empty
                  bad graph (calibration against Hanson-Petridis) and with a
                  perfect matching as bad graph.
  greedy          Seeded greedy near-cliques (at most eps*n^2 bad ordered pairs)
                  in Paley graphs over primes, squares and cubes. Heuristic
                  lower bounds for the largest near-clique; finite evidence only.

Replay (about two minutes):
  OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
    .venv/bin/python -B research/paley-326-robust-near-clique-check.py \
    > research/paley-326-robust-near-clique-check.jsonl
"""
import itertools
import json
import math
import random
import sys

import numpy as np


def emit(row):
    sys.stdout.write(json.dumps(row, sort_keys=True) + "\n")
    sys.stdout.flush()


# ---------------------------------------------------------------- linear algebra mod p

def rref_pivots(M, p):
    """Pivot columns of M over F_p (M is modified on a copy)."""
    M = M.copy() % p
    rows, cols = M.shape
    piv = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        nz = np.nonzero(M[r:, c])[0]
        if len(nz) == 0:
            continue
        i = r + int(nz[0])
        if i != r:
            M[[r, i]] = M[[i, r]]
        inv = pow(int(M[r, c]), p - 2, p)
        M[r] = (M[r] * inv) % p
        col = M[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if len(idx):
            M[idx] = (M[idx] - np.outer(col[idx], M[r])) % p
        piv.append(c)
        r += 1
    return piv


def rank_mod(M, p):
    if M.size == 0:
        return 0
    return len(rref_pivots(M, p))


def lin_pow(c, e, p):
    """Coefficients (low to high) of (x + c)^e over F_p, by repeated multiplication."""
    out = np.zeros(e + 1, dtype=np.int64)
    out[0] = 1
    c %= p
    for step in range(e):
        nxt = np.zeros(e + 1, dtype=np.int64)
        nxt[1:step + 2] = out[:step + 1]
        nxt[:step + 1] += c * out[:step + 1]
        out = nxt % p
    return out


def polymul(a, b, p):
    return np.convolve(a, b) % p


# ---------------------------------------------------------------- span lemma

def span_rank(p, A, e, D, H):
    """Rank over F_p of {x^j (x-a)^e : a in A, j < D} together with {x^j : j < H}."""
    N = max(e + D, H)
    rows = []
    for a in A:
        base = lin_pow(-a, e, p)
        for j in range(D):
            v = np.zeros(N, dtype=np.int64)
            v[j:j + e + 1] = base
            rows.append(v)
    for j in range(H):
        v = np.zeros(N, dtype=np.int64)
        v[j] = 1
        rows.append(v)
    return rank_mod(np.array(rows, dtype=np.int64), p)


def run_span():
    rng = random.Random(326)
    bad = 0
    cases = 0
    for p in (101, 197):
        for _ in range(40):
            n = rng.randint(2, 9)
            A = rng.sample(range(p), n)
            D = rng.randint(1, 8)
            e = rng.randint(D, p - D)          # e + D <= p
            H = rng.randint(0, e)              # H <= e, so the two pieces can only meet through rank
            N = e + D
            got = span_rank(p, A, e, D, H)
            want = min(N, n * D + H)
            cases += 1
            if got != want:
                bad += 1
    emit({"kind": "span_lemma", "field": "prime", "primes": [101, 197], "cases": cases,
          "mismatches": bad, "predicted_rank": "min(e+D, n*D+H)"})
    # Square control: A = F_r inside F_{r^2}, the Hanson-Petridis ansatz D = 1, m = r - 1.
    for r in (5, 7, 11, 13):
        d = (r * r - 1) // 2
        m = r - 1
        e = d + m
        H = m + 1
        got = span_rank(r, list(range(r)), e, 1, H)
        emit({"kind": "span_lemma", "field": "square", "r": r, "q": r * r, "A": "F_r",
              "exponent": e, "n": r, "D": 1, "H": H, "rank": got,
              "rank_if_lemma_held": min(e + 1, r + H),
              "lemma_fails": got < min(e + 1, r + H)})


# ---------------------------------------------------------------- biclique lemma

def run_biclique():
    for n in (4, 6, 8, 10):
        partner = [i ^ 1 for i in range(n)]
        best = 0
        best_corr = -10 ** 9
        masks = range(1 << n)
        # forbidden[B'] = set of vertices that have a matched partner in B'
        forb = [0] * (1 << n)
        for mk in masks:
            f = 0
            for i in range(n):
                if mk >> i & 1:
                    f |= 1 << partner[i]
            forb[mk] = f
        pop = [bin(mk).count("1") for mk in masks]
        for a in masks:
            for b in masks:
                if a & forb[b]:
                    continue
                prod = pop[a] * pop[b]
                if prod > best:
                    best = prod
                corr = prod - pop[a & b]
                if corr > best_corr:
                    best_corr = corr
        emit({"kind": "biclique", "n": n, "bad_graph": "perfect matching",
              "max_product": best, "lemma_bound_n2_over_4": n * n // 4,
              "max_product_minus_overlap": best_corr})


# ---------------------------------------------------------------- Stepanov ansatz

def stepanov_nullity(p, A, nbrs, m, Dt):
    """Unknowns: for each a in A a polynomial gt_a of degree < Dt.  G_a = gt_a (x-a)^m prod_{b in nbrs[a]} (x-b)^m.
    Conditions: sum_a (nabla_a^k - D^k) G_a = 0 identically for 1 <= k < m, where
    nabla_a^k (x-a)^j = (j+d)(j+d-1)...(j+d-k+1) (x-a)^(j-k).
    Returns (nullity, rank, L) with L - 1 the degree bound of the G_a."""
    d = (p - 1) // 2
    maxdeg = max(len(nbrs[a]) for a in A)
    L = Dt + m * (maxdeg + 1)
    rows = []
    for a in A:
        P = np.array([1], dtype=np.int64)
        for b in nbrs[a]:
            P = polymul(P, lin_pow(a - b, m, p), p)      # (x-b)^m in powers of (x-a)
        S = np.zeros((L, L), dtype=np.int64)              # (x-a)^j in powers of x
        row = np.zeros(L, dtype=np.int64)
        row[0] = 1
        for j in range(L):
            S[j] = row
            nxt = np.zeros(L, dtype=np.int64)
            nxt[1:] = row[:-1]
            nxt += (-a) * row
            row = nxt % p
        for i in range(Dt):
            g = np.zeros(L, dtype=np.int64)
            g[m + i:m + i + len(P)] = P
            conds = []
            for k in range(1, m):
                out = np.zeros(L, dtype=np.int64)
                for j in range(m, L):
                    if g[j] == 0:
                        continue
                    f1 = 1
                    f2 = 1
                    for t in range(k):
                        f1 = f1 * ((j + d - t) % p) % p
                        f2 = f2 * ((j - t) % p) % p
                    out[j - k] = int(g[j]) * ((f1 - f2) % p) % p
                conds.append((out @ S) % p)
            rows.append(np.concatenate(conds) if conds else np.zeros(0, dtype=np.int64))
    C = np.array(rows, dtype=np.int64)
    rk = rank_mod(C, p) if C.shape[1] else 0
    return C.shape[0] - rk, rk, L


def stepanov_injective(p, A, nbrs, m, Dt):
    """True if (gt_a, h) -> sum_a gt_a P_a (x-a)^(d+m) + h is injective on this instance
    (h of degree < L); then every nonzero solution of the identities gives F != 0."""
    d = (p - 1) // 2
    maxdeg = max(len(nbrs[a]) for a in A)
    L = Dt + m * (maxdeg + 1)
    N = d + L
    rows = []
    for a in A:
        base = lin_pow(-a, d + m, p)
        for b in nbrs[a]:
            base = polymul(base, lin_pow(-b, m, p), p)
        for i in range(Dt):
            v = np.zeros(N, dtype=np.int64)
            v[i:i + len(base)] = base
            rows.append(v)
    for j in range(L):
        v = np.zeros(N, dtype=np.int64)
        v[j] = 1
        rows.append(v)
    M = np.array(rows, dtype=np.int64)
    return rank_mod(M, p) == M.shape[0]


def stepanov_best(p, n, kind, seed):
    """Best margin n*m - (d + L) over the grid n*Dt <= d with nullity > 0."""
    d = (p - 1) // 2
    rng = random.Random(seed)
    A = rng.sample(range(p), n)
    nbrs = {a: [] for a in A}
    if kind == "matching":
        for i in range(0, n - 1, 2):
            nbrs[A[i]].append(A[i + 1])
            nbrs[A[i + 1]].append(A[i])
    best = None
    if kind == "exact":
        grid = [(m, Dt) for Dt in (1, 2, 3) for m in range(max(1, n - 4), n)]
    else:
        grid = [(m, Dt) for Dt in range(max(1, d // n - 4), d // n + 1)
                for m in range(max(1, n // 3), min(n, (2 * n) // 3 + 1))]
    for m, Dt in grid:
        if n * Dt > d:
            continue
        nu, rk, L = stepanov_nullity(p, A, nbrs, m, Dt)
        if nu > 0:
            marg = n * m - (d + L)
            if best is None or marg > best["margin"]:
                best = {"margin": marg, "m": m, "Dt": Dt, "nullity": nu, "rank": rk,
                        "degree_bound": d + L, "unknowns": n * Dt}
    if best is not None:
        best["injective_on_instance"] = bool(stepanov_injective(p, A, nbrs, best["m"], best["Dt"]))
    return best


def run_stepanov():
    plans = [
        (197, "exact", range(9, 14)),
        (401, "exact", range(13, 18)),
        (197, "matching", range(14, 20, 2)),
        (401, "matching", range(20, 26, 2)),
    ]
    for p, kind, ns in plans:
        d = (p - 1) // 2
        for n in ns:
            best = stepanov_best(p, n, kind, seed=7)
            row = {"kind": "stepanov", "p": p, "bad_graph": kind, "n": n,
                   "n_over_sqrt_p": round(n / math.sqrt(p), 4), "best": best,
                   "success": bool(best and best["margin"] >= 0)}
            if kind == "exact":
                row["hanson_petridis_excludes"] = n * (n - 1) > d
            else:
                E = n  # ordered bad pairs of a perfect matching
                row["spectral_excludes"] = (n - 1 - 2 * E / n) > math.sqrt(p)
                row["blackbox_excludes"] = (n // 2) * (n // 2 - 1) > d
            emit(row)


# ---------------------------------------------------------------- greedy near-cliques

class Field:
    """F_{p^k} for k in {1, 2, 3}; elements are indices sum c_i p^i."""

    def __init__(self, p, k):
        self.p, self.k, self.q = p, k, p ** k
        q = self.q
        idx = np.arange(q, dtype=np.int64)
        self.dig = np.stack([(idx // p ** i) % p for i in range(k)], axis=1)
        if k == 1:
            sq = (idx * idx) % p
        elif k == 2:
            g = next(g for g in range(2, p) if pow(g, (p - 1) // 2, p) == p - 1)
            c0, c1 = self.dig[:, 0], self.dig[:, 1]
            s0 = (c0 * c0 + g * c1 * c1) % p
            s1 = (2 * c0 * c1) % p
            sq = s0 + p * s1
        else:
            # t^3 = u t + v with t^3 - u t - v irreducible (no root)
            u, v = next((u, v) for u in range(p) for v in range(1, p)
                        if all((x * x * x - u * x - v) % p for x in range(p)))
            c0, c1, c2 = self.dig[:, 0], self.dig[:, 1], self.dig[:, 2]
            e0 = c0 * c0
            e1 = 2 * c0 * c1
            e2 = 2 * c0 * c2 + c1 * c1
            e3 = 2 * c1 * c2
            e4 = c2 * c2
            # t^3 = u t + v, t^4 = u t^2 + v t
            s0 = (e0 + v * e3) % p
            s1 = (e1 + u * e3 + v * e4) % p
            s2 = (e2 + u * e4) % p
            sq = s0 + p * s1 + p * p * s2
        isq = np.zeros(q, dtype=bool)
        isq[sq[1:]] = True
        assert int(isq.sum()) == (q - 1) // 2
        self.nonsq = ~isq
        self.nonsq[0] = False
        self.pw = np.array([p ** i for i in range(k)], dtype=np.int64)

    def bad_to(self, a):
        """Boolean vector over v: v - a is a nonsquare."""
        diff = (self.dig - self.dig[a]) % self.p
        return self.nonsq[diff @ self.pw]


def greedy(F, eps, rng, start):
    A = list(start)
    inA = np.zeros(F.q, dtype=bool)
    badcnt = np.zeros(F.q, dtype=np.int64)
    E = 0
    for a in A:
        E += 2 * int(badcnt[a])
        badcnt += F.bad_to(a)
        inA[a] = True
    while True:
        cand = np.where(inA, 10 ** 9, badcnt)
        mn = int(cand.min())
        n = len(A)
        if mn >= 10 ** 9 or E + 2 * mn > eps * (n + 1) ** 2:
            break
        ties = np.nonzero(cand == mn)[0]
        v = int(ties[0]) if rng is None else int(ties[rng.randrange(len(ties))])
        E += 2 * mn
        badcnt += F.bad_to(v)
        inA[v] = True
        A.append(v)
    return len(A), E


def run_greedy():
    eps = 0.05
    fields = [(1009, 1), (4001, 1), (16001, 1), (64013, 1),
              (31, 2), (59, 2), (103, 2), (5, 3), (13, 3), (17, 3)]
    for p, k in fields:
        F = Field(p, k)
        q = F.q
        n0, E0 = greedy(F, eps, None, [0, 1])          # ties to the smallest index
        rng = random.Random(1000 * p + k)
        best = (n0, E0)
        for _ in range(6):
            n1, E1 = greedy(F, eps, rng, [0, 1])
            if n1 > best[0]:
                best = (n1, E1)
        row = {"kind": "greedy", "p": p, "k": k, "q": q, "eps": eps,
               "n_first_index_ties": n0, "bad_ordered_pairs_first_index": E0,
               "n_best_of_7": best[0], "bad_ordered_pairs_best": best[1],
               "ratio_best_to_sqrt_q": round(best[0] / math.sqrt(q), 4)}
        if k == 2:
            # witness: the subfield (indices 0..p-1) is an exact clique of size sqrt(q)
            sub = list(range(p))
            badw = sum(int(F.bad_to(a)[sub].sum()) for a in sub)
            row["subfield_bad_ordered_pairs"] = badw
            row["subfield_size_over_sqrt_q"] = 1.0
        emit(row)


def main():
    emit({"kind": "header", "report": "research/claude-robust-near-clique-326.md",
          "note": "exact modular ranks and a seeded greedy search; finite evidence only"})
    run_span()
    run_biclique()
    run_stepanov()
    run_greedy()
    emit({"kind": "footer", "status": "complete"})


if __name__ == "__main__":
    main()
