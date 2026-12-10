#!/usr/bin/env python3
"""R341 line B, second audit: the inequality for general point sets.

Remark of the audit report, Section 8: for U in F_p^2 with |U| = N < p, let
c_x be the number of points of U with first coordinate x, g = N - #{x : c_x > 0}
and j(u) = N - #{x - u y : (x, y) in U} for u in F_p.  The proof of the
report gives, for every k >= 0 with 2k < g and k < N - max_x c_x,

    sum_{u in F_p} (k + 1 - j(u))_+  <=  (k + 1)(p - g + k - 1).        (PS)

(j(0) = g, so u = 0 contributes nothing.)  This script tests (PS) exactly
on random point sets with few columns, grids with points removed or added,
and unions of two grids A x A and B x B (the configuration behind the
two-set question of the worker report's Section 6).

Usage: pointsets PMAX TRIALS SEED
"""
import json
import random
import sys
import time


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]


def test(U, p):
    U = list(set(U))
    N = len(U)
    if N >= p or N < 3:
        return None
    cols = {}
    for x, y in U:
        cols[x] = cols.get(x, 0) + 1
    g = N - len(cols)
    cap = N - max(cols.values())
    js = [N - len({(x - u * y) % p for x, y in U}) for u in range(p)]
    assert js[0] == g
    best = None
    k = 0
    while 2 * k < g and k < cap:
        lhs = sum(max(0, k + 1 - j) for j in js)
        s = (k + 1) * (p - g + k - 1) - lhs
        if best is None or s < best[0]:
            best = (s, k)
        k += 1
    return best


def main(pmax, trials, seed):
    rng = random.Random(seed)
    t0 = time.time()
    total = 0
    viol = 0
    for p in primes_upto(pmax):
        if p < 11:
            continue
        stats = {}
        for _ in range(trials):
            kind = rng.choice(["columns", "grid_minus", "grid_plus", "two_grids", "random"])
            if kind == "columns":
                nc = rng.randrange(2, 6)
                xs = rng.sample(range(p), nc)
                U = [(x, y) for x in xs for y in rng.sample(range(p), rng.randrange(1, max(2, (p - 1) // nc)))]
            elif kind in ("grid_minus", "grid_plus"):
                s = rng.randrange(2, 8)
                t = rng.randrange(2, 8)
                A = rng.sample(range(p), min(s, p))
                B = rng.sample(range(p), min(t, p))
                U = [(a, b) for a in A for b in B]
                if kind == "grid_minus":
                    rng.shuffle(U)
                    U = U[: max(3, len(U) - rng.randrange(0, 4))]
                else:
                    U += [(rng.randrange(p), rng.randrange(p)) for _ in range(rng.randrange(0, 4))]
            elif kind == "two_grids":
                s = rng.randrange(2, 6)
                t = rng.randrange(2, 6)
                A = rng.sample(range(p), s)
                B = rng.sample(range(p), t)
                U = [(a, b) for a in A for b in A] + [(a, b) for a in B for b in B]
            else:
                U = [(rng.randrange(p), rng.randrange(p)) for _ in range(rng.randrange(3, p))]
            U = list(set(U))
            if len(U) >= p:
                U = U[: p - 1]
            r = test(U, p)
            if r is None:
                continue
            total += 1
            st = stats.setdefault(kind, [0, 0, None])
            st[0] += 1
            if r[0] < 0:
                st[1] += 1
                viol += 1
                print(json.dumps({"VIOLATION": True, "p": p, "U": sorted(U), "slack": r[0], "k": r[1]}))
            if st[2] is None or r[0] < st[2]:
                st[2] = r[0]
        print(json.dumps({"p": p, "by_kind": {k: {"tested_with_admissible_k": v[0], "violations": v[1],
                                                   "min_slack": v[2]} for k, v in stats.items()}}))
    print(json.dumps({"summary": "pointsets", "pmax": pmax, "sets_with_admissible_k": total,
                      "violations": viol, "seconds": round(time.time() - t0, 1)}))


if __name__ == "__main__":
    if sys.argv[1] != "pointsets":
        raise SystemExit("usage: pointsets PMAX TRIALS SEED")
    main(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
