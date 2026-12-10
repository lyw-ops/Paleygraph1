#!/usr/bin/env python3
"""R341 audit, line B: the worker's finite target at p = 4001, m = 62, k = 309, and the conversion
chain (4), (5), (6) and Section 4.4 on several sets, with exact integers.

For each set A: j(u) for all u, r_z histograms, C_A(u) = sum_z r_z (r_z - 1) for u != 0,
LHS of (1) for k = 309 and k = floor(p/10), the capped sum over nonsquares with cap 10m,
the bounds of (4) for S = nonsquares (claimed and sharpened degree budgets), B and 2B(L-B),
and the identity sum_{chi(u)=-1} C_A(u) = 2B(L-B). Also near-cliques built greedily and by local
search (minimising the number of bad ordered pairs, and separately the capped sum).
"""
import json
import sys

import numpy as np

RNG = np.random.default_rng(4001)


def analyse(p, A, ks):
    A = np.array(sorted(A), dtype=np.int64)
    m = len(A)
    M = m * m
    g = M - m
    L = m * (m - 1)
    chi = np.zeros(p, dtype=np.int64)
    chi[(np.arange(1, p) ** 2) % p] = 1
    chi[1:][chi[1:] == 0] = -1
    nons = np.nonzero(chi == -1)[0]
    n = len(nons)
    j = np.zeros(p, dtype=np.int64)
    C = np.zeros(p, dtype=np.int64)
    for u in range(p):
        v = (A[:, None] - u * A[None, :]) % p
        r = np.bincount(v.ravel(), minlength=p)
        j[u] = M - np.count_nonzero(r)
        C[u] = int((r * (r - 1)).sum()) - (0 if u else 0)
    C0 = C[0]
    C[0] = 0  # C_A(0) is not used (0 is not a nonsquare)
    d = (A[:, None] - A[None, :]) % p
    off = ~np.eye(m, dtype=bool)
    B_good = int(np.count_nonzero(chi[d[off]] == 1))
    B_bad = L - B_good
    res = dict(p=p, m=m, M=M, g=g, n=n, B_bad=B_bad, B_good=B_good, j0=int(j[0]),
               identity_lhs=int(C[nons].sum()), identity_rhs=2 * B_bad * (L - B_bad),
               C_ge_2j_all=bool(np.all(C[1:] >= 2 * j[1:])),
               capped_sum_nonsq_10m=int(np.minimum(C[nons], 10 * m).sum()), two_m_cubed=2 * m ** 3)
    for k in ks:
        lhs1 = int(np.maximum(k + 1 - j, 0).sum())
        res[f"k{k}"] = dict(admissible=2 * k < g, lhs1=lhs1,
                            rhs1_claimed=(k + 1) * (p - g + 2 * k - 1), rhs1_sharp=(k + 1) * (p - g + k - 1),
                            lhs4=int(np.minimum(j[nons], k + 1).sum()),
                            rhs4_claimed=(k + 1) * (n - (p - g + 2 * k - 1)),
                            rhs4_sharp=(k + 1) * (n - (p - g + k - 1)),
                            capped_2kplus2=int(np.minimum(C[nons], 2 * (k + 1)).sum()),
                            n_u_j_le_k=int(np.count_nonzero(j <= k)))
    return res


def near_clique_greedy(p, m, sign=1):
    chi = np.zeros(p, dtype=np.int64)
    chi[(np.arange(1, p) ** 2) % p] = 1
    chi[1:][chi[1:] == 0] = -1
    A = [0]
    bad = np.zeros(p, dtype=np.int64)
    bad += (chi[(np.arange(p) - 0) % p] == -sign)
    bad[0] = 10 ** 9
    while len(A) < m:
        cand = np.flatnonzero(bad == bad.min())
        x = int(RNG.choice(cand))
        A.append(x)
        bad += (chi[(np.arange(p) - x) % p] == -sign)
        bad[A] = 10 ** 9
    # local search: swaps reducing bad pairs
    A = list(A)
    for _ in range(3000):
        Aset = np.array(A)
        cnt = np.array([(chi[(Aset - x) % p] == -sign).sum() for x in range(p)])
        inside = cnt[Aset] - 0
        worst = int(np.argmax(inside))
        out_mask = np.ones(p, bool)
        out_mask[Aset] = False
        cnt_out = np.where(out_mask, cnt - (chi[(np.arange(p) - Aset[worst]) % p] == -sign), 10 ** 9)
        y = int(np.argmin(cnt_out))
        if cnt_out[y] < inside[worst]:
            A[worst] = y
        else:
            break
    return A


def main():
    out = open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout
    p, m = 4001, 62
    ks = [309, p // 10, 480, 960]
    sets = {}
    sets["random1"] = RNG.choice(p, m, replace=False).tolist()
    sets["random2"] = RNG.choice(p, m, replace=False).tolist()
    sets["AP"] = list(range(m))
    g = 3  # 3 is a primitive root mod 4001
    sets["GP"] = [pow(g, i, p) for i in range(m)]
    h = pow(g, (p - 1) // 80, p)
    sets["subgroup80_first62"] = [pow(h, i, p) for i in range(m)]
    sets["squares_first62"] = sorted({(x * x) % p for x in range(1, p)})[:m]
    sets["interval_of_squares"] = [(x * x) % p for x in range(1, m + 1)]
    sets["2D_AP_8x8"] = sorted({(i + 500 * jj) % p for i in range(8) for jj in range(8)})[:m]
    sets["greedy_near_clique"] = near_clique_greedy(p, m, 1)
    sets["greedy_near_coclique"] = near_clique_greedy(p, m, -1)
    for name, A in sets.items():
        assert len(set(A)) == m
        r = analyse(p, A, ks)
        out.write(json.dumps(dict(set=name, **r)) + "\n")
        out.flush()
    # section 4.4 check at several p = 1 mod 4: near-cliques of size floor(0.99 sqrt p)
    for p in [1009, 2017, 4001, 8009]:
        m = int(0.99 * p ** 0.5)
        A = near_clique_greedy(p, m, 1)
        r = analyse(p, A, [p // 10])
        out.write(json.dumps(dict(set="sec44_greedy_near_clique", p40=p / 40, **r)) + "\n")
        out.flush()
    out.close()


if __name__ == "__main__":
    main()
