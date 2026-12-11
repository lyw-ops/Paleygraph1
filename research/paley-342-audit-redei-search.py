#!/usr/bin/env python3
"""R342 line B2 audit: finite tests of (1), (2), (4) and the main theorem.

Usage
  search Q SEED ITERS RESTARTS    one field F_Q, Q a prime = 1 mod 4 or the
                                  square of an odd prime (5, 7, 11, 13, 17, 19)
  Output: one JSON line per family, with the extreme values found.

Quantities (r = sqrt(Q), S_A = [chi(x-y)]_{x,y in A}, integer matrix):
  rho1(V)  = |sum_{x,y in V} chi(x-y)| / (v(v-1))      claimed <= 0.88, v >= t
  rho2(V)  = |tr S_V^3| / (v(v-1)(v-2))                claimed <= 0.88, v >= t+1
  norm(A)  = ||S_A|| / r  (= ||T_A||)                  claimed <= 0.995, |A| <= 1.03 r
  top(A), bot(A) = largest and smallest eigenvalue of S_A / r for A in D.
Integers are exact (numpy int64); eigenvalues are binary64 (numpy eigvalsh).
The quadratic character of F_{r^2} is the Legendre symbol of the norm.
"""
import sys
import json
import random
import numpy as np
from math import isqrt


class Field:
    def __init__(self, q):
        self.q = q
        r0 = isqrt(q)
        if r0 * r0 == q:
            self.e, self.r0 = 2, r0
        else:
            self.e, self.r0 = 1, q
        r0 = self.r0
        leg = np.zeros(r0, dtype=np.int64)
        for x in range(1, r0):
            leg[x * x % r0] = 1
        leg[1:][leg[1:] == 0] = -1
        self.leg = leg
        if self.e == 2:
            nu = next(x for x in range(2, r0) if leg[x] == -1)
            self.nu = nu
            idx = np.arange(q)
            self.a = idx % r0
            self.b = idx // r0
        else:
            self.nu = 0
            self.a = np.arange(q)
            self.b = np.zeros(q, dtype=np.int64)
        assert self.chi_diff(np.array([1]), np.array([0]))[0, 0] == 1

    def chi_diff(self, X, Y):
        """matrix chi(x - y) for x in X, y in Y (index arrays)."""
        r0 = self.r0
        da = (self.a[X][:, None] - self.a[Y][None, :]) % r0
        if self.e == 1:
            return self.leg[da]
        db = (self.b[X][:, None] - self.b[Y][None, :]) % r0
        N = (da * da - self.nu * db * db) % r0
        return self.leg[N]

    def elem(self, a, b=0):
        return (a % self.r0) + self.r0 * (b % self.r0) if self.e == 2 else a % self.q

    def D(self):
        allx = np.arange(self.q)
        c0 = self.chi_diff(allx, np.array([0]))[:, 0]
        c1 = self.chi_diff(np.array([1]), allx)[0, :]
        return allx[(c0 == 1) & (c1 == 1)]


def stats(F, A):
    A = np.asarray(A)
    v = len(A)
    S = F.chi_diff(A, A)
    r = F.q ** 0.5
    ev = np.linalg.eigvalsh(S.astype(float)) / r
    S2 = S @ S
    H = int(np.sum(S2 * S.T))
    s1 = int(S.sum())
    out = {
        "v": v,
        "norm": float(max(ev[-1], -ev[0])),
        "top": float(ev[-1]),
        "bot": float(ev[0]),
        "rho1": abs(s1) / (v * (v - 1)) if v > 1 else 0.0,
        "rho2": abs(H) / (v * (v - 1) * (v - 2)) if v > 2 else 0.0,
        "H": H,
    }
    return out


