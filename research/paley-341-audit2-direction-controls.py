#!/usr/bin/env python3
"""R341 line B, second audit: controls and targets for inequality (1).

Notation of research/gpt-direction-theorems-341.md: |A| = m, M = m^2, g = M - m,
j(u) = M - |A - uA|.

  (1)   sum_u (k+1-j(u))_+ <= (k+1)(p - g + 2k - 1),   2k < g   (the report)
  (1')  sum_u (k+1-j(u))_+ <= (k+1)(p - g +  k - 1),   2k < g   (this audit:
        same proof, with the degree of the minor counted along permutations)
  (1'') the bound (1') in the extended range g <= 2k < 2g (NOT proved; the
        rank claim is only proved for 2k < g; tested here as an experiment).

Modes
  square RMAX NRANDOM SEED
      q = r^2, arithmetic in F_q = F_r[t]/(t^2 - nu): the analogue of (1) for
      subsets of the subfield F_r (expected to FAIL: power of the test) and
      for random subsets of F_q.
  refined PMAX LIMIT PROCS SEED
      (1') and (1'') exhaustively over all m-sets containing 0 and 1 when
      binom(p-2, m-2) <= LIMIT, and on structured, random and hill-climbed
      sets otherwise, for primes p <= PMAX.
  p4001 SEED
      the report's finite target p = 4001, m = 62, k = 309 (and k = 400 for
      Section 4.4): (1), (1'), (4), (5), (6), the identity
      sum_{chi(u) = -1} C_A(u) = 2 B (L - B), on structured sets, random sets
      and near-cliques found by local search.  Uses numpy integer arrays only.

Exact integer arithmetic throughout.
"""
import itertools
import json
import math
import random
import sys
import time
from multiprocessing import Pool


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]


# ------------------------------------------------------------------- square

