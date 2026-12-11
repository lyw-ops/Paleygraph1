"""R342 line A2 audit: tests at primes of Corollary R^s, Corollary F, the
two-level Rayleigh quotients and Proposition J of
research/claude-weighted-wronskian-342.md; and the value of the separate
bounds (asymptotic relaxation without Proposition J).

Auditor script (Claude Opus subagent, agent audit, not a certification).

Parts:
 flat     at p in {101, 401, 1009, 2017} and n = floor(K sqrt p), K in
          {0.75, 1, 1.5, 2}: heuristic local search (seeded) for signed flat
          vectors f in {-1, 0, 1} with large S_s = sqrt(p) <f, T f>.  Every
          found vector is then checked EXACTLY (integers and Fractions):
          Corollary R^s (n^2 (1 - 2 gamma) <= d + 3n) and Corollary F with the
          tightest admissible K = max(n / sqrt p, 1 / sqrt 2).  The search is a
          heuristic; only the verification is exact.
 twolevel at the same primes, |A| = |B| = floor(alpha sqrt p), alpha in
          {0.75, 1}: heuristic search for two-level signed vectors
          sigma (1_A + theta 1_B) with large Rayleigh quotient, theta in [0, 1].
          The integers S_A, S_AB, S_B are exact; the maximum over theta is
          computed in binary64.  Also lambda_max(T_S) on the same support.
          Proposition J is checked exactly on every found pair (s constant on A
          and on B, both cross signs, both nu, a grid of (n_A, n_B, R)).
 sep      [binary64 grid] sup of lambda_max [[a, c], [c, b]] under the
          separate asymptotic bounds only: Corollary S/F for A, for B, for
          1_A +- 1_B, the bipartite Wronskian bound for the cross block, and
          eigenvalues in [-1, 1]; |A| = |B| = alpha sqrt p.

Usage: .venv/bin/python -B research/paley-342-audit-wronskian-flat.py
"""
import json
import math
import random
import sys
from fractions import Fraction as Fr

import numpy as np

PRIMES = (101, 401, 1009, 2017)


def out(row):
    print(json.dumps(row, sort_keys=True), flush=True)


def chi_matrix(p):
    d = (p - 1) // 2
    chi = np.array([0] + [1 if pow(x, d, p) == 1 else -1 for x in range(1, p)], dtype=np.int64)
    idx = (np.arange(p)[:, None] - np.arange(p)[None, :]) % p
    return chi[idx]


# ------------------------------------------------------------------ flat
def local_search_flat(C, n, rng, iters):
    p = C.shape[0]
    S = list(rng.sample(range(p), n))
    sg = {x: rng.choice((1, -1)) for x in S}
    inset = np.zeros(p, dtype=bool)
    inset[S] = True
    svec = np.zeros(p, dtype=np.int64)
    for x in S:
        svec[x] = sg[x]
    h = C @ svec  # h[x] = sum_{y in S} s_y chi(x - y)
    val = int(svec @ h)
    best = (val, svec.copy())
    T = 2.0 * n
    for it in range(iters):
        T *= 0.9993
        if rng.random() < 0.3:
            x = rng.choice(S)
            dv = -4 * svec[x] * h[x]
            if dv >= 0 or rng.random() < math.exp(dv / max(T, 1e-9)):
                h -= 2 * svec[x] * C[:, x]
                svec[x] = -svec[x]
                val += int(dv)
        else:
            j = rng.randrange(n)
            x = S[j]
            sx = svec[x]
            hz = h - sx * C[:, x]
            gain = -2 * sx * h[x] + 2 * np.abs(hz)
            gain[inset] = -10 ** 9
            if rng.random() < 0.5:
                z = int(np.argmax(gain))
            else:
                cand = np.nonzero(~inset)[0]
                z = int(rng.choice(list(cand)))
            dv = int(gain[z])
            if dv >= 0 or rng.random() < math.exp(dv / max(T, 1e-9)):
                sz = 1 if hz[z] >= 0 else -1
                h -= sx * C[:, x]
                svec[x] = 0
                inset[x] = False
                h += sz * C[:, z]
                svec[z] = sz
                inset[z] = True
                S[j] = z
                val += dv
        if val > best[0]:
            best = (val, svec.copy())
    return best


