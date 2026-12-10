#!/usr/bin/env python3
"""R341 audit, line B: exact integer tests of inequality (1) of research/gpt-direction-theorems-341.md.

For A in F_p, |A| = m >= 2, M = m^2 < p, g = M - m, j(u) = M - |A - uA|, and every k >= 0 with 2k < g:
  (1)  sum_u (k+1-j(u))_+ <= (k+1)(p - g + 2k - 1)          (as claimed by the worker)
  (1s) sum_u (k+1-j(u))_+ <= (k+1)(p - g + k - 1)           (auditor's sharpened degree count)
All quantities are integers. For each tested set we record the minimum slack over k of both bounds.
Families: exhaustive over sets containing {0,1} (affine normal form) for small (p, m); random sets;
arithmetic and geometric progressions; cosets and unions of cosets of multiplicative subgroups;
hill-climbing that maximises LHS - RHS(1s) (and LHS/RHS) over m-sets.
Output: one JSON line per family and prime, then a summary line.
"""
import itertools
import json
import sys

import numpy as np

RNG = np.random.default_rng(341)


def primes_upto(n):
    s = np.ones(n + 1, bool)
    s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]


def jvec_batch(p, sets):
    """sets: int array (b, m). Returns j(u) for all u in F_p, shape (b, p)."""
    sets = np.asarray(sets, dtype=np.int64)
    b, m = sets.shape
    U = np.arange(p, dtype=np.int64)
    V = (sets[:, None, :, None] - U[None, :, None, None] * sets[:, None, None, :]) % p
    V = V.reshape(b, p, m * m)
    V.sort(axis=2)
    distinct = 1 + np.count_nonzero(np.diff(V, axis=2), axis=2)
    return m * m - distinct


def slacks(p, m, J):
    """J: (b, p) j-values. Returns arrays of min slack over admissible k for (1) and (1s),
    plus argmin k, and the max ratio LHS/RHS over k."""
    M = m * m
    g = M - m
    kmax = (g - 1) // 2
    ks = np.arange(kmax + 1)
    # LHS_k = sum_{t <= k} cnt[t] (k+1-t)
    b = J.shape[0]
    cnt = np.zeros((b, kmax + 1), dtype=np.int64)
    for t in range(kmax + 1):
        cnt[:, t] = np.count_nonzero(J == t, axis=1)
    c0 = np.cumsum(cnt, axis=1)
    c1 = np.cumsum(cnt * ks[None, :], axis=1)
    lhs = (ks[None, :] + 1) * c0 - c1
    rhs1 = (ks + 1) * (p - g + 2 * ks - 1)
    rhs2 = (ks + 1) * (p - g + ks - 1)
    s1 = rhs1[None, :] - lhs
    s2 = rhs2[None, :] - lhs
    ratio = lhs / rhs2[None, :]
    return s1.min(axis=1), s2.min(axis=1), s2.argmin(axis=1), ratio.max(axis=1)


def record(stats, key, p, m, s1, s2, kk, rat, sets):
    i = int(np.argmin(s2))
    cur = stats.get(key)
    entry = dict(p=p, m=m, min_slack_claimed=int(s1.min()), min_slack_sharp=int(s2.min()),
                 k_at_min=int(kk[i]), max_ratio_sharp=float(rat.max()),
                 viol_claimed=int(np.count_nonzero(s1 < 0)), viol_sharp=int(np.count_nonzero(s2 < 0)),
                 nsets=int(len(s1)), worst_set=[int(x) for x in sets[i]])
    if cur is None:
        stats[key] = entry
    else:
        cur["nsets"] += entry["nsets"]
        cur["viol_claimed"] += entry["viol_claimed"]
        cur["viol_sharp"] += entry["viol_sharp"]
        cur["min_slack_claimed"] = min(cur["min_slack_claimed"], entry["min_slack_claimed"])
        cur["max_ratio_sharp"] = max(cur["max_ratio_sharp"], entry["max_ratio_sharp"])
        if entry["min_slack_sharp"] < cur["min_slack_sharp"]:
            for f in ("min_slack_sharp", "k_at_min", "worst_set"):
                cur[f] = entry[f]


