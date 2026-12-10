#!/usr/bin/env python3
"""R341 line B, second audit: exact integer test of inequality (1).

Inequality (1) of research/gpt-direction-theorems-341.md: for A in F_p with
|A| = m >= 2, m^2 < p, j(u) = m^2 - |A - uA|, g = m^2 - m, and every integer
k >= 0 with 2k < g,

    sum_{u in F_p} (k + 1 - j(u))_+  <=  (k + 1) (p - g + 2k - 1).

All arithmetic is exact (Python integers).  A single violation refutes (1).

Modes
  exhaustive PMAX LIMIT PROCS
      every m-set containing 0 and 1 (every affine class has such a
      representative; j is affine invariant) for all primes p <= PMAX and all
      admissible m with binom(p-2, m-2) <= LIMIT.
  families PMAX PROCS SEED [SCALE]
      all primes 5 <= p <= PMAX, all admissible m: progressions, geometric
      progressions, subgroup cosets and unions, generalized progressions,
      near-cliques of the Paley graph, random sets, and hill climbing that
      tries to violate (1).
  selftest
      cross-check of the bitmask profile against a direct set computation.

Output: one JSON line per (p, m) and a final summary line.
slack(k) = RHS(k) - LHS(k); a negative slack is a violation.
"""
import itertools
import json
import math
import random
import sys
import time
from fractions import Fraction
from multiprocessing import Pool