def check_flat(p, n, Sval):
    d = (p - 1) // 2
    D = d + 3 * n
    E = Fr(n * (n - 1) - Sval, 2)
    eps = E / (n * n)
    # Corollary R^s (needs eps <= 1/2)
    if eps <= Fr(1, 2):
        rhs_u = Fr(D, n * n)
        need = 1 - rhs_u  # need 2 gamma >= need
        Rs_ok = need <= 0 or 4 * eps * (1 - eps) >= need * need
    else:
        Rs_ok = None
    # Corollary F with K = max(n / sqrt p, 1 / sqrt 2)
    if Sval <= 0:
        F_ok = True
    else:
        lhs = Fr(Sval * Sval, n * n * p)
        if 2 * n * n >= p:  # K = n / sqrt p >= 1/sqrt 2
            F_ok = lhs <= 1 - Fr(p, 4 * n * n) + Fr(7 * n, p)
        else:  # K = 1/sqrt 2: lhs <= 1/2 + 7 / sqrt(2 p)
            x = lhs - Fr(1, 2)
            F_ok = x <= 0 or x * x <= Fr(49, 2 * p)
    return Rs_ok, F_ok


def flat_part():
    ok = True
    for p in PRIMES:
        C = chi_matrix(p)
        rng = random.Random(342 + p)
        for K in (0.75, 1.0, 1.5, 2.0):
            n = int(K * math.sqrt(p))
            if n > (p - 1) // 2 + 1:
                continue
            best = None
            for rep in range(4):
                v, svec = local_search_flat(C, n, rng, 6000 if p > 1000 else 8000)
                if best is None or v > best[0]:
                    best = (v, svec)
            v, svec = best
            # recompute exactly
            idx = np.nonzero(svec)[0]
            Sval = int(svec[idx] @ C[np.ix_(idx, idx)] @ svec[idx])
            assert Sval == v and len(idx) == n
            Rs_ok, F_ok = check_flat(p, n, Sval)
            Keff = max(n / math.sqrt(p), 1 / math.sqrt(2))
            Fb = math.sqrt(1 - 1 / (4 * Keff ** 2) + 7 * Keff / math.sqrt(p))
            rq = Sval / (n * math.sqrt(p))
            npos = int((svec[idx] > 0).sum())
            row = {"part": "flat", "p": p, "K": K, "n": n, "S_s": Sval, "RQ": rq,
                   "CorF_bound": Fb, "asymptotic_sqrt(1-1/4K^2)": math.sqrt(max(0, 1 - 1 / (4 * Keff ** 2))),
                   "plus_signs": npos, "Rs_ok": Rs_ok, "F_ok": F_ok}
            ok = ok and (Rs_ok is not False) and F_ok
            out(row)
    return ok


# ------------------------------------------------------------------ two-level
def best_theta(SA, SAB, SB, a, b, p):
    """max over theta in [0,1] of (SA + 2 th SAB + th^2 SB) / (sqrt p (a + th^2 b)); binary64."""
    def val(th):
        return (SA + 2 * th * SAB + th * th * SB) / (math.sqrt(p) * (a + th * th * b))
    cands = [0.0, 1.0]
    # stationary points: derivative numerator  SAB a - (SA b - SB a) th - SAB b th^2 = 0
    A2, A1, A0 = -SAB * b, -(SA * b - SB * a), SAB * a
    if A2 != 0:
        disc = A1 * A1 - 4 * A2 * A0
        if disc >= 0:
            for r in ((-A1 + math.sqrt(disc)) / (2 * A2), (-A1 - math.sqrt(disc)) / (2 * A2)):
                if 0 <= r <= 1:
                    cands.append(r)
    elif A1 != 0:
        r = -A0 / A1
        if 0 <= r <= 1:
            cands.append(r)
    v, th = max((val(t), t) for t in cands)
    return v, th