def climb_spectral(F, pool, v, sign, iters, rng, start=None):
    """maximize sign * extreme eigenvalue of S_A over A subset pool, |A| = v,
    by eigenvector-guided swaps with random restarts of the swap choice."""
    pool = np.asarray(pool)
    r = F.q ** 0.5
    if start is None:
        A = list(rng.sample(list(pool), v))
    else:
        A = list(start)[:v]
        rest = [x for x in pool if x not in set(A)]
        A += rng.sample(rest, v - len(A))
    def val(A):
        ev, W = np.linalg.eigh(F.chi_diff(np.array(A), np.array(A)).astype(float))
        if sign > 0:
            return ev[-1] / r, W[:, -1]
        return -ev[0] / r, W[:, 0]
    best, w = val(A)
    inA = set(A)
    for it in range(iters):
        out = [x for x in pool if x not in inA]
        if not out:
            break
        out = np.array(out)
        C = F.chi_diff(out, np.array(A)).astype(float)
        gain = (C @ w) ** 2
        if rng.random() < 0.7:
            j = int(np.argmax(gain))
            i = int(np.argmin(np.abs(w)))
        else:
            cand = np.argsort(-gain)[: max(3, len(gain) // 10)]
            j = int(rng.choice(list(cand)))
            i = rng.randrange(v)
        B = list(A)
        B[i] = int(out[j])
        nv, nw = val(B)
        if nv > best:
            inA.discard(A[i])
            inA.add(B[i])
            A, best, w = B, nv, nw
    return best, A


def climb_triangle(F, pool, v, iters, rng, which="H"):
    """maximize |tr S^3| (which = H) or |sum S| (which = S) over v-subsets."""
    pool = list(pool)
    A = rng.sample(pool, v)
    def score(A):
        S = F.chi_diff(np.array(A), np.array(A))
        if which == "H":
            return abs(int(np.sum((S @ S) * S.T)))
        return abs(int(S.sum()))
    best = score(A)
    inA = set(A)
    for it in range(iters):
        out = [x for x in pool if x not in inA]
        # sample candidates
        cands = rng.sample(out, min(len(out), 40))
        i = rng.randrange(v)
        improved = False
        for x in cands:
            B = list(A)
            B[i] = x
            sc = score(B)
            if sc > best:
                inA.discard(A[i]); inA.add(x)
                A, best, improved = B, sc, True
                break
    return best, A


def greedy_clique(F, pool, rng, sign=1, start=None):
    pool = list(pool)
    rng.shuffle(pool)
    C = [] if start is None else list(start)
    for x in pool:
        if x in C:
            continue
        if not C or np.all(F.chi_diff(np.array([x]), np.array(C))[0] == sign):
            C.append(x)
    return C


def max_clique_through_01(F, limit_nodes=300_000):
    """exact maximum clique containing 0 and 1 (the Paley graph is arc
    transitive, so this is the clique number) by branch and bound on bitsets.
    Returns (clique, exact_flag)."""
    Dp = [int(x) for x in F.D()]  # common neighbours of 0 and 1
    n = len(Dp)
    adj = F.chi_diff(np.array(Dp), np.array(Dp)) == 1
    nb = [0] * n
    for i in range(n):
        m = 0
        for j in np.nonzero(adj[i])[0]:
            if j != i:
                m |= 1 << int(j)
        nb[i] = m
    best = []
    nodes = [0]
    exact = [True]

    def expand(R, P):
        nodes[0] += 1
        if nodes[0] > limit_nodes:
            exact[0] = False
            return
        if P == 0:
            if len(R) > len(best):
                best[:] = R
            return
        if len(R) + bin(P).count("1") <= len(best):
            return
        while P:
            if len(R) + bin(P).count("1") <= len(best):
                return
            i = P.bit_length() - 1
            expand(R + [i], P & nb[i])
            P &= ~(1 << i)
            if not exact[0]:
                return

    expand([], (1 << n) - 1)
    return [0, F.elem(1)] + [Dp[i] for i in best], exact[0]


def subgroup_families(F, v):
    """for prime fields: multiplicative subgroups and cosets of order close to
    v, geometric progressions, intervals, squares of an interval."""
    fams = {}
    q = F.q
    if F.e != 1:
        return fams
    p = q
    g = next(x for x in range(2, p) if all(pow(x, (p - 1) // f, p) != 1 for f in prime_factors(p - 1)))
    for d in sorted(d for d in divisors(p - 1) if v // 2 <= d <= 2 * v):
        h = pow(g, (p - 1) // d, p)
        G = [pow(h, i, p) for i in range(d)]
        fams[f"subgroup{d}"] = G[:v]
        fams[f"subgroup{d}+0"] = ([0] + G)[:v]
        fams[f"coset{d}"] = [g * x % p for x in G][:v]
    fams["geometric_g"] = [pow(g, i, p) for i in range(v)]
    fams["geometric_g2"] = [pow(g, 2 * i, p) for i in range(v)]
    fams["interval"] = list(range(v))
    fams["squares_of_interval"] = sorted(set(i * i % p for i in range(1, 3 * v)))[:v]
    fams["inverses_of_interval"] = [pow(i, p - 2, p) for i in range(1, v + 1)]
    return fams


def prime_factors(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def main():
    q = int(sys.argv[2])
    seed = int(sys.argv[3])
    iters = int(sys.argv[4])
    restarts = int(sys.argv[5])
    rng = random.Random(seed)
    F = Field(q)
    r = q ** 0.5
    vmax = int(1.03 * r)
    t = int(0.99 * r)
    D = [int(x) for x in F.D()]
    allx = list(range(q))
    res = {"q": q, "square": F.e == 2, "r": r, "vmax": vmax, "t": t, "|D|": len(D)}
    # full matrix M on D
    MD = F.chi_diff(np.array(D), np.array(D)).astype(float) / r
    ev = np.linalg.eigvalsh(MD)
    res["lambda_max_M"] = float(ev[-1])
    res["lambda_min_M"] = float(ev[0])
    print(json.dumps(res))
    rows = []

    Dset = set(D)

    def rec(fam, A):
        A = [int(x) for x in A]
        assert len(set(A)) == len(A), fam
        if len(A) < 3:
            return
        st = stats(F, A)
        st["family"] = fam
        st["inD"] = set(A) <= Dset
        rows.append(st)
        print(json.dumps(st))

    # random supports
    for i in range(restarts):
        rec("random_D", rng.sample(D, vmax))
        rec("random_F", rng.sample(allx, vmax))
        rec("random_F_t", rng.sample(allx, t))
    # cliques
    if F.e == 1 and q <= 4100:
        C, exact = max_clique_through_01(F)
        rec("max_clique" + ("" if exact else "_partial"), C)
        rec("max_clique_minus01_in_D", [x for x in C if x not in (0, 1)])
    for i in range(restarts):
        C = greedy_clique(F, D, rng)
        rec("greedy_clique_D", C)
    # subfield control at squares
    if F.e == 2:
        sub = [F.elem(a) for a in range(F.r0)]
        rec("subfield", sub)
        Asub = [x for x in sub if x not in (0, F.elem(1))]
        assert set(Asub) <= set(D)
        rec("subfield_minus01_in_D", Asub)
        extra = [x for x in D if x not in set(Asub)]
        rec("subfield_minus01_plus_D_points", Asub + rng.sample(extra, max(0, vmax - len(Asub))))
    # structured families at primes
    for fam, A in subgroup_families(F, vmax).items():
        rec(fam, A)
        rec(fam + "_capD", [x for x in A if x in set(D)])
    # hill climbing on the spectrum (A in D: top and bottom; A in F: norm)
    for i in range(restarts):
        b, A = climb_spectral(F, D, vmax, +1, iters, rng)
        rec("climb_top_D", A)
        b, A = climb_spectral(F, D, vmax, -1, iters, rng)
        rec("climb_bot_D", A)
        b, A = climb_spectral(F, allx if q <= 12000 else rng.sample(allx, 4000), vmax, +1, iters, rng)
        rec("climb_top_F", A)
        b, A = climb_spectral(F, allx if q <= 12000 else rng.sample(allx, 4000), vmax, -1, iters, rng)
        rec("climb_bot_F", A)
        C = greedy_clique(F, D, rng)
        b, A = climb_spectral(F, D, vmax, +1, iters, rng, start=C)
        rec("climb_top_D_from_clique", A)
    # hill climbing on the triangle and pair sums
    for i in range(max(1, restarts // 2)):
        b, A = climb_triangle(F, allx, t + 1, iters, rng, "H")
        rec("climb_H_F_t+1", A)
        b, A = climb_triangle(F, allx, vmax, iters, rng, "H")
        rec("climb_H_F_vmax", A)
        b, A = climb_triangle(F, allx, t, iters, rng, "S")
        rec("climb_S_F_t", A)
    # summary
    summ = {"summary": True, "q": q, "square": F.e == 2}
    for key in ("norm", "top", "rho1", "rho2"):
        cand = [x for x in rows if (key != "rho1" or x["v"] >= t) and (key != "rho2" or x["v"] >= t + 1) and x["v"] <= max(vmax, t + 1)]
        bestrow = max(cand, key=lambda x: x[key])
        summ["max_" + key] = [bestrow[key], bestrow["family"], bestrow["v"]]
    inD = [x for x in rows if x["inD"] and x["v"] <= vmax]
    if inD:
        b1 = max(inD, key=lambda x: x["top"])
        b2 = min(inD, key=lambda x: x["bot"])
        summ["max_top_inD"] = [b1["top"], b1["family"], b1["v"]]
        summ["min_bot_inD"] = [b2["bot"], b2["family"], b2["v"]]
    bestbot = min(rows, key=lambda x: x["bot"])
    summ["min_bot"] = [bestbot["bot"], bestbot["family"], bestbot["v"]]
    print(json.dumps(summ))


if __name__ == "__main__":
    if sys.argv[1] == "search":
        main()
