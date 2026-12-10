"""R341 audit, line A: adversarial search against Theorem W and its corollaries
(research/claude-weighted-stepanov-341.md, sections 4.1, 4.6, 4.7).

Exact integer scores; seeded simulated annealing (heuristic search; a found
violation would be a counterexample, no violation is finite evidence only).

Searches, at primes p = 1 mod 4 up to a few hundred:
  W   : (sets of size <= 2 sqrt(p) + 2) maximize max_rho LHS_rho(A) / ((rho+1)(d-rho)) over admissible rho
        with RHS > 0 (a value above 1 refutes (W); RHS = 0 checked exactly).
  M1  : maximize |A| subject to bad degree <= 1; compare with the largest n
        allowed by Corollary M (n rho (n-2-rho) <= (rho+1)(d-rho) for all
        admissible rho >= 1) and with sqrt(d) + d^(1/4) + 2.
  R   : maximize n^2 (1 - 2 gamma) / (d + 2n) (Corollary R; above 1
        refutes it; exact integer test of every final set), and record the largest n found with eps <= 0.05.
  Also: exact clique numbers omega(P_p) for p <= 200 by branch and bound,
  checked against n(n-1) <= d (the rho = 0 case).
Usage: paley-341-audit-stepanov-climb.py [seconds_per_search]
"""
import json
import math
import random
import sys
import time


def primes_1mod4(lo, hi):
    out = []
    for m in range(lo, hi + 1):
        if m % 4 == 1 and m > 1 and all(m % q for q in range(2, int(m ** 0.5) + 1)):
            out.append(m)
    return out


class Paley:
    def __init__(self, p):
        self.p = p
        self.d = (p - 1) // 2
        Q = {(x * x) % p for x in range(1, p)}
        self.bad = [[(a != b and ((a - b) % p) not in Q) for b in range(p)] for a in range(p)]

    def deltas(self, A):
        return [sum(1 for a in A if self.bad[b][a]) for b in A]

    def w_score(self, A):
        n = len(A)
        d = self.d
        dl = self.deltas(A)
        best = None
        exact_viol = False
        for rho in range(0, n):
            kappa = n - 1 - rho
            if kappa > d or rho > d:
                continue
            lhs = 0
            for x in dl:
                r = max(0, rho + 1 - x)
                lhs += r * max(0, kappa - rho - 1 + r)
            rhs = (rho + 1) * (d - rho)
            if lhs > rhs:
                exact_viol = True
            if rhs > 0:
                s = lhs / rhs
                if best is None or s > best[0]:
                    best = (s, rho)
        if best is None:
            best = (0.0, None)
        return (best[0], best[1], exact_viol)

    def r_score(self, A):
        n = len(A)
        E = sum(self.deltas(A))
        d = self.d
        if n > d + 1 or 2 * E > n * n or n == 0:
            return None
        eps = E / (n * n)
        g = math.sqrt(eps * (1 - eps))
        # exact sign test of n^2(1-2g) - d - 2n
        L = n * n - d - 2 * n
        exact_viol = L > 0 and L * L > 4 * E * (n * n - E)
        return (n * n * (1 - 2 * g) / (d + 2 * n), exact_viol, eps)


def corM_bound(d):
    def allowed(n):
        for rho in range(1, n - 1):
            if n - 1 - rho <= d and rho <= d and n * rho * (n - 2 - rho) > (rho + 1) * (d - rho):
                return False
        return True
    n = 3
    while allowed(n + 1):
        n += 1
    return n


def anneal(P, score, init, rng, secs, T0=2.0):
    p = P.p
    A = list(init)
    cur = score(A)
    if cur is None:
        cur = -1e9
    best = (cur, list(A))
    t_end = time.time() + secs
    it = 0
    while time.time() < t_end:
        it += 1
        T = T0 * max(1e-3, (t_end - time.time()) / secs)
        B = list(A)
        mv = rng.random()
        if mv < 0.4 or len(B) < 3:
            c = rng.randrange(p)
            if c in B:
                continue
            B.append(c)
        elif mv < 0.6:
            B.pop(rng.randrange(len(B)))
        else:
            c = rng.randrange(p)
            if c in B:
                continue
            B[rng.randrange(len(B))] = c
        s = score(B)
        if s is None:
            continue
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            A, cur = B, s
            if cur > best[0]:
                best = (cur, list(A))
    return best, it