def twolevel_obj(C, A, B, sA, sB, p):
    SA = int(sA @ C[np.ix_(A, A)] @ sA)
    SB = int(sB @ C[np.ix_(B, B)] @ sB)
    SAB = int(sA @ C[np.ix_(A, B)] @ sB)
    v, th = best_theta(SA, SAB, SB, len(A), len(B), p)
    return v, th, (SA, SAB, SB)


def search_twolevel(C, k, rng, iters):
    p = C.shape[0]
    m = 2 * k
    # start: eigen-guided support of size m
    S = rng.sample(range(p), m)
    for _ in range(40):
        w, V = np.linalg.eigh(C[np.ix_(S, S)].astype(float))
        v = V[:, -1]
        full = C[:, S].astype(float) @ v
        full[S] = 0.0  # points already in S are not candidates
        worst = int(np.argmin(np.abs(v)))
        z = int(np.argmax(np.abs(full)))
        if abs(full[z]) > abs(v[worst]) * w[-1] + 1e-9:
            S[worst] = z
        else:
            break
    w, V = np.linalg.eigh(C[np.ix_(S, S)].astype(float))
    v = V[:, -1]
    order = np.argsort(-np.abs(v))
    A = [S[i] for i in order[:k]]
    B = [S[i] for i in order[k:]]
    sA = np.array([1 if v[i] >= 0 else -1 for i in order[:k]], dtype=np.int64)
    sB = np.array([1 if v[i] >= 0 else -1 for i in order[k:]], dtype=np.int64)
    cur = twolevel_obj(C, A, B, sA, sB, p)
    best = (cur[0], list(A), list(B), sA.copy(), sB.copy(), cur)
    T = 0.02
    for it in range(iters):
        T *= 0.9995
        A2, B2, sA2, sB2 = list(A), list(B), sA.copy(), sB.copy()
        mv = rng.random()
        used = set(A) | set(B)
        if mv < 0.25:
            i = rng.randrange(k)
            sA2[i] = -sA2[i]
        elif mv < 0.5:
            i = rng.randrange(k)
            sB2[i] = -sB2[i]
        elif mv < 0.75:
            i = rng.randrange(k)
            z = rng.randrange(p)
            if z in used:
                continue
            A2[i] = z
            sA2[i] = rng.choice((1, -1))
        else:
            i = rng.randrange(k)
            z = rng.randrange(p)
            if z in used:
                continue
            B2[i] = z
            sB2[i] = rng.choice((1, -1))
        new = twolevel_obj(C, A2, B2, sA2, sB2, p)
        if new[0] >= cur[0] or rng.random() < math.exp((new[0] - cur[0]) / T):
            A, B, sA, sB, cur = A2, B2, sA2, sB2, new
            if cur[0] > best[0]:
                best = (cur[0], list(A), list(B), sA.copy(), sB.copy(), cur)
    S = best[1] + best[2]
    assert len(set(S)) == len(S)
    lam = float(np.linalg.eigvalsh(C[np.ix_(S, S)].astype(float))[-1]) / math.sqrt(p)
    return best, lam, w[-1] / math.sqrt(p)


