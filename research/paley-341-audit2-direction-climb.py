#!/usr/bin/env python3
"""R341 line B, second audit: adversarial search at fixed k > 0.

For a prime p, a size m (m^2 < p) and a fixed k with 2k < g = m^2 - m, hill
climbing over m-sets A that maximizes the left side

    LHS(k) = sum_{u in F_p} (k + 1 - j(u))_+ ,   j(u) = m^2 - |A - uA|,

and comparison with the right sides

    RHS1(k)  = (k + 1)(p - g + 2k - 1)    (the report's inequality (1)),
    RHS1'(k) = (k + 1)(p - g +  k - 1)    (the audit's refinement (1')).

The search in paley-341-audit2-direction-ineq.py minimizes the normalized
slack over all k and always ends at k = 0, the published case; this script
puts the pressure on the new range k > 0.  Exact integer arithmetic.

Usage: climb PMAX PROCS SEED STEPS
"""
import json
import random
import sys
import time
from multiprocessing import Pool


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]


def lhs_at(A, p, k):
    full = (1 << p) - 1
    mask = 0
    for a in A:
        mask |= 1 << a
    M = len(A) ** 2
    tot = 0
    for u in range(1, p):  # u = 0 has j = g > k and contributes 0
        acc = 0
        for b in A:
            s = (-u * b) % p
            acc |= (mask << s) | (mask >> (p - s))
        j = M - (acc & full).bit_count()
        if j <= k:
            tot += k + 1 - j
    return tot


def task(args):
    p, m, k, seed, steps = args
    rng = random.Random(seed * 99991 + p * 577 + m * 31 + k)
    g = m * m - m
    r = next(x for x in range(2, p) if len({pow(x, e, p) for e in range(p - 1)}) == p - 1)
    starts = [list(range(m)), [pow(r, e, p) for e in range(m)],
              rng.sample(range(p), m), rng.sample(range(p), m)]
    # the subgroup-with-zero sets that give equality at k = 0
    for d in range(m - 1, 1, -1):
        if (p - 1) % d == 0:
            h = pow(r, (p - 1) // d, p)
            H = [pow(h, e, p) for e in range(d)]
            A = [0] + H
            x = 2
            while len(A) < m:
                if x not in A:
                    A.append(x)
                x += 1
            starts.append(A[:m])
            break
    best = None
    evals = 0
    for A in starts:
        cur = lhs_at(A, p, k)
        evals += 1
        stall = 0
        for _ in range(steps):
            i = rng.randrange(m)
            x = rng.randrange(p)
            if x in A:
                continue
            B = A[:]
            B[i] = x
            val = lhs_at(B, p, k)
            evals += 1
            if val >= cur:
                stall = 0 if val > cur else stall + 1
                A, cur = B, val
            else:
                stall += 1
            if stall > steps // 2:
                break
        if best is None or cur > best[0]:
            best = (cur, sorted(A))
    rhs1 = (k + 1) * (p - g + 2 * k - 1)
    rhs1p = (k + 1) * (p - g + k - 1)
    return {"p": p, "m": m, "g": g, "k": k, "evaluations": evals,
            "max_lhs_found": best[0], "rhs_1": rhs1, "rhs_1prime": rhs1p,
            "slack_1": rhs1 - best[0], "slack_1prime": rhs1p - best[0],
            "lhs_over_rhs_1prime": round(best[0] / rhs1p, 4),
            "violates_1": best[0] > rhs1, "violates_1prime": best[0] > rhs1p,
            "set": best[1]}


def main(pmax, procs, seed, steps):
    tasks = []
    for p in primes_upto(pmax):
        if p < 11:
            continue
        ms = [m for m in range(3, p) if m * m < p]
        if not ms:
            continue
        top = ms[-1]
        for m in sorted({top, max(3, top - 1), max(3, (2 * top) // 3)}):
            g = m * m - m
            kmax = (g - 1) // 2
            ks = sorted({1, 2, max(1, g // 8), max(1, g // 5), max(1, g // 4),
                         max(1, g // 3), max(1, (2 * g) // 5), kmax}
                        | ({5 * m - 1} if 5 * m - 1 <= kmax else set()))
            for k in ks:
                if 1 <= k <= kmax:
                    tasks.append((p, m, k, seed, steps))
    t0 = time.time()
    res = []
    with Pool(procs) as pool:
        for r in pool.imap_unordered(task, tasks, chunksize=1):
            res.append(r)
    res.sort(key=lambda r: (r["p"], r["m"], r["k"]))
    for r in res:
        print(json.dumps(r))
    worst = max(res, key=lambda r: r["lhs_over_rhs_1prime"])
    print(json.dumps({"summary": "climb", "pmax": pmax, "seed": seed, "steps": steps,
                      "cases": len(res), "evaluations": sum(r["evaluations"] for r in res),
                      "violations_of_1": sum(r["violates_1"] for r in res),
                      "violations_of_1prime": sum(r["violates_1prime"] for r in res),
                      "largest_lhs_over_rhs_1prime": worst["lhs_over_rhs_1prime"],
                      "at": [worst["p"], worst["m"], worst["k"]], "set": worst["set"],
                      "seconds": round(time.time() - t0, 1)}))


if __name__ == "__main__":
    if sys.argv[1] != "climb":
        raise SystemExit("usage: climb PMAX PROCS SEED STEPS")
    main(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