def max_clique(P):
    p = P.p
    good = [0] * p
    for a in range(p):
        m = 0
        for b in range(p):
            if a != b and not P.bad[a][b]:
                m |= 1 << b
        good[a] = m
    best = [1]

    def expand(size, cand):
        if cand == 0:
            best[0] = max(best[0], size)
            return
        if size + bin(cand).count("1") <= best[0]:
            return
        while cand:
            if size + bin(cand).count("1") <= best[0]:
                return
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            expand(size + 1, cand & good[v])

    expand(1, good[0])
    return best[0]


def main():
    secs = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
    rng = random.Random(341777)
    ok = True
    out = []
    for p in primes_1mod4(5, 200):
        P = Paley(p)
        w = max_clique(P)
        hp = w * (w - 1) <= P.d
        ok = ok and hp
        out.append({"kind": "clique", "p": p, "omega": w, "omega_omega_minus_1_le_d": hp,
                    "corM_bound": corM_bound(P.d)})
    for p in (61, 101, 149, 197, 257, 293, 353, 401):
        P = Paley(p)
        d = P.d
        # W search: score = max_rho slack excess (neg is safe); multiple restarts
        bestW = None
        for rs in range(3):
            n0 = rng.randrange(int(math.sqrt(d)), int(2 * math.sqrt(p)) + 2)
            init = rng.sample(range(p), n0)
            nmax = int(2 * math.sqrt(p)) + 2
            (s, A), it = anneal(P, lambda B: P.w_score(B)[0] if 1 <= len(B) <= nmax else None,
                                init, rng, secs, T0=0.05)
            ws = P.w_score(A)
            ok = ok and not ws[2]
            if bestW is None or s > bestW[0]:
                bestW = (s, sorted(A), ws[1])
        ok = ok and bestW[0] <= 1
        # M1 search: maximize n with penalty for bad degree > 1
        def m1score(B):
            dl = P.deltas(B)
            pen = sum(max(0, x - 1) for x in dl)
            return len(B) - 3 * pen
        bestM = 0
        for rs in range(3):
            (s, A), it = anneal(P, m1score, [0], rng, secs, T0=1.0)
            if max(P.deltas(A)) <= 1:
                bestM = max(bestM, len(A))
        cb = corM_bound(d)
        ok = ok and bestM <= cb
        # Corollary R search
        bestR = None  # score: n^2 (1 - 2 gamma)/(d + 2n); above 1 refutes Corollary R
        largest_eps05 = 0
        for rs in range(3):
            init = rng.sample(range(p), int(math.sqrt(p)))
            (s, A), it = anneal(P, lambda B: (P.r_score(B) or (None,))[0],
                                init, rng, secs, T0=0.05)
            rs_ = P.r_score(A)
            ok = ok and not rs_[1]
            if bestR is None or s > bestR[0]:
                bestR = (s, len(A), rs_[2])
        # largest n with eps <= 0.05 (penalty search)
        for rs in range(2):
            def epsscore(B):
                n = len(B)
                E = sum(P.deltas(B))
                ex = E - 0.05 * n * n
                return n if ex <= 0 else n - 2 - ex
            (s, A), it = anneal(P, epsscore, [0], rng, secs, T0=1.0)
            n = len(A)
            if sum(P.deltas(A)) <= 0.05 * n * n:
                largest_eps05 = max(largest_eps05, n)
        theta0 = 1 - 2 * math.sqrt(0.05 * 0.95)
        Bcor = (1 + math.sqrt(1 + theta0 * d)) / theta0
        out.append({"kind": "search", "p": p, "W_best_ratio_lhs_over_rhs": round(bestW[0], 4), "W_best_rho": bestW[2],
                    "W_best_set_size": len(bestW[1]),
                    "M1_largest_found": bestM, "corM_bound": cb,
                    "corM_formula": round(math.sqrt(d) + d ** 0.25 + 2, 3),
                    "R_best_ratio": round(bestR[0], 4), "R_best_n": bestR[1], "R_best_eps": round(bestR[2], 4),
                    "eps05_largest_found": largest_eps05, "RNC_bound_eps05": round(Bcor, 3),
                    "sqrt_p": round(math.sqrt(p), 3)})
        print(json.dumps(out[-1], sort_keys=True), flush=True)
    for r in out:
        if r["kind"] == "clique":
            print(json.dumps(r, sort_keys=True))
    print(json.dumps({"kind": "summary", "all_ok": ok}))


if __name__ == "__main__":
    main()
