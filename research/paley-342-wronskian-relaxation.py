"""R342 line A2: the two-level relaxation of the Wronskian degree-profile
inequalities (research/claude-weighted-wronskian-342.md, sections 4.4 to 4.6).

Two parts.

1. propJ (exact, Fractions): Proposition J checked on genuine Paley data.  For a
   prime p, disjoint A, B (a greedy near-clique and a seeded random set), every
   sign pattern constant on A and on B, both orientations nu, and a grid of
   (n_A, n_B, R), the inequality
       |A| G(R - D_A) + |B| G(R - D_B) <= R (d + n - 2R),
       G(r) = r_+ (n - 1 - 2R + r_+),
   with D_A, D_B the averaged switched-bad degrees of Proposition J.

2. value (binary64, heuristic optimisation): the value
       Lambda(alpha, beta) = sup lambda_max [[a, c], [c, b]]
   over (eA, eB, eAB) in [0,1]^3 subject to all asymptotic constraints
   Psi <= 0 (block signs, out-of-Y points with their better sign, both nu) and
   eigenvalues in [-1, 1]; a = alpha(1-2eA), b = beta(1-2eB),
   c = sqrt(alpha beta)(1-2eAB).  Differential evolution, seeded; the reported
   point is re-checked on a finer grid (column fine_psi, <= 0 means feasible on
   that grid).  These are numerical values, not certificates; the certificates
   are in research/paley-342-wronskian-barrier-certificate.py.

Replay (about 3 minutes on 12 cores):
  .venv/bin/python -B research/paley-342-wronskian-relaxation.py
"""
import json
import random
from fractions import Fraction as Fr
from multiprocessing import Pool

import numpy as np
from scipy.optimize import differential_evolution


def chi_table(p):
    d = (p - 1) // 2
    return [0] + [1 if pow(x, d, p) == 1 else -1 for x in range(1, p)]


def propJ(p, seed):
    rng = random.Random(seed)
    chi = chi_table(p)
    d = (p - 1) // 2
    s = int(p ** 0.5)
    A = [0]
    for v in rng.sample(range(1, p), p - 1):
        if len(A) >= s:
            break
        bad = sum(1 for a in A if chi[(v - a) % p] == -1)
        if bad <= 0.12 * len(A):
            A.append(v)
    rest = [v for v in range(p) if v not in set(A)]
    B = rng.sample(rest, s)
    viol = 0
    inst = 0
    for nu in (1, -1):
        for sB in (1, -1):
            sign = {a: 1 for a in A}
            sign.update({b: sB for b in B})

            def bad(x, y):
                return chi[(x - y) % p] != nu * sign[x] * sign[y]
            EAA = sum(1 for x in A for y in A if x != y and bad(x, y))
            EBB = sum(1 for x in B for y in B if x != y and bad(x, y))
            EAB = sum(1 for x in A for y in B if bad(x, y))
            a, b = len(A), len(B)
            for nA in range(0, a + 1, max(1, a // 6)):
                for nB in range(0, b + 1, max(1, b // 6)):
                    n = nA + nB
                    if n < 3 or n > d + 1:
                        continue
                    DA = Fr(nA, a) * Fr(EAA, a) + Fr(nB, b) * Fr(EAB, a)
                    DB = Fr(nA, a) * Fr(EAB, b) + Fr(nB, b) * Fr(EBB, b)
                    for R in range(1, (n - 1) // 2 + 1):
                        def G(r):
                            r = max(r, 0)
                            return r * (n - 1 - 2 * R + r)
                        lhs = a * G(R - DA) + b * G(R - DB)
                        rhs = R * (d + n - 2 * R)
                        inst += 1
                        if lhs > rhs:
                            viol += 1
    return {"kind": "propJ", "p": p, "sizes": [len(A), len(B)], "instances": inst,
            "violations": viol, "ok": viol == 0}


def gfun(rho, y, delta):
    r = np.maximum(rho - delta, 0.0)
    return r * np.maximum(y - 2 * rho + r, 0.0)


def psi(al, be, eA, eB, eAB, NY=13, NR=24):
    muAA, muBB, muAB = 1 - 2 * eA, 1 - 2 * eB, 1 - 2 * eAB
    yA = np.linspace(0, al, NY)[:, None, None]
    yB = np.linspace(0, be, NY)[None, :, None]
    y = yA + yB
    t = np.linspace(0, 0.5, NR + 1)[1:][None, None, :]
    rho = t * y
    worst = -1e9
    for nu in (1, -1):
        for sB in (1, -1):
            mA = nu * (muAA * yA + muAB * sB * yB)
            mB = nu * (muAB * yA + muBB * sB * yB)
            lhs = (yA * gfun(rho, y, (y - mA) / 2) + (al - yA) * gfun(rho, y, (y - np.abs(mA)) / 2)
                   + yB * gfun(rho, y, (y - sB * mB) / 2) + (be - yB) * gfun(rho, y, (y - np.abs(mB)) / 2))
            v = np.where(np.broadcast_to(y, lhs.shape) > 1e-9, lhs / np.maximum(rho, 1e-12) - 0.5, -1e9)
            worst = max(worst, float(v.max()))
    return worst


def lam(al, be, eA, eB, eAB):
    a = al * (1 - 2 * eA)
    b = be * (1 - 2 * eB)
    c = np.sqrt(al * be) * (1 - 2 * eAB)
    m = (a + b) / 2
    r = np.sqrt(((a - b) / 2) ** 2 + c * c)
    return m + r, m - r


def objective(x, al, be):
    l1, l0 = lam(al, be, *x)
    pen = max(0.0, psi(al, be, *x)) + max(0.0, l1 - 1) + max(0.0, -1 - l0)
    return -l1 + 50 * pen


def value(ab):
    al, be = ab
    res = differential_evolution(objective, [(0, 1)] * 3, args=(al, be), seed=1, tol=1e-12,
                                 maxiter=400, popsize=20, polish=False)
    x = res.x
    return {"kind": "value", "alpha": al, "beta": be, "Lambda_found": round(float(lam(al, be, *x)[0]), 5),
            "fine_psi": round(psi(al, be, *x, NY=41, NR=100), 5),
            "eA_eB_eAB": [round(float(v), 4) for v in x]}


def main():
    rows = [propJ(1009, 342101), propJ(2017, 342102)]
    for r in rows:
        print(json.dumps(r, sort_keys=True), flush=True)
    pairs = [(a, a) for a in (0.6, 0.65, 0.7, 0.72, 0.75, 0.78, 0.8, 0.9, 1.0, 1.2)] + [(1.0, 0.5), (1.0, 0.7), (2.0, 0.3)]
    with Pool(min(13, len(pairs))) as P:
        for r in P.imap(value, pairs):
            print(json.dumps(r, sort_keys=True), flush=True)
    print(json.dumps({"kind": "summary", "all_ok": all(r["ok"] for r in rows)}))


if __name__ == "__main__":
    main()
