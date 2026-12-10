"""R341 audit, line A (second auditor): adversarial searches against Theorem W,
Corollary M and Corollary R of research/claude-weighted-stepanov-341.md, and
exact clique numbers of Paley graphs.

Every claimed violation test is exact integer arithmetic (numpy int64 on
values far below 2^62, or Python ints). Floats are used only to steer the
seeded simulated annealing. A found violation would be a counterexample; no
violation is finite evidence only.

Parts
  clique : exact omega(P_p) for primes p = 1 mod 4, 5 <= p <= PMAX_CLIQUE, by
           bitset branch and bound with the edge {0,1} fixed (the affine maps
           x -> a x + b, a a nonzero square, act transitively on edges).
           Checks omega (omega - 1) <= d (Theorem W at rho = 0) and records
           the slack of (W) for every rho on the clique and on the clique plus
           its best single extra point.
  W      : maximize max_rho LHS_rho / RHS_rho of (W) over sets of size <= 2 sqrt(p) + 4.
  M      : maximize |A| subject to bad degree <= 1 (penalty), compare with the
           largest n allowed by the family inequality of Corollary M.
  R      : maximize n^2 (1 - 2 gamma) / (d + 2 n) (Corollary R; a value above 1
           with the exact test refutes it).
  E05    : largest n with E(A) <= 0.05 n^2, against the Corollary RNC bound.
Usage: paley-341-audit-stepanov-search.py SECONDS_PER_RUN [p ...]
"""
import json
import math
import random
import sys
import time

import numpy as np

PMAX_CLIQUE = 400


def is_prime(m):
    return m > 1 and all(m % q for q in range(2, math.isqrt(m) + 1))


class Paley:
    def __init__(self, p):
        self.p = p
        self.d = (p - 1) // 2
        Q = np.zeros(p, dtype=bool)
        for x in range(1, p):
            Q[(x * x) % p] = True
        idx = (np.arange(p)[:, None] - np.arange(p)[None, :]) % p
        self.bad = (~Q[idx]).astype(np.int64)
        np.fill_diagonal(self.bad, 0)


def w_eval(dl, d):
    """Exact (W) on a delta profile. Returns (max ratio, rho at max, exact_violation, min slack)."""
    n = len(dl)
    best = (-1.0, None)
    viol = False
    minslack = None
    dl = np.asarray(dl, dtype=np.int64)
    for rho in range(0, n):
        kappa = n - 1 - rho
        if kappa > d or rho > d:
            continue
        r = np.maximum(0, rho + 1 - dl)
        lhs = int((r * np.maximum(0, kappa - rho - 1 + r)).sum())
        rhs = (rho + 1) * (d - rho)
        if lhs > rhs:
            viol = True
        sl = rhs - lhs
        if minslack is None or sl < minslack:
            minslack = sl
        if rhs > 0 and lhs / rhs > best[0]:
            best = (lhs / rhs, rho)
    return best[0], best[1], viol, minslack


def r_eval(n, E, d):
    """Corollary R: returns (ratio, exact_violation) or None if outside hypotheses."""
    if n == 0 or n > d + 1 or 2 * E > n * n:
        return None
    eps = E / (n * n)
    g = math.sqrt(eps * (1 - eps))
    L = n * n - d - 2 * n
    viol = L > 0 and L * L > 4 * E * (n * n - E)
    return n * n * (1 - 2 * g) / (d + 2 * n), viol


def corM_bound(d):
    def allowed(n):
        for rho in range(1, n - 1):
            if n - 1 - rho <= d and n * rho * (n - 2 - rho) > (rho + 1) * (d - rho):
                return False
        return True
    n = 3
    while allowed(n + 1):
        n += 1
    return n


class State:
    def __init__(self, P, A):
        self.P = P
        self.inA = np.zeros(P.p, dtype=bool)
        self.deg = np.zeros(P.p, dtype=np.int64)  # bad neighbours in A of every x
        for a in A:
            self.add(a)

    def add(self, c):
        self.inA[c] = True
        self.deg += self.P.bad[:, c]

    def remove(self, c):
        self.inA[c] = False
        self.deg -= self.P.bad[:, c]

    def members(self):
        return np.nonzero(self.inA)[0]

    def profile(self):
        return self.deg[self.inA]


