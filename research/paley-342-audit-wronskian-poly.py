"""R342 line A2 audit: independent polynomial-level and exhaustive checks of
Lemma E and Theorem W^s of research/claude-weighted-wronskian-342.md.

Auditor script (Claude Opus subagent, agent audit, not a certification).
Exact arithmetic throughout (python-flint nmod_poly / nmod_mat over F_p, Python
integers).  Written from the statements in the report, not from the worker's
code.

Parts:
 lemmaE   (i) random linearly independent families of degree <= p - 1: the
          Wronskian is nonzero and deg W <= (rho+1)(N-rho); (ii) the bound
          N <= p - 1 is needed: {t, t^(p+1)} is independent with W = 0.
 poly     Theorem W^s at polynomial level for seeded random signed sets Y,
          point sets X containing points outside Y, rho <= 3, p in
          {61, 101, 157, 229}: f_j independent (rank of coefficient matrix),
          W != 0, deg W <= (rho+1)(d+kappa-rho), ord_x W >= r_x(m_x-rho-1+r_x)
          at every x in X, jet rank at x <= delta_x.  Also the identity
          chi(1/u - 1/v) = chi(u) chi(v) chi(u - v) of Remark 4.4 at p = 101.
 exh      the inequality (W^s) with X = F_p (each point outside Y given its
          better sign, which maximizes the left side), every Y containing 0 of
          size n <= nmax, every sign vector on Y with s_0 = 1, every admissible
          rho: p = 13 (nmax = 13) and p = 17 (nmax = 9).  Also X = Y.

Usage: .venv/bin/python -B research/paley-342-audit-wronskian-poly.py
"""
import itertools
import json
import random
import sys

import numpy as np
from flint import nmod_mat, nmod_poly


def out(row):
    print(json.dumps(row, sort_keys=True), flush=True)


def chi_table(p):
    d = (p - 1) // 2
    return [0] + [1 if pow(x, d, p) == 1 else -1 for x in range(1, p)]


def wronskian(fs, p):
    k = len(fs)
    der = [[f] for f in fs]
    for row in der:
        for _ in range(1, k):
            row.append(row[-1].derivative())
    W = nmod_poly([0], p)
    for perm in itertools.permutations(range(k)):
        sgn = 1
        for i in range(k):
            for j in range(i + 1, k):
                if perm[i] > perm[j]:
                    sgn = -sgn
        term = nmod_poly([sgn % p], p)
        for i in range(k):
            term = term * der[i][perm[i]]
        W = W + term
    return W


def order_at(W, x, p):
    if W.is_zero():
        return None
    lin = nmod_poly([(-x) % p, 1], p)
    o = 0
    while True:
        q, r = divmod(W, lin)
        if not r.is_zero():
            return o
        W = q
        o += 1


def lemmaE_part():
    rng = random.Random(3421)
    ok = True
    rows = 0
    for p in (31, 61, 101):
        for _ in range(30):
            rho = rng.randint(0, 3)
            N = rng.randint(rho, p - 1)
            while True:
                fs = [nmod_poly([rng.randrange(p) for _ in range(N + 1)], p) for _ in range(rho + 1)]
                M = nmod_mat(rho + 1, N + 1, [int(f.coeffs()[i]) if i < len(f.coeffs()) else 0
                                              for f in fs for i in range(N + 1)], p)
                if M.rank() == rho + 1:
                    break
            W = wronskian(fs, p)
            good = (not W.is_zero()) and W.degree() <= (rho + 1) * (N - rho)
            ok = ok and good
            rows += 1
    p = 31
    t = nmod_poly([0, 1], p)
    fs = [t, t ** (p + 1)]
    W0 = wronskian(fs, p)
    out({"part": "lemmaE", "random_families": rows, "all_nonzero_and_degree_ok": ok,
         "degree_p_plus_1_family_wronskian_zero": W0.is_zero()})
    return ok and W0.is_zero()


def ws_poly_instance(p, X, Y, s, rho):
    d = (p - 1) // 2
    n = len(Y)
    kappa = n - 2 - rho
    assert kappa >= 0 and rho <= d - 1 and d + kappa <= p - 1
    N = d + kappa
    t = nmod_poly([0, 1], p)
    pows = {y: (t - y) ** N for y in Y}
    fs = []
    for j in range(rho + 1):
        f = nmod_poly([0], p)
        for y in Y:
            om = 1
            for z in Y:
                if z != y:
                    om = om * (y - z) % p
            b = s[y] * pow(y, j, p) * pow(om, p - 2, p) % p
            f = f + pows[y] * b
        fs.append(f)
    coeff = []
    for f in fs:
        c = [int(v) for v in f.coeffs()]
        coeff += c + [0] * (N + 1 - len(c))
    indep = nmod_mat(rho + 1, N + 1, coeff, p).rank() == rho + 1
    W = wronskian(fs, p)
    res = {"indep": indep, "W_nonzero": not W.is_zero()}
    degbound = (rho + 1) * (d + kappa - rho)
    res["deg_ok"] = (not W.is_zero()) and W.degree() <= degbound
    Yset = set(Y)
    ok_ord = True
    ok_jet = True
    tot_bound = 0
    for x in X:
        dl = 0
        for y in Y:
            if y != x and pow((x - y) % p, d, p) != (s[x] * s[y]) % p:
                dl += 1
        tau = 0 if x in Yset else 1
        m = kappa + tau
        r = max(0, rho + 1 - dl)
        bound = r * max(0, m - rho - 1 + r)
        tot_bound += bound
        o = order_at(W, x, p)
        if o is None or o < bound:
            ok_ord = False
        if m > 0:
            # Taylor coefficients of order < m at x: f^(k)(x)/k!
            rows = []
            for f in fs:
                g = f
                fact = 1
                row = []
                for k in range(m):
                    if k > 0:
                        g = g.derivative()
                        fact = fact * k % p
                    row.append(int(g(x)) * pow(fact, p - 2, p) % p)
                rows += row
            rk = nmod_mat(rho + 1, m, rows, p).rank()
            if rk > dl:
                ok_jet = False
    res["ord_ok"] = ok_ord
    res["jet_rank_ok"] = ok_jet
    res["sum_bound"] = tot_bound
    res["degW"] = W.degree() if not W.is_zero() else None
    res["degbound"] = degbound
    res["ok"] = all(res[k] for k in ("indep", "W_nonzero", "deg_ok", "ord_ok", "jet_rank_ok"))
    return res


