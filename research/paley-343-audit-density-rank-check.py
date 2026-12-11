#!/usr/bin/env python3
"""R343 line N audit: exact checks of the rank input, Lemma 1 and Corollary 2.

Independent auditor script (Claude Opus subagent). Finite evidence only.

Checks, all in exact integer or modular arithmetic:
  A. Brouwer and van Eijl: rank mod ell of Q = [chi(y-x)] on F_q equals
     ((ell+1)/2)^e, for primes q and for q = r^2.
  B. Lemma 1: column rank of [1 | S_{X,Y}] is |Y|+1 mod p (exhaustive over
     all Y of size n and all X of size n+1 at p = 13; random at larger p).
  C. Corollary 2, second assertion: exhaustive over all nonzero f in
     {0,+1,-1}^D at small primes, the number of exterior rows at distance at
     least one from the best three-cell fit is at least (p-1)/4.
  D. Corollary 2 (1) fails at q = r^2 for f = 1_{F_r minus {0,1}}.
Output: one JSON line per row on stdout.
"""
import itertools
import json
import sys

import numpy as np


def legendre_table(p):
    t = np.zeros(p, dtype=np.int64)
    for x in range(1, p):
        t[(x * x) % p] = 1
    chi = np.where(t == 1, 1, -1)
    chi[0] = 0
    return chi


def rank_mod(A, ell):
    A = np.array(A, dtype=np.int64) % ell
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c] % ell:
                piv = i
                break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), ell - 2, ell)
        A[r] = (A[r] * inv) % ell
        for i in range(rows):
            if i != r and A[i, c]:
                A[i] = (A[i] - A[i, c] * A[r]) % ell
        r += 1
        if r == rows:
            break
    return r


def field_sq(r):
    """F_{r^2} as pairs (a,b) = a + b*i, i^2 = nu. Returns elements list,
    subtraction table index and chi table."""
    leg = legendre_table(r)
    nu = next(x for x in range(2, r) if leg[x] == -1)
    q = r * r
    a = np.arange(q) // r
    b = np.arange(q) % r
    norm = (a * a - nu * b * b) % r
    chi = leg[norm].copy()
    chi[0] = 0
    # difference x - y as index
    da = (a[:, None] - a[None, :]) % r
    db = (b[:, None] - b[None, :]) % r
    diff = da * r + db
    return q, a, b, chi, diff


def out(row):
    print(json.dumps(row), flush=True)


