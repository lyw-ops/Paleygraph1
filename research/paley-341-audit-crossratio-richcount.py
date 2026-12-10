"""R341 audit, line C: exact counts of rich Moebius maps on structured sets.

For a prime p, A in F_p with |A| = m and g in PGL_2(p), h_g = |A cap gA|.
We compute the exact histogram n_h = #{g : h_g = h} for h >= 3 and report,
for several K, N(K) = #{g : h_g >= m/K} against the scale m^2 K^4 of the
dyadic claim (1) of research/gpt-crossratio-slice-341.md (which asserts
N(K) < m^(2-s) K^4 asymptotically, s = 1/1000, for K <= m^a).

Method (as in the R340 audit): for an ordered triple T = (a, b, c) of distinct
elements of A, f_T is the Moebius map sending a, b, c to inf, 0, 1, and
S_T = f_T(A).  For g = f_T2^{-1} f_T1 one has |A cap g^{-1} A| = |S_T1 cap S_T2|,
and each g with h_g = h >= 3 arises from exactly C(h, 3) pairs
(T1 increasing, T2 ordered).  Intersections are exact integer-valued float32
matrix products (entries <= m < 2^24).  Checks: sum_g (h_g)_3 = (m)_3^2 exactly.

Usage: .venv/bin/python research/paley-341-audit-crossratio-richcount.py P [OUT.jsonl]
Finite evidence only; the claim under audit is asymptotic.
"""
import itertools
import json
import math
import random
import sys

import numpy as np

NEAR_CLIQUES = {
    # R340 audit extremal sets (tabu / local-search near-cliques), copied verbatim.
    1009: {
        "R340 tabu near-clique": [17, 38, 59, 80, 101, 122, 202, 223, 244, 265, 286, 307, 328, 429, 450,
                                  471, 492, 513, 614, 635, 656, 677, 698, 719, 740, 820, 841, 862, 883,
                                  904, 925],
        "R340 local-search near-clique": [43, 99, 105, 157, 186, 200, 221, 256, 301, 305, 321, 323, 325,
                                          326, 330, 337, 342, 346, 426, 446, 447, 474, 480, 510, 547, 673,
                                          774, 828, 830, 882, 941],
    },
    2017: {
        "R340 local-search near-clique": [32, 81, 160, 230, 307, 329, 351, 400, 449, 498, 513, 573, 577,
                                          598, 626, 675, 697, 719, 768, 796, 817, 881, 945, 994, 1043, 1065,
                                          1136, 1164, 1189, 1249, 1264, 1313, 1362, 1411, 1433, 1455, 1602,
                                          1681, 1730, 1774, 1809, 1858, 1921, 2005],
    },
}


def inv(x, p):
    return pow(int(x), p - 2, p)


def primitive_root(p):
    fac = [q for q in range(2, p) if (p - 1) % q == 0 and all(q % r for r in range(2, int(q ** 0.5) + 1))]
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in fac):
            return g
    raise ValueError