def greedy_clique(P, rng):
    order = list(range(P.p))
    rng.shuffle(order)
    A = []
    for x in order:
        if all(P.bad[x, a] == 0 for a in A):
            A.append(x)
    return A


def anneal(P, score, init, rng, secs, T0, nmax):
    st = State(P, init)
    cur = score(st)
    best = (cur, sorted(int(x) for x in st.members()))
    t0 = time.time()
    it = 0
    p = P.p
    while True:
        it += 1
        if it % 64 == 0 and time.time() - t0 > secs:
            break
        T = T0 * max(1e-3, 1 - (time.time() - t0) / secs)
        n = int(st.inA.sum())
        mv = rng.random()
        if (mv < 0.35 and n < nmax) or n < 2:
            c = rng.randrange(p)
            if st.inA[c]:
                continue
            st.add(c)
            undo = ("rm", c)
        elif mv < 0.55:
            mem = st.members()
            c = int(mem[rng.randrange(len(mem))])
            st.remove(c)
            undo = ("add", c)
        else:
            mem = st.members()
            c = int(mem[rng.randrange(len(mem))])
            # bias the incoming point toward few bad neighbours
            cand = np.nonzero((~st.inA) & (st.deg <= np.min(st.deg[~st.inA]) + 2))[0]
            e = int(cand[rng.randrange(len(cand))]) if rng.random() < 0.7 else rng.randrange(p)
            if st.inA[e]:
                continue
            st.remove(c)
            st.add(e)
            undo = ("swap", c, e)
        s = score(st)
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            cur = s
            if cur > best[0]:
                best = (cur, sorted(int(x) for x in st.members()))
        else:
            if undo[0] == "rm":
                st.remove(undo[1])
            elif undo[0] == "add":
                st.add(undo[1])
            else:
                st.remove(undo[2])
                st.add(undo[1])
    return best, it


def max_clique(P):
    p = P.p
    good = [0] * p
    for a in range(p):
        m = 0
        for b in range(p):
            if a != b and P.bad[a, b] == 0:
                m |= 1 << b
        good[a] = m
    best = [2, [0, 1]]

    def expand(cl, cand):
        if cand == 0:
            if len(cl) > best[0]:
                best[0] = len(cl)
                best[1] = list(cl)
            return
        while cand:
            if len(cl) + bin(cand).count("1") <= best[0]:
                return
            v = cand.bit_length() - 1
            cand &= ~(1 << v)
            expand(cl + [v], cand & good[v])

    expand([0, 1], good[0] & good[1])
    return best[0], sorted(best[1])


def profile_of(P, A):
    A = list(A)
    return [int(sum(P.bad[b, a] for a in A)) for b in A]