def primes_upto(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(n ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
    return [i for i in range(n + 1) if sieve[i]]


def jprofile(A, p):
    """j(u) = m^2 - |A - uA| for u = 0..p-1, by rotating a p-bit mask."""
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


def jprofile_direct(A, p):
    M = len(A) ** 2
    return [M - len({(a - u * b) % p for a in A for b in A}) for u in range(p)]


def check(js, p, m):
    """Return (min slack, k at min slack, min of slack/(k+1) as Fraction, its k,
    number of k with slack 0)."""
    g = m * m - m
    kmax = (g - 1) // 2  # 2k < g
    cnt = [0] * (kmax + 2)
    for j in js:
        if j <= kmax:
            cnt[j] += 1
    nle = 0
    lhs = 0
    best = None
    bestk = -1
    bestn = None
    bestnk = -1
    zeros = 0
    for k in range(kmax + 1):
        nle += cnt[k]
        lhs += nle
        rhs = (k + 1) * (p - g + 2 * k - 1)
        s = rhs - lhs
        if s == 0:
            zeros += 1
        if best is None or s < best:
            best, bestk = s, k
        # normalized slack compared exactly by cross multiplication
        if bestn is None or s * (bestnk + 1) < bestn * (k + 1):
            bestn, bestnk = s, k
    return best, bestk, Fraction(bestn, bestnk + 1), bestnk, zeros


def is_square_table(p):
    t = [False] * p
    for x in range(1, p):
        t[x * x % p] = True
    return t


def primitive_root(p):
    fac = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            fac.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fac.append(n)
    for r in range(2, p):
        if all(pow(r, (p - 1) // f, p) != 1 for f in fac):
            return r
    raise ValueError


class Tracker:
    def __init__(self, p, m):
        self.p, self.m = p, m
        self.n = 0
        self.min_slack = None
        self.min_norm = None
        self.zero_sets = 0
        self.viol = []
        self.fam = {}

    def add(self, A, family):
        p, m = self.p, self.m
        A = sorted(set(x % p for x in A))
        if len(A) != m:
            return None
        js = jprofile(A, p)
        s, k, nrm, nk, zeros = check(js, p, m)
        self.n += 1
        self.fam[family] = self.fam.get(family, 0) + 1
        if zeros:
            self.zero_sets += 1
        if self.min_slack is None or s < self.min_slack[0]:
            self.min_slack = (s, k, A, family)
        if self.min_norm is None or nrm < self.min_norm[0]:
            self.min_norm = (nrm, nk, A, family)
        if s < 0:
            self.viol.append((s, k, A, family))
        return nrm

    def record(self):
        ms, mn = self.min_slack, self.min_norm
        return {
            "p": self.p,
            "m": self.m,
            "sets": self.n,
            "families": self.fam,
            "violations": len(self.viol),
            "first_violation": self.viol[0] if self.viol else None,
            "min_slack": ms[0],
            "min_slack_k": ms[1],
            "min_slack_set": ms[2],
            "min_slack_family": ms[3],
            "min_norm_slack": str(mn[0]),
            "min_norm_slack_float": float(mn[0]),
            "min_norm_k": mn[1],
            "min_norm_set": mn[2],
            "min_norm_family": mn[3],
            "sets_with_equality": self.zero_sets,
        }


# ---------------------------------------------------------------- exhaustive

def exhaustive_task(args):
    p, m, first = args
    # sets {0, 1} + C, C a subset of {2..p-1}; if first is not None the
    # smallest element of C is fixed (used to split large cases).
    tr = Tracker(p, m)
    if m == 2:
        tr.add([0, 1], "exhaustive")
        return tr.record()
    if first is None:
        it = itertools.combinations(range(2, p), m - 2)
    else:
        it = ((first,) + c for c in itertools.combinations(range(first + 1, p), m - 3))
    full = (1 << p) - 1
    M = m * m
    g = M - m
    kmax = (g - 1) // 2
    n = 0
    min_slack = None
    min_norm = None
    zero_sets = 0
    viol = []
    for c in it:
        A = (0, 1) + c
        # inline profile for speed
        mask = 0
        for a in A:
            mask |= 1 << a
        cnt = [0] * (kmax + 2)
        for u in range(1, p):
            acc = 0
            for b in A:
                s = (-u * b) % p
                acc |= (mask << s) | (mask >> (p - s))
            j = M - (acc & full).bit_count()
            if j <= kmax:
                cnt[j] += 1
        nle = 0
        lhs = 0
        zero = False
        for k in range(kmax + 1):
            nle += cnt[k]
            lhs += nle
            sl = (k + 1) * (p - g + 2 * k - 1) - lhs
            if sl == 0:
                zero = True
            if min_slack is None or sl < min_slack[0]:
                min_slack = (sl, k, A)
            if min_norm is None or sl * (min_norm[1] + 1) < min_norm[0] * (k + 1):
                min_norm = (sl, k, A)
            if sl < 0:
                viol.append((sl, k, A))
        if zero:
            zero_sets += 1
        n += 1
    return {
        "p": p, "m": m, "first": first, "sets": n,
        "violations": len(viol), "first_violation": viol[0] if viol else None,
        "min_slack": min_slack[0] if min_slack else None,
        "min_slack_k": min_slack[1] if min_slack else None,
        "min_slack_set": min_slack[2] if min_slack else None,
        "min_norm": [min_norm[0], min_norm[1] + 1] if min_norm else None,
        "min_norm_set": min_norm[2] if min_norm else None,
        "sets_with_equality": zero_sets,
    }


def run_exhaustive(pmax, limit, procs):
    tasks = []
    for p in primes_upto(pmax):
        if p < 5:
            continue
        m = 2
        while m * m < p:
            c = math.comb(p - 2, m - 2)
            if c <= limit:
                if c > 200000 and m >= 4:
                    tasks.extend((p, m, f) for f in range(2, p - (m - 3)))
                else:
                    tasks.append((p, m, None))
            m += 1
    t0 = time.time()
    agg = {}
    with Pool(procs) as pool:
        for r in pool.imap_unordered(exhaustive_task, tasks, chunksize=1):
            key = (r["p"], r["m"])
            a = agg.get(key)
            if r["sets"] == 0:
                continue
            if a is None:
                agg[key] = r
                continue
            a["sets"] += r["sets"]
            a["violations"] += r["violations"]
            a["sets_with_equality"] += r["sets_with_equality"]
            if a["first_violation"] is None:
                a["first_violation"] = r["first_violation"]
            if r["min_slack"] < a["min_slack"]:
                a["min_slack"], a["min_slack_k"], a["min_slack_set"] = (
                    r["min_slack"], r["min_slack_k"], r["min_slack_set"])
            if r["min_norm"][0] * a["min_norm"][1] < a["min_norm"][0] * r["min_norm"][1]:
                a["min_norm"], a["min_norm_set"] = r["min_norm"], r["min_norm_set"]
    tot = 0
    viol = 0
    for key in sorted(agg):
        a = agg[key]
        a.pop("first", None)
        a["expected_sets"] = math.comb(key[0] - 2, key[1] - 2)
        assert a["sets"] == a["expected_sets"], key
        tot += a["sets"]
        viol += a["violations"]
        print(json.dumps(a))
    print(json.dumps({"summary": "exhaustive", "pmax": pmax, "limit": limit,
                      "cases": len(agg), "sets": tot, "violations": viol,
                      "seconds": round(time.time() - t0, 1)}))


# ------------------------------------------------------------------ families

def families_task(args):
    p, m, seed, budget = args
    rng = random.Random(seed * 1000003 + p * 1009 + m)
    tr = Tracker(p, m)
    sq = is_square_table(p)
    r = primitive_root(p)

    # arithmetic progressions (all affinely equivalent) and symmetric sets
    tr.add(range(m), "ap")
    tr.add([((-1) ** i) * ((i + 1) // 2) for i in range(m)], "ap")
    # AP with one or two points moved
    for _ in range(10):
        A = list(range(m - 1)) + [rng.randrange(m, p)]
        tr.add(A, "ap_perturbed")
    # generalized progressions x + y t
    for a in range(2, m):
        b = -(-m // a)
        for _ in range(4):
            t = rng.randrange(a, p)
            A = [(x + y * t) % p for y in range(b) for x in range(a)][:m]
            tr.add(A, "gap2")
        for t in (a, 2 * a - 1, a + 1):
            A = [(x + y * t) % p for y in range(b) for x in range(a)][:m]
            tr.add(A, "gap2")
    # geometric progressions with ratio of each order d >= m, with or without 0
    divs = [d for d in range(1, p) if (p - 1) % d == 0]
    for d in divs:
        h = pow(r, (p - 1) // d, p)
        if d >= m:
            tr.add([pow(h, i, p) for i in range(m)], "gp")
            tr.add([0] + [pow(h, i, p) for i in range(m - 1)], "gp0")
            if d >= 2 * m:
                tr.add([pow(h, 2 * i, p) for i in range(m)], "gp")
        if 2 <= d <= m:
            H = [pow(h, i, p) for i in range(d)]
            q, rem = divmod(m, d)
            for trial in range(6):
                if trial == 0:
                    reps = [pow(r, i, p) for i in range(q + 1)]
                elif trial == 1:
                    reps = list(range(1, p))
                else:
                    reps = rng.sample(range(1, p), min(p - 1, 3 * (q + 1)))
                A = []
                seen = set()
                for c in reps:
                    coset = [c * x % p for x in H]
                    if coset[0] in seen or any(y in seen for y in coset):
                        continue
                    need = m - len(A)
                    if need <= 0:
                        break
                    A.extend(coset[:need])
                    seen.update(coset)
                tr.add(A, "cosets")
                if len(A) == m:
                    A2 = [0] + A[:-1]
                    tr.add(A2, "cosets0")
    # squares of an interval, and powers
    tr.add([i * i % p for i in range(1, m + 1)], "squares_interval")
    tr.add([i * i * i % p for i in range(1, 3 * m)][:m], "cubes_interval")
    tr.add([pow(i, p - 2, p) for i in range(1, m + 1)], "inverses_interval")
    # near-cliques of the Paley graph (both signs), greedy plus random filler
    for sign in (True, False):
        for _ in range(6):
            A = [0]
            cand = list(range(1, p))
            rng.shuffle(cand)
            for x in cand:
                if len(A) == m:
                    break
                if all(sq[(x - a) % p] == sign and sq[(a - x) % p] == sign for a in A):
                    A.append(x)
            # fill with elements having the fewest wrong differences
            while len(A) < m:
                rest = [x for x in range(p) if x not in A]
                rng.shuffle(rest)
                rest = rest[:60]
                x = min(rest, key=lambda y: sum(sq[(y - a) % p] != sign for a in A))
                A.append(x)
            tr.add(A, "near_clique")
    # random sets
    for _ in range(budget["random"]):
        tr.add(rng.sample(range(p), m), "random")
    # hill climbing on the normalized slack min_k slack(k)/(k+1)
    starts = []
    if tr.min_norm is not None:
        starts.append(list(tr.min_norm[2]))
    if tr.min_slack is not None:
        starts.append(list(tr.min_slack[2]))
    starts.append(list(range(m)))
    while len(starts) < budget["restarts"]:
        starts.append(rng.sample(range(p), m))
    for A in starts[: budget["restarts"]]:
        A = list(A)
        cur = tr.add(A, "hill")
        if cur is None:
            continue
        stall = 0
        for _ in range(budget["steps"]):
            i = rng.randrange(m)
            x = rng.randrange(p)
            if x in A:
                continue
            B = A[:]
            B[i] = x
            val = tr.add(B, "hill")
            if val < cur or (val == cur and rng.random() < 0.5):
                stall = 0 if val < cur else stall + 1
                A, cur = B, val
            else:
                stall += 1
            if stall > budget["stall"]:
                break
    return tr.record()


def run_families(pmax, procs, seed, scale=1):
    tasks = []
    for p in primes_upto(pmax):
        if p < 5:
            continue
        ms = [m for m in range(2, p) if m * m < p]
        top = ms[-1]
        for m in ms:
            if p <= 127 or m >= top - 2 or m in (2, 3, top // 2, (2 * top) // 3):
                budget = {"random": 60, "restarts": 4, "steps": 250, "stall": 120}
            else:
                budget = {"random": 20, "restarts": 2, "steps": 60, "stall": 40}
            budget = {key: val * scale for key, val in budget.items()}
            tasks.append((p, m, seed, budget))
    t0 = time.time()
    res = []
    with Pool(procs) as pool:
        for r in pool.imap_unordered(families_task, tasks, chunksize=1):
            res.append(r)
    res.sort(key=lambda r: (r["p"], r["m"]))
    tot = viol = 0
    worst = None
    for r in res:
        print(json.dumps(r))
        tot += r["sets"]
        viol += r["violations"]
        if worst is None or r["min_norm_slack_float"] < worst["min_norm_slack_float"]:
            worst = r
    print(json.dumps({"summary": "families", "pmax": pmax, "seed": seed,
                      "cases": len(res), "sets": tot, "violations": viol,
                      "closest_norm_slack": worst["min_norm_slack"],
                      "closest_case": [worst["p"], worst["m"], worst["min_norm_k"]],
                      "closest_set": worst["min_norm_set"],
                      "seconds": round(time.time() - t0, 1)}))


def selftest():
    rng = random.Random(7)
    n = 0
    for p in primes_upto(120):
        if p < 5:
            continue
        for m in range(2, p):
            if m * m >= p:
                break
            for _ in range(5):
                A = rng.sample(range(p), m)
                assert jprofile(A, p) == jprofile_direct(A, p), (p, A)
                # affine invariance
                al, be = rng.randrange(1, p), rng.randrange(p)
                B = [(al * a + be) % p for a in A]
                assert jprofile(A, p) == jprofile(B, p)
                js = jprofile(A, p)
                # independent evaluation of the inequality
                g = m * m - m
                s_ind = min((k + 1) * (p - g + 2 * k - 1) - sum(max(0, k + 1 - j) for j in js)
                            for k in range(0, g) if 2 * k < g)
                assert s_ind == check(js, p, m)[0]
                n += 1
    # hand example: p = 5, A = {0, 1}: j = (2, 1, 0, 0, 1), equality at k = 0
    assert jprofile([0, 1], 5) == [2, 1, 0, 0, 1]
    assert check([2, 1, 0, 0, 1], 5, 2)[0] == 0
    # p = 13, A = {0, 1, 4} is a Paley clique: j = 0 on the 6 nonsquares
    js = jprofile([0, 1, 4], 13)
    assert sum(1 for u in range(13) if js[u] == 0) == 6 and check(js, 13, 3)[0] == 0
    print(json.dumps({"summary": "selftest", "checked": n, "ok": True}))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "selftest":
        selftest()
    elif mode == "exhaustive":
        run_exhaustive(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == "families":
        run_families(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]),
                     int(sys.argv[5]) if len(sys.argv) > 5 else 1)
    else:
        raise SystemExit("unknown mode")