def propJ_check(C, A, B, p):
    d = (p - 1) // 2
    a, b = len(A), len(B)
    inst = 0
    viol = 0
    for nu in (1, -1):
        for sBc in (1, -1):
            # s = 1 on A, sBc on B; pair bad iff chi != nu s_x s_y
            CAA = C[np.ix_(A, A)]
            CBB = C[np.ix_(B, B)]
            CAB = C[np.ix_(A, B)]
            EAA = int(((CAA != 0) & (CAA != nu)).sum())
            EBB = int(((CBB != 0) & (CBB != nu)).sum())
            EAB = int((CAB != nu * sBc).sum())
            for nA in range(0, a + 1, max(1, a // 5)):
                for nB in range(0, b + 1, max(1, b // 5)):
                    n = nA + nB
                    if n < 3 or n > d + 1:
                        continue
                    DA = Fr(nA, a) * Fr(EAA, a) + Fr(nB, b) * Fr(EAB, a)
                    DB = Fr(nA, a) * Fr(EAB, b) + Fr(nB, b) * Fr(EBB, b)
                    for R in range(1, (n - 1) // 2 + 1):
                        def G(r):
                            r = max(r, 0)
                            return r * (n - 1 - 2 * R + r)
                        inst += 1
                        if a * G(R - DA) + b * G(R - DB) > R * (d + n - 2 * R):
                            viol += 1
    return inst, viol


def twolevel_part():
    ok = True
    for p in PRIMES:
        C = chi_matrix(p)
        rng = random.Random(9342 + p)
        for alpha in (0.75, 1.0):
            k = int(alpha * math.sqrt(p))
            best = None
            for rep in range(3):
                res, lam, lam0 = search_twolevel(C, k, rng, 4000 if p > 1000 else 6000)
                if best is None or res[0] > best[0][0]:
                    best = (res, lam, lam0)
            res, lam, lam0 = best
            val, A, B, sA, sB, (v2, th, ints) = res
            inst, viol = propJ_check(C, A, B, p)
            ok = ok and viol == 0
            out({"part": "twolevel", "p": p, "alpha": alpha, "k": k, "best_two_level_RQ": val,
                 "theta": th, "S_A_S_AB_S_B": list(ints), "lambda_max_T_S_on_support": lam,
                 "lambda_max_eigen_guided_start": float(lam0),
                 "propJ_instances": inst, "propJ_violations": viol})
    return ok


# ------------------------------------------------------------------ separate bounds
def phi(kap):
    u = min(1.0, 1.0 / (2 * kap * kap))
    return kap * math.sqrt(u * (2 - u))


def sep_part():
    """Two variants: (i) A, B, 1_A +- 1_B, cross block, eigenvalues; (ii) in addition
    every averaged subset 1_A' +- 1_B' with |A'| = x|A|, |B'| = y|B|, (x, y) on a
    20 x 20 grid (Lemma A averaging), against phi((x + y) alpha)."""
    rows = []
    xs = np.linspace(0.05, 1, 20)
    for alpha in (0.5, 0.55, 0.6, 0.62, 0.64, 0.66, 0.68, 0.7, 0.7071, 0.75, 0.8, 1.0):
        pa = phi(alpha)
        u = min(1.0, 1.0 / (2 * alpha * alpha))
        cmax = alpha * math.sqrt(u * (2 - u))
        N = 161
        a = np.linspace(-alpha, pa, N)[:, None, None]
        b = np.linspace(-alpha, pa, N)[None, :, None]
        c = np.linspace(-cmax, cmax, N)[None, None, :]
        h = (a + b) / 2
        r = np.sqrt(((a - b) / 2) ** 2 + c ** 2)
        lmax = h + r
        lmin = h - r
        base = (lmax <= 1 + 1e-12) & (lmin >= -1 - 1e-12)
        pu = phi(2 * alpha)
        f1 = base & ((a + 2 * c + b) / 2 <= pu + 1e-12) & ((a - 2 * c + b) / 2 <= pu + 1e-12)
        v1 = float(np.max(np.where(f1, lmax, -9)))
        f2 = base.copy()
        for x in xs:
            for y in xs:
                bnd = phi((x + y) * alpha)
                for sg in (1, -1):
                    f2 &= ((x * x * a + 2 * x * y * sg * c + y * y * b) / (x + y) <= bnd + 1e-12)
        V = np.where(f2, lmax, -9)
        i = np.unravel_index(np.argmax(V), V.shape)
        rows.append({"alpha": alpha, "sep_value_union_only": round(v1, 5), "sep_value_with_subsets": round(float(V[i]), 5),
                     "argmax_a_b_c": [round(float(a.flat[i[0]]), 3), round(float(b.flat[i[1]]), 3), round(float(c.flat[i[2]]), 3)]})
    out({"part": "sep", "note": "binary64 grid 161^3; separate bounds only, no Proposition J", "rows": rows})
    return True


def main():
    parts = sys.argv[1:] or ["flat", "twolevel", "sep"]
    summ = {}
    if "sep" in parts:
        summ["sep_done"] = sep_part()
    if "flat" in parts:
        summ["flat_exact_checks_ok"] = flat_part()
    if "twolevel" in parts:
        summ["propJ_ok"] = twolevel_part()
    out(dict(part="summary", **summ))


if __name__ == "__main__":
    main()