def run_sets(p, m, sets, stats, key, batch=None):
    sets = np.asarray(sets, dtype=np.int64)
    if batch is None:
        batch = max(1, 4_000_000 // (p * m * m))
    for s in range(0, len(sets), batch):
        chunk = sets[s:s + batch]
        J = jvec_batch(p, chunk)
        s1, s2, kk, rat = slacks(p, m, J)
        record(stats, key, p, m, s1, s2, kk, rat, chunk)


def exhaustive(p, m, stats):
    rest = range(2, p)
    combos = np.array([(0, 1) + c for c in itertools.combinations(rest, m - 2)], dtype=np.int64)
    run_sets(p, m, combos, stats, ("exhaustive", p, m))


def structured(p, m):
    out = []
    out.append(list(range(m)))  # AP
    out.append([(3 * i + 1) % p for i in range(m)])
    # GP with generator
    gens = [x for x in range(2, p) if pow(x, (p - 1) // 2, p) != 1]
    # primitive root
    def is_prim(x):
        n = p - 1
        f, d = set(), 2
        while d * d <= n:
            while n % d == 0:
                f.add(d)
                n //= d
            d += 1
        if n > 1:
            f.add(n)
        return all(pow(x, (p - 1) // q, p) != 1 for q in f)
    gpr = next(x for x in range(2, p) if is_prim(x))
    out.append([pow(gpr, i, p) for i in range(m)])
    out.append([pow(2, i, p) for i in range(m)] if len({pow(2, i, p) for i in range(m)}) == m else list(range(1, m + 1)))
    # subgroup cosets / unions of cosets
    for d in range(2, p):
        if (p - 1) % d == 0:
            h = pow(gpr, (p - 1) // d, p)
            H = sorted({pow(h, i, p) for i in range(d)})
            if d == m:
                out.append(H)
                out.append(sorted({(gpr * x) % p for x in H}))
            if d < m and m % d == 0:
                cos = []
                for t in range(m // d):
                    cos += [(pow(gpr, t, p) * x) % p for x in H]
                if len(set(cos)) == m:
                    out.append(cos)
            if d > m:
                out.append(H[:m])
            if d < m and m % d != 0 and d >= 2:
                cos = list(H) + [0]
                t = 1
                while len(set(cos)) < m and t < (p - 1) // d:
                    for x in H:
                        if len(set(cos)) < m:
                            cos.append((pow(gpr, t, p) * x) % p)
                    t += 1
                if len(set(cos)) == m:
                    out.append(sorted(set(cos)))
    # set of squares / interval of squares
    Q = sorted({(x * x) % p for x in range(1, p)})
    out.append(Q[:m])
    out.append(sorted({(x * x) % p for x in range(m)}) if len({(x * x) % p for x in range(m)}) == m else list(range(m)))
    # 2D-progression {i + t j}
    a = int(np.ceil(np.sqrt(m)))
    gp = sorted({(i + 7 * j) % p for i in range(a) for j in range(a)})[:m]
    if len(gp) == m:
        out.append(gp)
    return [s for s in out if len(set(s)) == m]


def hill_climb(p, m, iters, restarts, stats, key):
    M = m * m
    g = M - m
    kmax = (g - 1) // 2
    ks = np.arange(kmax + 1)
    rhs2 = (ks + 1) * (p - g + ks - 1)

    def score(sets):
        J = jvec_batch(p, sets)
        s1, s2, kk, rat = slacks(p, m, J)
        return s2, rat, (s1, s2, kk, rat)

    best_overall = []
    for r in range(restarts):
        A = RNG.choice(p, m, replace=False)
        s2, rat, _ = score(A[None, :])
        cur = (-s2[0], rat[0])
        for it in range(iters):
            # propose a batch of single-point swaps
            cand = []
            outside = np.setdiff1d(np.arange(p), A)
            for _ in range(32):
                B = A.copy()
                B[RNG.integers(m)] = RNG.choice(outside)
                cand.append(B)
            cand = np.array(cand)
            s2c, ratc, full = score(cand)
            obj = np.stack([-s2c, ratc], 1)
            i = int(np.lexsort((ratc, -s2c))[-1])
            if (-s2c[i], ratc[i]) >= cur:
                A = cand[i]
                cur = (-s2c[i], ratc[i])
        J = jvec_batch(p, A[None, :])
        s1, s2, kk, rat = slacks(p, m, J)
        record(stats, key, p, m, s1, s2, kk, rat, A[None, :])


def main():
    stats = {}
    out = open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout
    # exhaustive (affine normal form 0,1 in A; j is affine invariant)
    for p, mlist in [(5, [2]), (7, [2]), (11, [2, 3]), (13, [2, 3]), (17, [2, 3, 4]), (19, [2, 3, 4]),
                     (23, [3, 4]), (29, [3, 4, 5]), (31, [4, 5]), (37, [4, 5, 6]), (41, [5, 6]),
                     (43, [5, 6]), (47, [5, 6]), (53, [5, 6]), (59, [6]), (61, [6])]:
        for m in mlist:
            if m * m < p:
                exhaustive(p, m, stats)
    for k_, v in list(stats.items()):
        out.write(json.dumps(dict(family=k_[0], **v)) + "\n")
    out.flush()
    stats_ex = dict(stats)
    stats = {}
    plist = [pp for pp in primes_upto(400) if pp >= 11]
    for p in plist:
        mmax = int(np.floor(np.sqrt(p - 1)))
        while mmax * mmax >= p:
            mmax -= 1
        mvals = sorted({2, 3, max(2, mmax // 2), max(2, mmax - 1), mmax, max(2, int(0.99 * np.sqrt(p)))})
        for m in mvals:
            if m * m >= p:
                continue
            sets = RNG.random((400, p)).argsort(axis=1)[:, :m]
            run_sets(p, m, sets, stats, ("random", p, m))
            st = structured(p, m)
            if st:
                run_sets(p, m, st, stats, ("structured", p, m))
        m = mmax
        hill_climb(p, m, iters=60 if p < 200 else 30, restarts=3, stats=stats, key=("hillclimb", p, m))
        if p > 50:
            m2 = max(2, int(0.99 * np.sqrt(p)))
            if m2 != m:
                hill_climb(p, m2, iters=30, restarts=2, stats=stats, key=("hillclimb", p, m2))
        for k_, v in list(stats.items()):
            if k_[1] == p:
                out.write(json.dumps(dict(family=k_[0], **v)) + "\n")
        out.flush()
    allst = list(stats_ex.values()) + list(stats.values())
    summ = dict(summary=True, families=len(allst), total_sets=sum(v["nsets"] for v in allst),
                total_viol_claimed=sum(v["viol_claimed"] for v in allst),
                total_viol_sharp=sum(v["viol_sharp"] for v in allst),
                min_slack_sharp=min(v["min_slack_sharp"] for v in allst),
                max_ratio_sharp=max(v["max_ratio_sharp"] for v in allst),
                tight_cases_sharp=[(v["p"], v["m"], v["k_at_min"])
                                   for v in allst if v["min_slack_sharp"] == 0][:40])
    out.write(json.dumps(summ) + "\n")
    out.close()


if __name__ == "__main__":
    main()