def main():
    secs = float(sys.argv[1])
    plist = [int(a) for a in sys.argv[2:]]
    rng = random.Random(3410341)
    ok = True
    if not plist:
        # clique part
        for p in range(5, PMAX_CLIQUE + 1):
            if p % 4 != 1 or not is_prime(p):
                continue
            P = Paley(p)
            w, C = max_clique(P)
            d = P.d
            prof = profile_of(P, C)
            wr = w_eval(prof, d)
            # best extra point: fewest bad neighbours in C
            st = State(P, C)
            out_deg = st.deg.copy()
            out_deg[st.inA] = 10 ** 9
            x = int(np.argmin(out_deg))
            prof2 = profile_of(P, C + [x])
            wr2 = w_eval(prof2, d)
            E2 = sum(prof2)
            rr2 = r_eval(len(prof2), E2, d)
            hp_ok = w * (w - 1) <= d
            ok = ok and hp_ok and not wr[2] and not wr2[2] and not (rr2 and rr2[1])
            print(json.dumps({"kind": "clique", "p": p, "d": d, "omega": w, "clique": C,
                              "omega_omega_minus_1_le_d": hp_ok, "slack_rho0": d - w * (w - 1),
                              "W_min_slack_clique": wr[3],
                              "plus_one_bad_edges": int(prof2[-1]), "W_min_slack_plus_one": wr2[3],
                              "R_ratio_plus_one": round(rr2[0], 4) if rr2 else None,
                              "corM_bound": corM_bound(d)}, sort_keys=True), flush=True)
        print(json.dumps({"kind": "summary_clique", "all_ok": ok}), flush=True)
        return
    for p in plist:
        P = Paley(p)
        d = P.d
        nmax = int(2 * math.sqrt(p)) + 4
        rec = {"kind": "search", "p": p, "d": d, "sqrt_p": round(math.sqrt(p), 3), "secs": secs}

        # W
        def wscore(st):
            n = int(st.inA.sum())
            if n < 1 or n > nmax:
                return -1.0
            return w_eval(st.profile(), d)[0]
        bestW = None
        for rs in range(2):
            init = greedy_clique(P, rng) + rng.sample(range(p), 3)
            init = list(dict.fromkeys(init))
            (s, A), it = anneal(P, wscore, init, rng, secs, 0.03, nmax)
            ev = w_eval(profile_of(P, A), d)
            ok = ok and not ev[2]
            if bestW is None or ev[0] > bestW[0]:
                bestW = (ev[0], ev[1], len(A), ev[3], A, it)
        rec.update({"W_best_ratio": round(bestW[0], 5), "W_best_rho": bestW[1], "W_best_n": bestW[2],
                    "W_best_min_slack": bestW[3], "W_best_set": bestW[4], "W_iters": bestW[5]})

        # M
        def mscore(st):
            prof = st.profile()
            if len(prof) == 0:
                return 0.0
            return len(prof) - 2.0 * int(np.maximum(0, prof - 1).sum())
        bestM = (0, None)
        for rs in range(2):
            init = greedy_clique(P, rng)
            (s, A), it = anneal(P, mscore, init, rng, secs, 0.6, nmax)
            prof = profile_of(P, A)
            # repair: drop points of bad degree >= 2 greedily (exact)
            A = list(A)
            while prof and max(prof) > 1:
                A.pop(int(np.argmax(prof)))
                prof = profile_of(P, A)
            if len(A) > bestM[0]:
                bestM = (len(A), sorted(A))
        cb = corM_bound(d)
        ok = ok and bestM[0] <= cb
        rec.update({"M_largest_found": bestM[0], "M_set": bestM[1], "corM_family_bound": cb,
                    "corM_closed_form": round(math.sqrt(d) + d ** 0.25 + 2, 3)})

        # R
        def rscore(st):
            prof = st.profile()
            r = r_eval(len(prof), int(prof.sum()), d)
            return -1.0 if r is None else r[0]
        bestR = None
        for rs in range(2):
            init = greedy_clique(P, rng) + rng.sample(range(p), int(math.sqrt(p) / 2))
            init = list(dict.fromkeys(init))
            (s, A), it = anneal(P, rscore, init, rng, secs, 0.03, nmax)
            prof = profile_of(P, A)
            rr = r_eval(len(A), sum(prof), d)
            ok = ok and not rr[1]
            if bestR is None or rr[0] > bestR[0]:
                bestR = (rr[0], len(A), sum(prof) / len(A) ** 2, sorted(A))
        rec.update({"R_best_ratio": round(bestR[0], 5), "R_best_n": bestR[1],
                    "R_best_eps": round(bestR[2], 4), "R_best_set": bestR[3]})

        # E05
        def escore(st):
            prof = st.profile()
            n = len(prof)
            ex = int(prof.sum()) - 0.05 * n * n
            return n if ex <= 0 else n - 0.5 - 0.3 * ex
        bestE = 0
        for rs in range(2):
            init = greedy_clique(P, rng)
            (s, A), it = anneal(P, escore, init, rng, secs, 0.6, nmax)
            prof = profile_of(P, A)
            # exact repair: drop worst points until 20 E <= n^2
            A = list(A)
            while A and 20 * sum(prof) > len(A) ** 2:
                A.pop(int(np.argmax(prof)))
                prof = profile_of(P, A)
            bestE = max(bestE, len(A))
        theta0 = 1 - 2 * math.sqrt(0.05 * 0.95)
        Bcor = (1 + math.sqrt(1 + theta0 * d)) / theta0
        ok = ok and bestE <= Bcor
        rec.update({"E05_largest_found": bestE, "RNC_bound_eps05": round(Bcor, 3)})
        print(json.dumps(rec, sort_keys=True), flush=True)
    print(json.dumps({"kind": "summary_search", "primes": plist, "all_ok": ok}), flush=True)


if __name__ == "__main__":
    main()
