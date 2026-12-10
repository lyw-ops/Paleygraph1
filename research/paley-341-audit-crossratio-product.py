"""R341 audit, line C: exact check of the product lemma (7) of
research/gpt-crossratio-slice-341.md on full pencils in PGL_2(p).

A pencil is a coset of a conjugate of the translation group or of the split
scaling group.  For random pencils P1, P3, P5 and random separators g2, g4 in
PGL_2(p), we enumerate all products W = x1 g2 x3 g4 x5 (x_i in P_i) and record
the largest fibre size.  The report's lemma says: if the four values
l_i(b(R) v_j) are nonzero ("good separators"), then after removing at most four
middle elements every fibre has size <= 2.  We also record the fibre maximum
with no exclusion, and the bad-separator frequency, which (6) bounds through
point-image conditions.

Usage: .venv/bin/python research/paley-341-audit-crossratio-product.py P TRIALS
"""
import random
import sys

import numpy as np


def norm(M, p):
    """Projective normal form of an array of 2x2 matrices (shape (..., 4))."""
    M = M % p
    out = np.empty_like(M)
    inv = np.array([0] + [pow(x, p - 2, p) for x in range(1, p)], dtype=np.int64)
    first = np.where(M[..., 0] != 0, M[..., 0], M[..., 1])
    first = np.where(first != 0, first, np.where(M[..., 2] != 0, M[..., 2], M[..., 3]))
    s = inv[first]
    for i in range(4):
        out[..., i] = M[..., i] * s % p
    return out


def mul(A, B, p):
    a, b, c, d = (A[..., i] for i in range(4))
    e, f, g, h = (B[..., i] for i in range(4))
    return np.stack([(a * e + b * g) % p, (a * f + b * h) % p, (c * e + d * g) % p, (c * f + d * h) % p], -1)


def rand_gl(rng, p):
    while True:
        M = np.array([rng.randrange(p) for _ in range(4)], dtype=np.int64)
        if (M[0] * M[3] - M[1] * M[2]) % p:
            return M


def inverse(M, p):
    a, b, c, d = M
    return np.array([d, -b % p, -c % p, a], dtype=np.int64)


def pencil(rng, p, kind):
    """Return (elements as (n,4) array, group conj c, coset rep g, rank-one R)."""
    c = rand_gl(rng, p)
    ci = inverse(c, p)
    g = rand_gl(rng, p)
    if kind == "translation":
        H = np.array([[1, t, 0, 1] for t in range(p)], dtype=np.int64)
        N = np.array([0, 1, 0, 0], dtype=np.int64)
    else:
        H = np.array([[u, 0, 0, 1] for u in range(1, p)], dtype=np.int64)
        N = np.array([1, 0, 0, 0], dtype=np.int64)
    conjH = mul(mul(np.broadcast_to(c, H.shape), H, p), np.broadcast_to(ci, H.shape), p)
    P = mul(conjH, np.broadcast_to(g, H.shape), p)  # coset (c H c^-1) g
    R = mul(mul(c, N, p), mul(ci, g, p), p)
    return P, (c, kind), R


def eig_data(c, kind, p):
    """Left eigen-covectors l_i and eigenvectors v_j of the group c H c^-1."""
    ci = inverse(c, p)
    # for H: left covectors e2^T (translation: unique), e1^T,e2^T (scaling); eigvecs e1 (translation), e1,e2
    if kind == "translation":
        Ls = [np.array([0, 1])]
        Vs = [np.array([1, 0])]
    else:
        Ls = [np.array([1, 0]), np.array([0, 1])]
        Vs = [np.array([1, 0]), np.array([0, 1])]
    C = c.reshape(2, 2)
    Ci = ci.reshape(2, 2)
    Ls = [(l @ Ci) % p for l in Ls]
    Vs = [(C @ v) % p for v in Vs]
    if len(Ls) == 1:
        Ls, Vs = Ls * 2, Vs * 2
    return Ls, Vs


def trial(rng, p):
    kinds = [rng.choice(["translation", "scaling"]) for _ in range(3)]
    P1, (c1, k1), _ = pencil(rng, p, kinds[0])
    P3, _, R = pencil(rng, p, kinds[1])
    P5, (c5, k5), _ = pencil(rng, p, kinds[2])
    g2, g4 = rand_gl(rng, p), rand_gl(rng, p)
    # Write P1 = H1 d1 with H1 = c1 H c1^-1 (a left coset of the same conjugate after moving g):
    # P1 = (c1 H c1^-1) g, so H1 = c1 H c1^-1 and d1 = g; P5 = d3 H3 needs the conjugate g^-1 c5 H c5^-1 g.
    Ls, _ = eig_data(c1, k1, p)
    # P5 = (c5 H c5^-1) g5 = g5 (g5^-1 c5 H c5^-1 g5): H3 = conjugate by g5^-1 c5; eigvecs = g5^-1 c5 e_j
    # recover g5 from P5[0] = (c5 h0 c5^-1) g5 with h0 = identity element at index 0 (t=0 or u=1)
    g5 = P5[0]
    _, Vs = eig_data(mul(inverse(g5, p), c5, p), k5, p)
    d1 = P1[0]  # identity element of H1 gives d1
    bR = mul(mul(mul(mul(d1, g2, p), R, p), g4, p), g5, p).reshape(2, 2)  # b(R) = d1 g2 R g4 d3, d3 = g5
    good = all((l @ bR @ v) % p != 0 for l in Ls for v in Vs)
    # middle exclusions: z in P3 with some l_i(b(z) v_j) = 0
    bz = mul(mul(np.broadcast_to(mul(d1, g2, p), P3.shape), P3, p), np.broadcast_to(mul(g4, g5, p), P3.shape), p)
    keep = np.ones(len(P3), dtype=bool)
    for l in Ls:
        for v in Vs:
            B = bz.reshape(-1, 2, 2)
            val = (l[None, :] @ B @ v[:, None]).ravel() % p
            keep &= val != 0
    # all words h1 b(z) h3 = x1 g2 x3 g4 x5 with x1 in P1 (x1 = h1 d1), x5 = (last pencil)
    A = mul(P1, np.broadcast_to(g2, P1.shape), p)  # x1 g2
    Bm = mul(P3, np.broadcast_to(g4, P3.shape), p)  # x3 g4
    res = {}
    for mode, mask in (("all", np.ones(len(P3), dtype=bool)), ("excl", keep)):
        AB = mul(A[:, None, :], Bm[mask][None, :, :], p).reshape(-1, 4)
        W = norm(mul(AB[:, None, :], P5[None, :, :], p).reshape(-1, 4), p)
        key = ((W[:, 0] * p + W[:, 1]) * p + W[:, 2]) * p + W[:, 3]
        _, cnt = np.unique(key, return_counts=True)
        res[mode] = int(cnt.max())
    return kinds, good, int((~keep).sum()), res


def main():
    p = int(sys.argv[1])
    T = int(sys.argv[2])
    rng = random.Random(341)
    nbad = 0
    worst_good = 0
    worst_all_good = 0
    max_excl = 0
    for t in range(T):
        kinds, good, nex, res = trial(rng, p)
        if not good:
            nbad += 1
            continue
        worst_good = max(worst_good, res["excl"])
        worst_all_good = max(worst_all_good, res["all"])
        max_excl = max(max_excl, nex)
    print(f"p={p} trials={T} bad-separator trials={nbad} "
          f"max fibre (good separators, after exclusions)={worst_good} "
          f"max fibre (good separators, no exclusion)={worst_all_good} max excluded middle elements={max_excl}")


if __name__ == "__main__":
    main()