def check_A():
    for p in [5, 13, 17, 29, 37, 41, 53, 61, 101, 109, 113]:
        chi = legendre_table(p)
        x = np.arange(p)
        Q = chi[(x[None, :] - x[:, None]) % p]
        rk = rank_mod(Q, p)
        out({"check": "A_bve_rank", "q": p, "ell": p, "e": 1,
             "rank_mod_ell": rk, "predicted": (p + 1) // 2,
             "ok": rk == (p + 1) // 2})
    for r in [3, 5, 7, 11, 13]:
        q, a, b, chi, diff = field_sq(r)
        Q = chi[diff.T]
        rk = rank_mod(Q, r)
        pred = ((r + 1) // 2) ** 2
        out({"check": "A_bve_rank", "q": q, "ell": r, "e": 2,
             "rank_mod_ell": rk, "predicted": pred, "ok": rk == pred,
             "naive_prime_value": (q + 1) // 2})


def check_B():
    # exhaustive at p = 13: s = n = 6, |X| = 7
    p = 13
    n = (p - 1) // 2
    chi = legendre_table(p)
    S = chi[(np.arange(p)[:, None] - np.arange(p)[None, :]) % p]
    Ys = list(itertools.combinations(range(p), n))
    Xs = list(itertools.combinations(range(p), n + 1))
    bad = 0
    total = 0
    Xarr = np.array(Xs)
    for Y in Ys:
        Ya = np.array(Y)
        blocks = S[Xarr[:, :, None], Ya[None, None, :]]  # (#X, n+1, n)
        mats = np.concatenate([np.ones((len(Xs), n + 1, 1)), blocks], axis=2)
        dets = np.rint(np.linalg.det(mats.astype(float))).astype(np.int64)
        bad += int(np.sum(dets % p == 0))
        total += len(Xs)
    out({"check": "B_lemma1_exhaustive", "p": p, "s": n, "pairs": total,
         "singular_mod_p": bad, "ok": bad == 0})
    # random at larger primes, s = n, |X| = n + 1 (square case, hardest)
    rng = np.random.default_rng(343)
    for p in [101, 401, 1009]:
        n = (p - 1) // 2
        chi = legendre_table(p)
        worst = 10 ** 9
        trials = 20 if p < 1000 else 4
        for _ in range(trials):
            Y = rng.choice(p, size=n, replace=False)
            X = rng.choice(p, size=n + 1, replace=False)
            A = np.concatenate([np.ones((n + 1, 1), dtype=np.int64),
                                chi[(X[:, None] - Y[None, :]) % p]], axis=1)
            worst = min(worst, rank_mod(A, p))
        out({"check": "B_lemma1_random", "p": p, "s": n, "trials": trials,
             "min_rank_mod_p": worst, "required": n + 1,
             "ok": worst == n + 1})


def cells(p, chi):
    xs = np.arange(p)
    c0 = chi[xs]
    c1 = chi[(xs - 1) % p]
    D = xs[(c0 == 1) & (c1 == 1)]
    cell = {}
    for key in [(1, -1), (-1, 1), (-1, -1)]:
        cell[key] = xs[(c0 == key[0]) & (c1 == key[1])]
    return D, cell


def check_C():
    for p in [13, 17, 29, 37, 41, 53, 61]:
        chi = legendre_table(p)
        D, cell = cells(p, chi)
        d = len(D)
        R = np.concatenate([cell[k] for k in cell])
        ncell = [len(cell[k]) for k in cell]
        A = chi[(R[:, None] - D[None, :]) % p]  # |R| x d integer
        bound = (p - 1) // 4
        worst = None
        worst_f = None
        count = 0
        # iterate over f in {-1,0,1}^d in chunks, f and -f both included
        vals = np.array([-1, 0, 1], dtype=np.int64)
        chunk_digits = min(d, 9)
        head = d - chunk_digits
        tail = np.array(list(itertools.product(vals, repeat=chunk_digits)),
                        dtype=np.int64)
        for hv in itertools.product(vals, repeat=head):
            F = np.concatenate([np.tile(np.array(hv, dtype=np.int64),
                                        (len(tail), 1)), tail], axis=1)
            nz = np.any(F != 0, axis=1)
            F = F[nz]
            if len(F) == 0:
                continue
            V = F @ A.T  # rows: f, cols: R
            # maximum multiplicity of a value in each cell (values in [-d, d])
            agree = np.zeros(len(F), dtype=np.int64)
            off = 0
            for k in ncell:
                block = V[:, off:off + k] + d
                cnt = np.zeros((len(F), 2 * d + 1), dtype=np.int64)
                rows = np.repeat(np.arange(len(F)), k)
                np.add.at(cnt, (rows, block.ravel()), 1)
                agree += cnt.max(axis=1)
                off += k
            dis = len(R) - agree
            i = int(np.argmin(dis))
            if worst is None or dis[i] < worst:
                worst = int(dis[i])
                worst_f = F[i].tolist()
            count += len(F)
        out({"check": "C_cor2_exhaustive", "p": p, "d": d, "R": len(R),
             "vectors": count, "min_disagreements_dist_ge_1": worst,
             "bound_(p-1)/4": bound, "ok": worst >= bound,
             "minimizer": worst_f})


def check_D():
    for r in [5, 7, 11, 13, 17, 19]:
        q, a, b, chi, diff = field_sq(r)
        xs = np.arange(q)
        one = 1 * r + 0  # element a=1, b=0 is index 1*r
        c0 = chi
        c1 = chi[diff[:, one]]
        D = xs[(c0 == 1) & (c1 == 1)]
        H = xs[b == 0]
        f_supp = np.array([x for x in H if x not in (0, one)])
        in_D = bool(np.all(np.isin(f_supp, D)))
        R = xs[~np.isin(xs, D) & (xs != 0) & (xs != one)]
        Sf = chi[diff[np.ix_(R, f_supp)]].sum(axis=1)
        pred = -1 - c0[R] - c1[R]
        exact = bool(np.all(Sf == pred))
        # disagreements with best three-cell fit
        dis = 0
        for key in [(1, -1), (-1, 1), (-1, -1)]:
            sel = (c0[R] == key[0]) & (c1[R] == key[1])
            v = Sf[sel]
            vals, cnts = np.unique(v, return_counts=True)
            dis += int(sel.sum() - cnts.max())
        out({"check": "D_square_failure", "q": q, "support_in_D": in_D,
             "Sf_equals_-1-chi(x)-chi(x-1)_on_R": exact,
             "three_cell_disagreements": dis,
             "prime_bound_(q-1)/4": (q - 1) // 4})


if __name__ == "__main__":
    which = sys.argv[1:] or ["A", "B", "C", "D"]
    for w in which:
        {"A": check_A, "B": check_B, "C": check_C, "D": check_D}[w]()