def test_sets(p, m):
    g = primitive_root(p)
    sets = {}
    sets["interval 1..m"] = list(range(1, m + 1))
    sets["geometric progression g^i"] = [pow(g, i, p) for i in range(m)]
    # largest divisor d of p-1 with d <= m: subgroup of order d plus random points
    d = max(x for x in range(1, m + 1) if (p - 1) % x == 0)
    sub = sorted({pow(g, (p - 1) // d * i, p) for i in range(d)})
    rng = random.Random(7)
    extra = [x for x in rng.sample(range(1, p), 4 * m) if x not in sub][: m - d]
    sets[f"subgroup of order {d} plus {m - d} random points"] = sub + extra
    # smallest divisor e of p-1 with e >= m: first m powers of an element of order e
    e = min(x for x in range(m, p) if (p - 1) % x == 0)
    w = pow(g, (p - 1) // e, p)
    sets[f"first m powers of an element of order {e}"] = [pow(w, i, p) for i in range(m)]
    # two-dimensional progression {a + b L}
    s = int(math.isqrt(m))
    w = -(-m // s)
    L = 3 * w + 1
    gap = [(a + b * L) % p for b in range(s + 1) for a in range(1, w + 1)][:m]
    sets[f"2-dim progression a + bL, {w} x {s}+"] = gap
    # Farey-type set {i / j : 1 <= i, j <= M}
    far = []
    M = 1
    while True:
        far = sorted({i * inv(j, p) % p for i in range(1, M + 1) for j in range(1, M + 1)})
        if len(far) >= m:
            break
        M += 1
    sets[f"Farey-type set i/j, i,j <= {M}"] = far[:m]
    for seed in (1,):
        sets[f"random seed {seed}"] = sorted(random.Random(seed).sample(range(p), m))
    for k, v in NEAR_CLIQUES.get(p, {}).items():
        sets[k] = v
    return sets


def normalized_sets(A, p):
    A = np.asarray(A, dtype=np.int64)
    m = len(A)
    invt = np.array([0] + [pow(x, p - 2, p) for x in range(1, p)], dtype=np.int64)
    trip = np.array(list(itertools.permutations(range(m), 3)), dtype=np.int64)
    a = A[trip[:, 0]][:, None]
    b = A[trip[:, 1]][:, None]
    c = A[trip[:, 2]][:, None]
    t = A[None, :]
    num = ((t - b) % p) * ((c - a) % p) % p
    den = ((t - a) % p) * ((c - b) % p) % p
    val = num * invt[den] % p
    val = np.where(den == 0, p, val)  # point at infinity encoded as p
    inc = (trip[:, 0] < trip[:, 1]) & (trip[:, 1] < trip[:, 2])
    return val, inc


def histogram(A, p, chunk=400):
    m = len(A)
    S, inc = normalized_sets(A, p)
    nT = S.shape[0]
    Ind = np.zeros((nT, p + 1), dtype=np.float32)
    Ind[np.repeat(np.arange(nT), m), S.ravel()] = 1.0
    S1 = S[inc]
    counts = np.zeros(m + 1, dtype=np.int64)
    for s0 in range(0, S1.shape[0], chunk):
        blk = S1[s0:s0 + chunk]
        nb = blk.shape[0]
        I1 = np.zeros((nb, p + 1), dtype=np.float32)
        I1[np.repeat(np.arange(nb), m), blk.ravel()] = 1.0
        H = np.rint(I1 @ Ind.T).astype(np.int64)
        counts += np.bincount(H.ravel(), minlength=m + 1)
    hist = {}
    for h in range(3, m + 1):
        c3 = math.comb(h, 3)
        assert counts[h] % c3 == 0, h
        if counts[h]:
            hist[h] = int(counts[h] // c3)
    f3 = lambda h: h * (h - 1) * (h - 2)
    assert sum(n * f3(h) for h, n in hist.items()) == f3(m) ** 2
    return hist


def main():
    p = int(sys.argv[1])
    out = sys.argv[2] if len(sys.argv) > 2 else None
    m = int(math.floor(0.99 * math.sqrt(p)))
    Ks = [1, 1.25, 1.5, 2, 2.5, 3, 4, 5, 6]
    rows = []
    for label, A in test_sets(p, m).items():
        A = sorted(set(int(x) % p for x in A))
        assert len(A) == m, (label, len(A))
        hist = histogram(A, p)
        f4 = lambda h: h * (h - 1) * (h - 2) * (h - 3)
        rec = {"p": p, "m": m, "label": label, "A": A, "hist": hist, "K": []}
        for K in Ks:
            k = math.ceil(m / K)
            N = sum(n for h, n in hist.items() if h >= k)
            tail4 = sum(n * f4(h) for h, n in hist.items() if h >= k)
            rec["K"].append({"K": K, "k": k, "N": N,
                             "N_over_m2K4": N / (m * m * K ** 4),
                             "N_over_mK5": N / (m * K ** 5),
                             "tail4_over_m6": tail4 / m ** 6})
        rows.append(rec)
        print(f"p={p} m={m} {label}")
        for r in rec["K"]:
            print(f"   K={r['K']:<5} k>={r['k']:<3} N={r['N']:<8} N/(m^2K^4)={r['N_over_m2K4']:.3e}"
                  f"  N/(mK^5)={r['N_over_mK5']:.3e}  tail(h)_4/m^6={r['tail4_over_m6']:.4f}")
        sys.stdout.flush()
    if out:
        with open(out, "w") as fh:
            for r in rows:
                fh.write(json.dumps(r) + "\n")


if __name__ == "__main__":
    main()