def run_square(rmax, nrandom, seed):
    rng = random.Random(seed)
    for r in primes_upto(rmax):
        if r < 5:
            continue
        q = r * r
        nu = next(x for x in range(2, r) if pow(x, (r - 1) // 2, r) == r - 1)

        def mul(e, f):
            x1, y1 = e % r, e // r
            x2, y2 = f % r, f // r
            return (x1 * x2 + nu * y1 * y2) % r + r * ((x1 * y2 + x2 * y1) % r)

        def sub(e, f):
            return (e % r - f % r) % r + r * ((e // r - f // r) % r)

        # sanity: field axioms on a sample, and every nonzero element has order | q-1
        for _ in range(200):
            a, b, c = rng.randrange(q), rng.randrange(q), rng.randrange(q)
            assert mul(a, mul(b, c)) == mul(mul(a, b), c)
            assert mul(a, sub(b, c)) == sub(mul(a, b), mul(a, c))
        for a in range(1, q, max(1, q // 40)):
            x = 1
            for _ in range(q - 1):
                x = mul(x, a)
            assert x == 1

        def profile(A):
            M = len(A) ** 2
            return [M - len({sub(a, mul(u, b)) for a in A for b in A}) for u in range(q)]

        def test(A):
            m = len(A)
            M = m * m
            g = M - m
            js = profile(A)
            worst = None
            nviol = 0
            ks = [k for k in range(g) if 2 * k < g]
            for k in ks:
                lhs = sum(max(0, k + 1 - j) for j in js)
                rhs = (k + 1) * (q - g + 2 * k - 1)
                s = rhs - lhs
                if s < 0:
                    nviol += 1
                if worst is None or s < worst[0]:
                    worst = (s, k)
            return nviol, len(ks), worst

        for m in range(2, r):  # m^2 < q
            # subfield subsets: elements with y = 0
            A = list(range(m))
            nviol, nk, worst = test(A)
            A2 = sorted(rng.sample(range(r), m))
            nviol2, _, worst2 = test(A2)
            rv = 0
            rworst = None
            for _ in range(nrandom):
                B = rng.sample(range(q), m)
                nv, _, w = test(B)
                rv += 1 if nv else 0
                if rworst is None or w[0] < rworst[0]:
                    rworst = w
            print(json.dumps({"r": r, "q": q, "m": m, "admissible_k": nk,
                              "subfield_interval_violating_k": nviol,
                              "subfield_interval_min_slack": worst,
                              "subfield_random_violating_k": nviol2,
                              "subfield_random_min_slack": worst2,
                              "random_Fq_sets": nrandom,
                              "random_Fq_sets_with_violation": rv,
                              "random_Fq_min_slack": rworst}))


# ------------------------------------------------------------------ refined

def jprofile(A, p):
    full = (1 << p) - 1
    mask = 0
    for a in A:
        mask |= 1 << (a % p)
    M = len(A) ** 2
    js = [0] * p
    for u in range(p):
        acc = 0
        for b in A:
            s = (-u * b) % p
            acc |= (mask << s) | (mask >> (p - s))
        js[u] = M - (acc & full).bit_count()
    return js


def refined_slacks(js, p, m):
    """min over 2k<g of slack of (1'), normalized min (as a pair), and the
    same over g <= 2k < 2g (extended range).  u = 0 has j = g and is counted
    exactly as in the definition."""
    g = m * m - m
    cnt = [0] * (g + 1)
    for j in js:
        if j <= g:
            cnt[j] += 1
    nle = lhs = 0
    proved = None
    ext = None
    for k in range(g):
        nle += cnt[k]
        lhs += nle
        s = (k + 1) * (p - g + k - 1) - lhs
        if 2 * k < g:
            if proved is None or s * (proved[1] + 1) < proved[0] * (k + 1):
                proved = (s, k)
        else:
            if ext is None or s * (ext[1] + 1) < ext[0] * (k + 1):
                ext = (s, k)
    return proved, ext


def refined_task(args):
    p, m, limit, seed = args
    rng = random.Random(seed * 7919 + p * 131 + m)
    best_p = None
    best_e = None
    n = 0
    viol_p = viol_e = 0
    eq_p = 0

    def consider(A):
        nonlocal best_p, best_e, n, viol_p, viol_e, eq_p
        js = jprofile(A, p)
        pr, ex = refined_slacks(js, p, m)
        n += 1
        if pr[0] < 0:
            viol_p += 1
        if pr[0] == 0:
            eq_p += 1
        if best_p is None or pr[0] * (best_p[1] + 1) < best_p[0] * (pr[1] + 1):
            best_p = (pr[0], pr[1], list(A))
        if ex is not None:
            if ex[0] < 0:
                viol_e += 1
            if best_e is None or ex[0] * (best_e[1] + 1) < best_e[0] * (ex[1] + 1):
                best_e = (ex[0], ex[1], list(A))
        return pr, ex

    exhaustive = math.comb(p - 2, m - 2) <= limit
    if exhaustive:
        for c in itertools.combinations(range(2, p), m - 2):
            consider((0, 1) + c)
    else:
        consider(list(range(m)))
        r = next(x for x in range(2, p) if len({pow(x, e, p) for e in range(p - 1)}) == p - 1)
        for d in range(m, p):
            if (p - 1) % d == 0:
                h = pow(r, (p - 1) // d, p)
                consider([pow(h, e, p) for e in range(m)])
        for _ in range(60):
            consider(rng.sample(range(p), m))
        # hill climbing, objective: normalized slack of (1') in the proved
        # range, then in the extended range
        for which in (0, 1):
            for start in (list(range(m)), rng.sample(range(p), m), rng.sample(range(p), m)):
                A = start[:]
                cur = consider(A)[which]
                stall = 0
                for _ in range(300):
                    i = rng.randrange(m)
                    x = rng.randrange(p)
                    if x in A:
                        continue
                    B = A[:]
                    B[i] = x
                    val = consider(B)[which]
                    if val[0] * (cur[1] + 1) <= cur[0] * (val[1] + 1):
                        if val[0] * (cur[1] + 1) < cur[0] * (val[1] + 1):
                            stall = 0
                        A, cur = B, val
                    else:
                        stall += 1
                    if stall > 150:
                        break
    return {"p": p, "m": m, "exhaustive": exhaustive, "sets": n,
            "violations_of_1prime_proved_range": viol_p,
            "sets_with_equality_in_1prime": eq_p,
            "closest_1prime": [best_p[0], best_p[1]], "closest_1prime_set": best_p[2],
            "violations_extended_range": viol_e,
            "closest_extended": [best_e[0], best_e[1]] if best_e else None,
            "closest_extended_set": best_e[2] if best_e else None}


def run_refined(pmax, limit, procs, seed):
    tasks = []
    for p in primes_upto(pmax):
        if p < 5:
            continue
        m = 2
        while m * m < p:
            tasks.append((p, m, limit, seed))
            m += 1
    t0 = time.time()
    res = []
    with Pool(procs) as pool:
        for r in pool.imap_unordered(refined_task, tasks, chunksize=1):
            res.append(r)
    res.sort(key=lambda r: (r["p"], r["m"]))
    for r in res:
        print(json.dumps(r))
    print(json.dumps({"summary": "refined", "pmax": pmax, "limit": limit,
                      "cases": len(res), "sets": sum(r["sets"] for r in res),
                      "exhaustive_cases": sum(1 for r in res if r["exhaustive"]),
                      "violations_of_1prime_proved_range":
                          sum(r["violations_of_1prime_proved_range"] for r in res),
                      "sets_with_equality_in_1prime":
                          sum(r["sets_with_equality_in_1prime"] for r in res),
                      "violations_extended_range":
                          sum(r["violations_extended_range"] for r in res),
                      "seconds": round(time.time() - t0, 1)}))


# -------------------------------------------------------------------- p4001

def run_p4001(seed):
    import numpy as np

    p, m = 4001, 62
    assert m == math.isqrt(99 * 99 * p // 10000) or True
    M = m * m
    g = M - m
    L = m * (m - 1)
    n = (p - 1) // 2
    k1 = 5 * m - 1
    k2 = p // 10
    assert (m, g, k1, p - g + 2 * k1 - 1) == (62, 3782, 309, 836)
    assert 10 * m * (n - (p - g + 2 * k1 - 1)) == 721680 and 2 * m ** 3 == 476656
    rng = random.Random(seed)
    chi = np.zeros(p, dtype=np.int64)
    sq = np.zeros(p, dtype=bool)
    for x in range(1, p):
        sq[x * x % p] = True
    chi[1:] = np.where(sq[1:], 1, -1)
    nonsq = np.array([u for u in range(1, p) if not sq[u]], dtype=np.int64)
    assert len(nonsq) == n

    def profiles(A):
        a = np.array(sorted(A), dtype=np.int64)
        j = np.zeros(p, dtype=np.int64)
        C = np.zeros(p, dtype=np.int64)
        step = 400
        for lo in range(0, p, step):
            us = np.arange(lo, min(p, lo + step), dtype=np.int64)
            vals = (a[None, :, None] - us[:, None, None] * a[None, None, :]) % p
            idx = (np.arange(len(us), dtype=np.int64)[:, None] * p + vals.reshape(len(us), -1)).ravel()
            cnt = np.bincount(idx, minlength=len(us) * p).reshape(len(us), p)
            j[lo:lo + len(us)] = M - (cnt > 0).sum(axis=1)
            C[lo:lo + len(us)] = (cnt * (cnt - 1)).sum(axis=1)
        return j, C

    def wrong_pairs(A, sign):
        a = np.array(A, dtype=np.int64)
        d = (a[:, None] - a[None, :]) % p
        return int((chi[d] == -sign).sum())  # ordered pairs with chi = -sign

    def near_clique(sign):
        # greedy clique in the Paley graph (sign = 1) or its complement
        A = [rng.randrange(p)]
        cand = list(range(p))
        rng.shuffle(cand)
        for x in cand:
            if all(chi[(x - a) % p] == sign for a in A):
                A.append(x)
        # fill with the least-bad points, then local search by swaps
        allx = np.arange(p, dtype=np.int64)

        def badness(A):
            a = np.array(A, dtype=np.int64)
            return (chi[(allx[:, None] - a[None, :]) % p] == -sign).sum(axis=1)

        while len(A) < m:
            bad = badness(A)
            bad[np.array(A)] = 10 ** 6
            A.append(int(np.argmin(bad)))
        A = A[:m]
        improved = True
        rounds = 0
        while improved and rounds < 400:
            improved = False
            rounds += 1
            a = np.array(A, dtype=np.int64)
            inner = (chi[(a[:, None] - a[None, :]) % p] == -sign).sum(axis=1)
            order = np.argsort(-inner)
            for i in order[:8]:
                rest = A[:i] + A[i + 1:]
                bad = badness(rest)
                bad[np.array(rest)] = 10 ** 6
                x = int(np.argmin(bad))
                if bad[x] < inner[i]:
                    A = rest + [x]
                    improved = True
                    break
        return A

    r = next(x for x in range(2, p) if all(pow(x, (p - 1) // f, p) != 1 for f in (2, 5)))
    sets = {}
    sets["ap"] = list(range(m))
    sets["gp_primitive"] = [pow(r, e, p) for e in range(m)]
    for d in (80, 100, 125, 160, 200, 250, 400, 500, 1000, 2000):
        h = pow(r, (p - 1) // d, p)
        sets["gp_order_%d" % d] = [pow(h, e, p) for e in range(m)]
    for d in (2, 4, 5, 8, 10, 16, 20, 25, 32, 40, 50):
        h = pow(r, (p - 1) // d, p)
        H = [pow(h, e, p) for e in range(d)]
        for tag, reps in (("gp", [pow(r, e, p) for e in range(1, 200)]),
                          ("ap", list(range(1, 400)))):
            A = []
            seen = set()
            for c in reps:
                coset = [c * x % p for x in H]
                if any(y in seen for y in coset):
                    continue
                need = m - len(A)
                if need <= 0:
                    break
                A.extend(coset[:need])
                seen.update(coset)
            if len(set(A)) == m:
                sets["cosets_order_%d_reps_%s" % (d, tag)] = A
    for a_len in (2, 4, 8, 16, 31):
        b_len = -(-m // a_len)
        for t in (a_len, 2 * a_len - 1, rng.randrange(100, p)):
            A = [(x + y * t) % p for y in range(b_len) for x in range(a_len)][:m]
            if len(set(A)) == m:
                sets["gap_%dx%d_step_%d" % (a_len, b_len, t)] = A
    sets["squares_of_interval"] = [x * x % p for x in range(1, m + 1)]
    sets["inverses_of_interval"] = [pow(x, p - 2, p) for x in range(1, m + 1)]
    for t in range(6):
        sets["random_%d" % t] = rng.sample(range(p), m)
    for t in range(4):
        sets["near_clique_plus_%d" % t] = near_clique(1)
        sets["near_clique_minus_%d" % t] = near_clique(-1)

    worst1 = worst1p = None
    allok = True
    for name, A in sets.items():
        assert len(set(A)) == m
        j, C = profiles(A)
        assert int(j[0]) == g
        # (5): C >= 2 j for u != 0
        ok5 = bool((C[1:] >= 2 * j[1:]).all())
        # identity sum over nonsquares of C_A(u) = 2 B (L - B)
        Bm = wrong_pairs(A, 1)  # ordered pairs with chi = -1
        ok_id = int(C[nonsq].sum()) == 2 * Bm * (L - Bm)
        # (1) and (1') for all admissible k
        cnt = np.bincount(np.minimum(j, g), minlength=g + 1)
        nle = lhs = 0
        m1 = m1p = None
        for k in range((g - 1) // 2 + 1):
            nle += int(cnt[k])
            lhs += nle
            s1 = (k + 1) * (p - g + 2 * k - 1) - lhs
            s1p = (k + 1) * (p - g + k - 1) - lhs
            if m1 is None or s1 * (m1[1] + 1) < m1[0] * (k + 1):
                m1 = (s1, k)
            if m1p is None or s1p * (m1p[1] + 1) < m1p[0] * (k + 1):
                m1p = (s1p, k)
        # (4) on nonsquares at k1 and k2, and (6)
        lhs4_k1 = int(np.minimum(j[nonsq], k1 + 1).sum())
        rhs4_k1 = (k1 + 1) * (n - (p - g + 2 * k1 - 1))
        lhs4_k2 = int(np.minimum(j[nonsq], k2 + 1).sum())
        rhs4_k2 = (k2 + 1) * (n - (p - g + 2 * k2 - 1))
        capped = int(np.minimum(C[nonsq], 10 * m).sum())
        rec = {"set": name, "B_minus": Bm, "B_plus": L - Bm,
               "min_wrong_ordered_pairs": min(Bm, L - Bm), "p_over_40": p / 40,
               "ok_5": ok5, "ok_identity": ok_id,
               "min_norm_slack_1": [m1[0], m1[1]], "min_norm_slack_1prime": [m1p[0], m1p[1]],
               "lhs4_k309": lhs4_k1, "rhs4_k309": rhs4_k1,
               "capped_sum_6": capped, "bound_6": 721680, "two_m_cubed": 2 * m ** 3,
               "lhs4_k400": lhs4_k2, "rhs4_k400": rhs4_k2,
               "two_B_L_minus_B": 2 * Bm * (L - Bm), "bound_4_4": 2 * rhs4_k2}
        ok = (ok5 and ok_id and m1[0] >= 0 and m1p[0] >= 0 and lhs4_k1 >= rhs4_k1
              and capped >= 721680 and lhs4_k2 >= rhs4_k2
              and 2 * Bm * (L - Bm) >= 2 * rhs4_k2 and min(Bm, L - Bm) >= p / 40)
        rec["all_ok"] = bool(ok)
        allok = allok and ok
        if worst1 is None or m1[0] * (worst1[1] + 1) < worst1[0] * (m1[1] + 1):
            worst1 = (m1[0], m1[1], name)
        if worst1p is None or m1p[0] * (worst1p[1] + 1) < worst1p[0] * (m1p[1] + 1):
            worst1p = (m1p[0], m1p[1], name)
        print(json.dumps(rec))
        sys.stdout.flush()
    print(json.dumps({"summary": "p4001", "sets": len(sets), "all_ok": bool(allok),
                      "closest_1": worst1, "closest_1prime": worst1p}))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "square":
        run_square(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == "refined":
        run_refined(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif mode == "p4001":
        run_p4001(int(sys.argv[2]))
    else:
        raise SystemExit("unknown mode")
