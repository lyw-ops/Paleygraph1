#!/usr/bin/env python3
"""R341 line B, second audit: the two-set form of the inequality.

For A, B in F_p with |A| = s >= 2, |B| = t >= 2, s t < p, put
j(u) = s t - |A - uB| and g = s (t - 1).  The proof of the report goes
through unchanged for the grid A x B (audit report, Section 8) and gives,
for every k >= 0 with 2k < g,

    sum_{u in F_p} (k + 1 - j(u))_+  <=  (k + 1)(p - g + k - 1).        (2S)

At k = 0 this is the theorem of Di Benedetto, Solymosi and White: at least
s t - s + 1 finite slopes u have a collision, and with the roles of A and B
exchanged at least s t - min(s, t) + 2 directions are determined.

This script tests (2S) exactly: exhaustively over all pairs (A, B) with
0, 1 in A and 0, 1 in B (enough up to the affine maps a -> alpha a + beta,
b -> gamma b + delta, which only permute the slopes) when the number of
pairs is at most LIMIT, and on RANDOM random pairs otherwise.

Usage: twoset PMAX LIMIT RANDOM SEED
"""
import itertools
import json
import math
import random
import sys
import time


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]


def profile(A, B, p):
    full = (1 << p) - 1
    mask = 0
    for a in A:
        mask |= 1 << a
    M = len(A) * len(B)
    js = []
    for u in range(p):
        acc = 0
        for b in B:
            s = (-u * b) % p
            acc |= (mask << s) | (mask >> (p - s))
        js.append(M - (acc & full).bit_count())
    return js


def min_slack(js, p, g):
    cnt = [0] * (g + 1)
    for j in js:
        if j <= g:
            cnt[j] += 1
    nle = lhs = 0
    best = None
    for k in range((g - 1) // 2 + 1):
        nle += cnt[k]
        lhs += nle
        s = (k + 1) * (p - g + k - 1) - lhs
        if best is None or s < best[0]:
            best = (s, k)
    return best


def main(pmax, limit, nrandom, seed):
    rng = random.Random(seed)
    t0 = time.time()
    total = 0
    viol = 0
    for p in primes_upto(pmax):
        if p < 5:
            continue
        for s in range(2, p):
            for t in range(2, p):
                if s * t >= p:
                    break
                g = s * (t - 1)
                count = math.comb(p - 2, s - 2) * math.comb(p - 2, t - 2)
                if count <= limit:
                    pairs = (((0, 1) + a, (0, 1) + b)
                             for a in itertools.combinations(range(2, p), s - 2)
                             for b in itertools.combinations(range(2, p), t - 2))
                    mode = "exhaustive"
                else:
                    pairs = ((tuple(rng.sample(range(p), s)), tuple(rng.sample(range(p), t)))
                             for _ in range(nrandom))
                    mode = "random"
                n = 0
                best = None
                v = 0
                eq = 0
                for A, B in pairs:
                    js = profile(A, B, p)
                    assert js[0] == g
                    b = min_slack(js, p, g)
                    n += 1
                    if b[0] < 0:
                        v += 1
                    if b[0] == 0:
                        eq += 1
                    if best is None or b[0] < best[0]:
                        best = (b[0], b[1], A, B)
                total += n
                viol += v
                print(json.dumps({"p": p, "s": s, "t": t, "g": g, "mode": mode, "pairs": n,
                                  "violations": v, "pairs_with_equality": eq,
                                  "min_slack": best[0], "k": best[1],
                                  "A": best[2], "B": best[3]}))
    print(json.dumps({"summary": "twoset", "pmax": pmax, "limit": limit, "pairs": total,
                      "violations": viol, "seconds": round(time.time() - t0, 1)}))


if __name__ == "__main__":
    if sys.argv[1] != "twoset":
        raise SystemExit("usage: twoset PMAX LIMIT RANDOM SEED")
    main(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