def poly_part():
    rng = random.Random(342342)
    allok = True
    count = 0
    for p in (61, 101, 157, 229):
        chi = chi_table(p)
        for trial in range(10):
            n = rng.randint(4, 9)
            Y = rng.sample(range(p), n)
            # a structured case every other trial: greedy switched near-clique
            if trial % 2 == 1:
                Y = [0]
                sg = {0: 1}
                for v in rng.sample(range(1, p), p - 1):
                    if len(Y) >= n:
                        break
                    sv = rng.choice((1, -1))
                    bad = sum(1 for y in Y if chi[(v - y) % p] != sv * sg[y])
                    if bad <= 1:
                        Y.append(v)
                        sg[v] = sv
                n = len(Y)
                s = dict(sg)
            else:
                s = {y: rng.choice((1, -1)) for y in Y}
            outside = [v for v in rng.sample(range(p), 8) if v not in s][:4]
            for v in outside:
                s[v] = rng.choice((1, -1))
            X = list(Y) + outside
            for rho in range(0, min(3, n - 2) + 1):
                res = ws_poly_instance(p, X, Y, s, rho)
                count += 1
                if not res["ok"]:
                    allok = False
                    out({"part": "poly", "FAIL": True, "p": p, "Y": Y, "rho": rho, **res})
    # Remark 4.4 identity at p = 101, exhaustive over u, v != 0, u != v
    p = 101
    chi = chi_table(p)
    inv = [0] + [pow(u, p - 2, p) for u in range(1, p)]
    ident = all(chi[(inv[u] - inv[v]) % p] == chi[u] * chi[v] * chi[(u - v) % p]
                for u in range(1, p) for v in range(1, p) if u != v)
    out({"part": "poly", "instances": count, "all_ok": allok, "remark44_identity_p101": ident})
    return allok and ident


def exh_part():
    ok = True
    for p, nmax in ((13, 13), (17, 9)):
        d = (p - 1) // 2
        chi = np.array(chi_table(p))
        C = np.array([[chi[(x - y) % p] for y in range(p)] for x in range(p)])  # zero on diagonal
        inst = 0
        viol = 0
        viol_xy = 0
        min_slack = None
        eq_cases = 0
        for n in range(2, nmax + 1):
            for rest in itertools.combinations(range(1, p), n - 1):
                Y = (0,) + rest
                Ymask = np.zeros(p, dtype=bool)
                Ymask[list(Y)] = True
                k = n - 1
                S = np.array(list(itertools.product((1, -1), repeat=k)), dtype=np.int64).reshape(-1, k)
                S = np.hstack([np.ones((S.shape[0], 1), dtype=np.int64), S])  # s_0 = 1
                CY = C[:, list(Y)]  # p x n
                dots = S @ CY.T  # (#signs) x p : sum_y s_y chi(x - y), y != x automatically
                delta = np.empty_like(dots)
                # outside Y: best sign, delta = (n - |dot|)/2
                out_idx = np.nonzero(~Ymask)[0]
                delta[:, out_idx] = (n - np.abs(dots[:, out_idx])) // 2
                # inside Y: s_x fixed, n - 1 terms
                for j, x in enumerate(Y):
                    delta[:, x] = (n - 1 - S[:, j] * dots[:, x]) // 2
                tau = (~Ymask).astype(np.int64)
                for rho in range(0, n - 1):
                    kappa = n - 2 - rho
                    if rho > d - 1 or d + kappa > p - 1:
                        continue
                    r = np.maximum(0, rho + 1 - delta)
                    terms = r * np.maximum(0, kappa + tau[None, :] - rho - 1 + r)
                    lhs = terms.sum(axis=1)
                    lhs_xy = terms[:, list(Y)].sum(axis=1)
                    rhs = (rho + 1) * (d + kappa - rho)
                    inst += lhs.shape[0]
                    viol += int((lhs > rhs).sum())
                    viol_xy += int((lhs_xy > rhs).sum())
                    sl = int((rhs - lhs).min())
                    eq_cases += int((lhs == rhs).sum())
                    min_slack = sl if min_slack is None else min(min_slack, sl)
        out({"part": "exh", "p": p, "nmax": nmax, "instances": inst, "violations_X_eq_Fp": viol,
             "violations_X_eq_Y": viol_xy, "min_slack": min_slack, "equality_instances": eq_cases})
        ok = ok and viol == 0 and viol_xy == 0
    return ok


def main():
    parts = sys.argv[1:] or ["lemmaE", "poly", "exh"]
    summ = {}
    if "lemmaE" in parts:
        summ["lemmaE_ok"] = lemmaE_part()
    if "poly" in parts:
        summ["poly_ok"] = poly_part()
    if "exh" in parts:
        summ["exh_ok"] = exh_part()
    out(dict(part="summary", all_ok=all(summ.values()), **summ))


if __name__ == "__main__":
    main()
