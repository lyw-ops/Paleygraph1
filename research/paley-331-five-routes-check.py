"""Finite checks for the R331 audit of the five GPT route proposals.

Audit report: research/claude-independent-audit-five-routes-331.md
Candidate:    research/gpt-five-routes-331.md

The script writes one JSON object per line to standard output and writes
no file.  Replay:

    .venv/bin/python -B research/paley-331-five-routes-check.py \
        | cmp - research/paley-331-five-routes-check.jsonl

Sections (field "check"):

  r1_*  Route 1.  Compression of T(x,y) = chi(x-y)/sqrt(p) to additive
        progressions.  Exact: the affine reduction (entrywise identity) and
        the square-order subfield line (all differences squares, so the
        compression is (J - I)/r with eigenvalue (r-1)/r).  binary64
        diagnostics: compression norms, the Fourier normalization of the
        quadratic form, the variation inequality and the block-average
        split for the top eigenvector.
  r2_*  Route 2.  Exact arithmetic in Q(sqrt p) (realified over Q) and Q:
        nullity of the column constraints of the ambient theta optimal
        face, feasibility and optimality of the canonical optimizer X_0,
        connectivity of the ambient nonedge graph, and exact local readouts
        L(X) on the four controls.
  r3_*  Route 3.  Exact enumeration: every map x -> u [x] + v mod s
        (primes) or the digit map (squares), for every target prime
        s = 1 mod 4 in [q/3, 2q/3] and both classes of u, tested on every
        edge of the local graph in both orientations.
  r4_*  Route 4.  Exact arithmetic in Q(omega), omega^3 = 1: Wigner
        functions of all one-qutrit stabilizer projectors (Gross's
        normalization) and the overlap formula.
  r5_*  Route 5.  Exact integer counts: C_A(u), the uncapped identity and
        the capped statistic for random sets, intervals, geometric
        progressions, subgroup samples, seeded local-search minimizers
        (primes 101, 401, 1009) and subfield-line controls (121, 361).

Floating-point values (binary64) are rounded to 6 decimals and are
diagnostics only.  All random choices use fixed seeds.
"""

import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import math
import random
import sys
from fractions import Fraction

import numpy as np


def emit(row):
    sys.stdout.write(json.dumps(row, sort_keys=True) + "\n")


def r6(x):
    return float(round(float(x), 6))


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def frac_str(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


# ------------------------------------------------------------------ fields

class Field:
    """F_q for q prime or q = r^2 (r an odd prime).

    Elements are indices 0..q-1.  For q = r^2 the index a + r*b stands for
    a + b*theta with theta^2 = nu, nu the least quadratic nonresidue mod r.
    Index b = 0 is the prime subfield F_r.
    """

    def __init__(self, q):
        self.q = q
        if is_prime(q):
            self.r, self.k = q, 1
            idx = np.arange(q)
            self.add = (idx[:, None] + idx[None, :]) % q
            self.mul = (idx[:, None] * idx[None, :]) % q
        else:
            r = int(round(math.isqrt(q)))
            assert r * r == q and is_prime(r)
            self.r, self.k = r, 2
            nu = next(t for t in range(2, r) if pow(t, (r - 1) // 2, r) == r - 1)
            self.nu = nu
            a = np.arange(q) % r
            b = np.arange(q) // r
            sa = (a[:, None] + a[None, :]) % r
            sb = (b[:, None] + b[None, :]) % r
            self.add = sa + r * sb
            ma = (a[:, None] * a[None, :] + nu * b[:, None] * b[None, :]) % r
            mb = (a[:, None] * b[None, :] + b[:, None] * a[None, :]) % r
            self.mul = ma + r * mb
        q = self.q
        self.neg = np.array([int(np.where(self.add[x] == 0)[0][0]) for x in range(q)])
        self.sub = self.add[:, self.neg]          # sub[x, y] = x - y
        diag = np.array([self.mul[x, x] for x in range(q)])
        sq = set(int(v) for v in diag[1:])
        self.chi = np.array([0] + [1 if x in sq else -1 for x in range(1, q)], dtype=np.int64)
        inv = np.zeros(q, dtype=np.int64)
        for x in range(1, q):
            inv[x] = int(np.where(self.mul[x] == 1)[0][0])
        self.inv = inv
        self.Q = [x for x in range(1, q) if self.chi[x] == 1]
        self.N = [x for x in range(1, q) if self.chi[x] == -1]


# ------------------------------------------------------- exact linear algebra

def rank_Q(rows):
    """Rank over Q of an integer matrix given as a list of lists."""
    M = [[Fraction(v) for v in row] for row in rows]
    if not M:
        return 0
    nr, nc = len(M), len(M[0])
    rank = 0
    col = 0
    for col in range(nc):
        piv = None
        for i in range(rank, nr):
            if M[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        pv = M[rank][col]
        for i in range(nr):
            if i != rank and M[i][col] != 0:
                f = M[i][col] / pv
                Mi, Mr = M[i], M[rank]
                for j in range(col, nc):
                    Mi[j] -= f * Mr[j]
        rank += 1
        if rank == nr:
            break
    return rank


# ================================================================== Route 1

def route1():
    # primes: compression norms at L = floor(p^(2/3)) and floor(sqrt p)
    for p in (101, 401, 1009, 4001, 10009):
        F_chi = np.zeros(p, dtype=np.int64)
        for x in range(1, p):
            F_chi[(x * x) % p] = 1
        chi = np.where(F_chi == 1, 1, -1)
        chi[0] = 0
        L23 = 1
        while (L23 + 1) ** 3 <= p * p:
            L23 += 1
        Lsq = math.isqrt(p)
        # exact affine reduction: progression {a + j d} has matrix chi(d) * T_[0,L)
        rng = random.Random(1000 + p)
        affine_ok = True
        idx = np.arange(L23)
        base = chi[(idx[:, None] - idx[None, :]) % p]
        for _ in range(5):
            a = rng.randrange(p)
            d = rng.randrange(1, p)
            pts = (a + idx * d) % p
            Mx = chi[(pts[:, None] - pts[None, :]) % p]
            if not np.array_equal(Mx, chi[d] * base):
                affine_ok = False
        norms = {}
        for name, L in (("L_sqrt", Lsq), ("L_23", L23)):
            ii = np.arange(L)
            M = chi[(ii[:, None] - ii[None, :]) % p].astype(float) / math.sqrt(p)
            w, V = np.linalg.eigh(M)
            k = int(np.argmax(np.abs(w)))
            norms[name] = (L, r6(abs(w[k])), w[k], V[:, k])
        L, nrm, lam, f = norms["L_23"][0], norms["L_23"][1], norms["L_23"][2], norms["L_23"][3]
        # Fourier normalization and variation for the top eigenvector
        fz = np.zeros(p)
        fz[:L] = f
        fh = np.fft.fft(fz) / math.sqrt(p)
        Fk = np.abs(fh) ** 2
        form = float(np.sum(chi * Fk))
        tv = float(np.sum(np.abs(np.roll(Fk, -1) - Fk)))
        tv_bound = 4 * math.pi * L / p
        h = 1
        while (h + 1) ** 10 <= p ** 3:
            h += 1           # h = floor(p^(3/10))
        starts = list(range(0, p - (p % h) - h + 1, h))
        blocks = [(s0, s0 + h) for s0 in starts]
        blocks[-1] = (blocks[-1][0], p)
        main = 0.0
        maxmean = 0.0
        for (s0, s1) in blocks:
            mass = float(np.sum(Fk[s0:s1]))
            mean = float(np.sum(chi[s0:s1])) / (s1 - s0)
            main += mass * mean
            maxmean = max(maxmean, abs(mean))
        maxlen = max(s1 - s0 for (s0, s1) in blocks)
        cs = np.concatenate([[0], np.cumsum(np.concatenate([chi, chi]))])
        allmean = float(np.max(np.abs(cs[h:h + p] - cs[0:p]))) / h
        emit({
            "check": "r1_prime_compression", "p": p,
            "L_sqrt": norms["L_sqrt"][0], "norm_L_sqrt": norms["L_sqrt"][1],
            "L_23": L, "norm_L_23": nrm,
            "two_sqrt_L_over_p": r6(2 * math.sqrt(L / p)),
            "affine_reduction_exact": affine_ok,
            "fourier_form_minus_eigenvalue": r6(abs(form - lam)),
            "fourier_mass": r6(np.sum(Fk)),
            "variation": r6(tv), "variation_bound_4piL_over_p": r6(tv_bound),
            "variation_ok": bool(tv <= tv_bound + 1e-12),
            "h": h, "max_block_len": maxlen,
            "block_split_error": r6(abs(form - main)),
            "block_split_error_bound": r6(maxlen * tv),
            "block_split_ok": bool(abs(form - main) <= maxlen * tv + 1e-12),
            "max_partition_block_mean": r6(maxmean),
            "max_interval_mean_len_h": r6(allmean),
            "level": "binary64 diagnostic except affine_reduction_exact"})
    # squares: the subfield line
    for q in (121, 361):
        Fq = Field(q)
        r = Fq.r
        line = list(range(r))           # F_r = {0, 1, ..., r-1}: progression of step 1
        allsq = all(Fq.chi[Fq.sub[x, y]] == 1 for x in line for y in line if x != y)
        w = Fq.N[0]
        dil = [int(Fq.mul[w, x]) for x in line]
        allnsq = all(Fq.chi[Fq.sub[x, y]] == -1 for x in dil for y in dil if x != y)
        L23 = 1
        while (L23 + 1) ** 3 <= q * q:
            L23 += 1
        M = np.array([[Fq.chi[Fq.sub[x, y]] for y in line] for x in line], dtype=float) / r
        top = float(np.max(np.linalg.eigvalsh(M)))
        emit({
            "check": "r1_square_line", "q": q, "r": r, "line_length": r,
            "q_two_thirds_floor": L23, "line_within_length": r <= L23,
            "all_line_differences_square_exact": bool(allsq),
            "compression_is_(J-I)/r_exact": bool(allsq),
            "line_eigenvalue_exact": frac_str(Fraction(r - 1, r)),
            "line_eigenvalue_binary64": r6(top),
            "nonsquare_dilate_all_differences_nonsquare_exact": bool(allnsq)})


# ================================================================== Route 2

def ambient_adj(F, orient):
    q = F.q
    s = 1 if orient == "ordinary" else -1
    A = (F.chi[F.sub] == s).astype(np.int64)
    np.fill_diagonal(A, 0)
    return A


def connected(adj):
    n = adj.shape[0]
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in np.nonzero(adj[x])[0]:
            y = int(y)
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def route2():
    # primes: realified Q(sqrt p) computation
    for p in (5, 13, 17):
        F = Field(p)
        for orient in ("ordinary", "reversed"):
            A = ambient_adj(F, orient)
            I = np.eye(p, dtype=np.int64)
            J = np.ones((p, p), dtype=np.int64)
            AN = J - I - A                      # ambient nonedges
            M0 = p * I - J                      # (1+s) W = M0 + s M1
            M1 = I + 2 * A - J
            nulls = []
            x0_ok = True
            for y in range(p):
                S = [y] + [x for x in range(p) if x != y and A[x, y] == 0]
                top = np.hstack([M0[:, S], p * M1[:, S]])
                bot = np.hstack([M1[:, S], M0[:, S]])
                Bm = np.vstack([top, bot]).tolist()
                nullQ = 2 * len(S) - rank_Q(Bm)
                assert nullQ % 2 == 0
                nulls.append(nullQ // 2)
                # column y of (1+s) p X_0 = g0 + s g1, g0 = e_y + 2 AN[:,y], g1 = e_y
                g0 = I[:, y] + 2 * AN[:, y]
                g1 = I[:, y]
                rat = M0 @ g0 + p * (M1 @ g1)
                irr = M1 @ g0 + M0 @ g1
                if np.any(rat != 0) or np.any(irr != 0):
                    x0_ok = False
                if np.any((g0 != 0) & (A[:, y] == 1)):
                    x0_ok = False
            # <J, X_0> = 1 + (p-1)/(1+s) = s exactly; trace = 1.
            # (p-1)/(1+s) = s - 1 since (s-1)(s+1) = p - 1.
            # local readout L(X_0) = 1 + 2 P (s-1) / (n (p-1)), P = ordered
            # nonadjacent pairs inside Q.
            Qs = F.Q
            n = len(Qs)
            P = sum(1 for x in Qs for y in Qs if x != y and A[x, y] == 0)
            c = Fraction(2 * P, n * (p - 1))
            La, Lb = 1 - c, c                   # L = La + Lb sqrt(p)
            if orient == "ordinary":
                pa, pb = Fraction(1, 2), Fraction(1, 2)
            else:
                pa, pb = Fraction(1, 2) + Fraction(2, p - 1), Fraction(1, 2) - Fraction(2, p - 1)
            emit({
                "check": "r2_prime_face", "p": p, "orientation": orient,
                "column_nullities": sorted(set(nulls)),
                "all_column_nullities_one": all(v == 1 for v in nulls),
                "X0_columns_in_face_and_supported": x0_ok,
                "nonedge_graph_connected": connected(AN),
                "L_X0": "%s + %s*sqrt(%d)" % (frac_str(La), frac_str(Lb), p),
                "L_X0_binary64": r6(float(La) + float(Lb) * math.sqrt(p)),
                "L_X0_matches_prediction": (La, Lb) == (pa, pb),
                "level": "exact (realified rank over Q)"})
    # squares: s = r integer
    for q in (9, 25):
        F = Field(q)
        r = F.r
        for orient in ("ordinary", "reversed"):
            A = ambient_adj(F, orient)
            I = np.eye(q, dtype=np.int64)
            J = np.ones((q, q), dtype=np.int64)
            AN = J - I - A
            M = (q * I - J) + r * (I + 2 * A - J)   # (1+r) W
            nulls = []
            for y in range(q):
                S = [y] + [x for x in range(q) if x != y and A[x, y] == 0]
                nulls.append(len(S) - rank_Q(M[:, S].tolist()))
            Qs = F.Q
            n = len(Qs)
            P = sum(1 for x in Qs for y in Qs if x != y and A[x, y] == 0)
            LX0 = 1 + Fraction(2 * P, n * (1 + r))
            # subfield witnesses: F_r (independent in the reversed ambient graph),
            # w F_r with w a nonsquare (independent in the ordinary ambient graph)
            line = list(range(r))
            w = F.N[0]
            dil = [int(F.mul[w, x]) for x in line]
            res = {}
            for name, Sset in (("F_r", line), ("w_F_r", dil)):
                indep = all(A[x, y] == 0 for x in Sset for y in Sset if x != y)
                inQ = [x for x in Sset if F.chi[x] == 1]
                if indep and len(Sset) == r:
                    # X = 1 1^T / r on Sset: trace 1, <J,X> = r = theta(P_q)
                    if inQ:
                        Lw = frac_str(Fraction(len(inQ) ** 2, r) / Fraction(len(inQ), r))
                    else:
                        Lw = "inadmissible (tr X_QQ = 0)"
                    res[name] = {"ambient_optimal": True, "L": Lw}
                else:
                    res[name] = {"ambient_optimal": False}
            emit({
                "check": "r2_square_face", "q": q, "orientation": orient,
                "column_nullities": sorted(set(nulls)),
                "L_X0_exact": frac_str(LX0),
                "local_ceiling": frac_str(Fraction(r + 1, 2)) if orient == "ordinary" else str(r - 1),
                "subfield_witnesses": res,
                "level": "exact (rank over Q)"})


# ================================================================== Route 3

def route3():
    for q in (101, 401, 121, 361):
        F = Field(q)
        prime = (F.k == 1)
        r = F.r
        if prime:
            enc = np.arange(q)
            enc_name = "least_residue"
        else:
            # basis (1, w') with w' the first nonsquare outside F_r
            wp = next(x for x in F.N if x >= r)
            a0, b0 = wp % r, wp // r
            binv = pow(b0, r - 2, r)
            enc = np.zeros(q, dtype=np.int64)
            for e in range(q):
                ea, eb = e % r, e // r
                bb = (eb * binv) % r
                aa = (ea - bb * a0) % r
                enc[e] = aa + r * bb
            enc_name = "digit_map a + r b"
        targets = [s for s in range(-(-q // 3), (2 * q) // 3 + 1) if is_prime(s) and s % 4 == 1]
        Qs = F.Q
        for orient in ("ordinary", "reversed"):
            sg = 1 if orient == "ordinary" else -1
            edges = [(x, y) for i, x in enumerate(Qs) for y in Qs[i + 1:]
                     if F.chi[F.sub[y, x]] == sg]
            ex = np.array([e[0] for e in edges])
            ey = np.array([e[1] for e in edges])
            dint = enc[ey] - enc[ex]
            homs = 0
            fails = []
            for s in targets:
                chis = np.zeros(s, dtype=np.int64)
                for t in range(1, s):
                    chis[(t * t) % s] = 1
                chis = np.where(chis == 1, 1, -1)
                chis[0] = 0
                nsq_s = next(t for t in range(2, s) if chis[t] == -1)
                for uclass, u in (("square", 1), ("nonsquare", nsq_s)):
                    img = (u * dint) % s
                    bad = np.nonzero(chis[img] != 1)[0]
                    if len(bad) == 0:
                        homs += 1
                    else:
                        j = int(bad[0])
                        kind = "collision" if img[j] == 0 else "wrong_sign"
                        fails.append([s, uclass, int(ex[j]), int(ey[j]), kind])
            row = {"check": "r3_maps", "q": q, "orientation": orient,
                   "encoding": enc_name, "target_primes": len(targets),
                   "maps_tested": 2 * len(targets), "edges": len(edges),
                   "homomorphisms_found": homs,
                   "first_failures_sample": fails[:4], "level": "exact"}
            if not prime:
                row["clique_obstruction_r_minus_1_gt_sqrt_2q_over_3"] = bool(3 * (r - 1) ** 2 > 2 * q)
            # mechanism for primes: signs of chi_s on short nonwrapping differences
            if prime:
                X = q // 16
                both = 0
                for s in targets:
                    signs = set()
                    for d in range(1, X + 1):
                        if F.chi[d] != sg:
                            continue
                        nonwrap = sum(1 for y in Qs if y + d < q and F.chi[y + d] == 1)
                        if nonwrap > 0:
                            signs.add(1 if pow(d, (s - 1) // 2, s) == 1 else -1)
                    if signs == {1, -1}:
                        both += 1
                row["short_difference_range"] = X
                row["targets_with_both_signs_on_short_differences"] = both
            emit(row)


# ================================================================== Route 4

class Cyc:
    """x + y*omega with omega^2 = -1 - omega, rational x, y."""
    __slots__ = ("x", "y")

    def __init__(self, x, y=0):
        self.x = Fraction(x)
        self.y = Fraction(y)

    def __add__(self, o):
        return Cyc(self.x + o.x, self.y + o.y)

    def __mul__(self, o):
        # (a + b w)(c + d w) = ac + (ad + bc) w + bd w^2, w^2 = -1 - w
        a, b, c, d = self.x, self.y, o.x, o.y
        return Cyc(a * c - b * d, a * d + b * c - b * d)

    def conj(self):
        # conj(w) = w^2 = -1 - w
        return Cyc(self.x - self.y, -self.y)

    def is_zero(self):
        return self.x == 0 and self.y == 0


def wpow(k):
    k %= 3
    return [Cyc(1), Cyc(0, 1), Cyc(-1, -1)][k]


def mat_mul(A, B):
    n = len(A)
    return [[sum((A[i][k] * B[k][j] for k in range(n)), Cyc(0)) for j in range(n)] for i in range(n)]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A))] for i in range(len(A))]


def mat_scale(A, c):
    return [[A[i][j] * c for j in range(len(A))] for i in range(len(A))]


def dagger(A):
    n = len(A)
    return [[A[j][i].conj() for j in range(n)] for i in range(n)]


def trace(A):
    return sum((A[i][i] for i in range(len(A))), Cyc(0))


def route4():
    d = 3
    I3 = [[Cyc(1 if i == j else 0) for j in range(d)] for i in range(d)]
    Xop = [[Cyc(1 if i == (j + 1) % d else 0) for j in range(d)] for i in range(d)]
    Zop = [[wpow(j) if i == j else Cyc(0) for j in range(d)] for i in range(d)]
    half = 2  # 2^{-1} mod 3

    def mpow(A, k):
        R = I3
        for _ in range(k % d):
            R = mat_mul(R, A)
        return R

    def weyl(qv, pv):
        # w(p, q) = omega^{-2^{-1} p q} Z^p X^q  (Gross's convention)
        return mat_scale(mat_mul(mpow(Zop, pv), mpow(Xop, qv)), wpow(-half * pv * qv))

    parity = [[Cyc(1 if i == (-j) % d else 0) for j in range(d)] for i in range(d)]
    pts = [(qv, pv) for qv in range(d) for pv in range(d)]
    Aop = {}
    for (qv, pv) in pts:
        w = weyl(qv, pv)
        Aop[(qv, pv)] = mat_mul(mat_mul(w, parity), dagger(w))

    def wigner(rho):
        out = {}
        for a in pts:
            t = trace(mat_mul(Aop[a], rho))
            assert t.y == 0
            out[a] = t.x / d
        return out

    states = []
    for v in [(1, 0), (0, 1), (1, 1), (1, 2)]:
        w = weyl(*v)
        for j in range(d):
            P = [[Cyc(0)] * d for _ in range(d)]
            Wt = I3
            for t in range(d):
                P = mat_add(P, mat_scale(Wt, wpow(-j * t)))
                Wt = mat_mul(Wt, w)
            P = mat_scale(P, Cyc(Fraction(1, d)))
            states.append(P)
    ok_proj = all(all((mat_mul(P, P)[i][j] + P[i][j] * Cyc(-1)).is_zero()
                      for i in range(d) for j in range(d)) for P in states)
    ok_rank1 = all(trace(P).x == 1 and trace(P).y == 0 for P in states)
    distinct = len({tuple((P[i][j].x, P[i][j].y) for i in range(d) for j in range(d)) for P in states})
    ops = states + [I3]
    Ws = [wigner(P) for P in ops]
    ok_indicator = True
    ok_affine = True
    for P, W in zip(ops, Ws):
        rank = trace(P).x
        supp = [a for a in pts if W[a] != 0]
        if any(W[a] not in (0, Fraction(1, d)) for a in pts) or len(supp) != rank * d:
            ok_indicator = False
        if rank == 1:
            a0 = supp[0]
            diffs = {((a[0] - a0[0]) % d, (a[1] - a0[1]) % d) for a in supp}
            closed = all(((x[0] + y[0]) % d, (x[1] + y[1]) % d) in diffs for x in diffs for y in diffs)
            if not closed:
                ok_affine = False
    ok_overlap = True
    ok_orth_disjoint = True
    for i, Pi in enumerate(ops):
        for j, Pj in enumerate(ops):
            t = trace(mat_mul(Pi, Pj))
            s = d * sum(Ws[i][a] * Ws[j][a] for a in pts)
            if t.y != 0 or t.x != s:
                ok_overlap = False
            disj = all(Ws[i][a] * Ws[j][a] == 0 for a in pts)
            if (t.x == 0) != disj:
                ok_orth_disjoint = False
    emit({"check": "r4_qutrit_wigner", "d": d, "stabilizer_states": len(states),
          "distinct_states": distinct, "all_rank_one_projectors": ok_proj and ok_rank1,
          "wigner_is_indicator_over_d": ok_indicator,
          "rank_one_support_is_affine_line": ok_affine,
          "overlap_tr_equals_d_sum_WW": ok_overlap,
          "orthogonal_iff_disjoint_supports": ok_orth_disjoint,
          "level": "exact (Q(omega))"})


# ================================================================== Route 5

def capped_stats(F, A, cap_mult=10):
    q = F.q
    A = np.array(A, dtype=np.int64)
    m = len(A)
    D = F.sub[A[:, None], A[None, :]]
    D = D[~np.eye(m, dtype=bool)]
    invD = F.inv[D]
    rat = F.mul[D[:, None], invD[None, :]].ravel()
    C = np.bincount(rat, minlength=q)
    nsq = (F.chi == -1)
    B = int(np.sum(F.chi[D] == -1))
    unc = int(np.sum(C[nsq]))
    cap = int(np.sum(np.minimum(C[nsq], cap_mult * m)))
    det_nsq = int(np.sum((C > 0) & nsq))
    return {"m": m, "B": B, "uncapped": unc, "identity_rhs": 2 * B * (m * (m - 1) - B),
            "capped": cap, "determined_nonsquare_directions": det_nsq}


def fast_capped(F, A, m, cap):
    A = np.asarray(A, dtype=np.int64)
    D = F.sub[A[:, None], A[None, :]]
    D = D[~np.eye(m, dtype=bool)]
    rat = F.mul[D[:, None], F.inv[D][None, :]].ravel()
    C = np.bincount(rat, minlength=F.q)
    return int(np.sum(np.minimum(C[F.nsq_mask], cap)))


def local_search(F, m, start, iters, seed):
    rng = random.Random(seed)
    cap = 10 * m
    cur = list(start)
    val = fast_capped(F, cur, m, cap)
    best, bestval = list(cur), val
    universe = list(range(F.q))
    for _ in range(iters):
        i = rng.randrange(m)
        cand = rng.choice(universe)
        if cand in cur:
            continue
        new = cur[:]
        new[i] = cand
        nv = fast_capped(F, new, m, cap)
        if nv <= val:
            cur, val = new, nv
            if val < bestval:
                best, bestval = list(cur), val
    return best, bestval


def greedy_near_clique(F, m, first, seed):
    """Greedy near-clique: add an element with the most good pairs to the
    current set, ties broken by a seeded random choice."""
    rng = random.Random(seed)
    S = [first]
    while len(S) < m:
        bestg, best = -1, []
        for x in range(F.q):
            if x in S:
                continue
            g = sum(1 for y in S if F.chi[F.sub[x, y]] == 1)
            if g > bestg:
                bestg, best = g, [x]
            elif g == bestg:
                best.append(x)
        S.append(rng.choice(best))
    return S


def route5():
    for q in (101, 401, 1009, 121, 361):
        F = Field(q)
        F.nsq_mask = (F.chi == -1)
        m = (99 * math.isqrt(q * 10000)) // 10000  # floor(0.99 sqrt q)
        while (100 * (m + 1)) ** 2 <= 99 * 99 * q:
            m += 1
        while (100 * m) ** 2 > 99 * 99 * q:
            m -= 1
        target = 2 * m ** 3
        sets = []
        rng = random.Random(7 * q)
        for sd in range(5):
            sets.append(("random_%d" % sd, sorted(rng.sample(range(q), m))))
        if F.k == 1:
            p = q
            sets.append(("interval", list(range(m))))
            g = next(t for t in range(2, p)
                     if all(pow(t, (p - 1) // ell, p) != 1 for ell in range(2, p) if (p - 1) % ell == 0 and is_prime(ell)))
            sets.append(("geometric_progression", [pow(g, k, p) for k in range(m)]))
            order = next(o for o in range(m, p) if (p - 1) % o == 0)
            sub = sorted(pow(g, k * ((p - 1) // order), p) for k in range(order))
            sets.append(("subgroup_order_%d_first_m" % order, sub[:m]))
        else:
            r = F.r
            line = list(range(r))[:m]
            w = F.N[0]
            sets.append(("subfield_line", line))
            sets.append(("nonsquare_dilate_of_line", [int(F.mul[w, x]) for x in line]))
        for name, A in sets:
            st = capped_stats(F, A)
            st.update({"check": "r5_capped", "q": q, "family": name,
                       "two_m_cubed": target, "capped_over_m_cubed": r6(st["capped"] / m ** 3),
                       "passes": st["capped"] > target,
                       "identity_holds": st["uncapped"] == st["identity_rhs"],
                       "level": "exact"})
            emit(st)
        if F.k == 1:
            iters = {101: 6000, 401: 3000, 1009: 1500}[q]
            starts = [("greedy_near_clique", greedy_near_clique(F, m, 0, seed=17 * q)),
                      ("random_start", sorted(random.Random(11 * q).sample(range(q), m)))]
            for name, st0 in starts:
                best, bv = local_search(F, m, st0, iters, seed=13 * q + len(name))
                st = capped_stats(F, best)
                assert st["capped"] == bv
                st.update({"check": "r5_local_search_min", "q": q, "start": name,
                           "iterations": iters, "two_m_cubed": target,
                           "capped_over_m_cubed": r6(bv / m ** 3),
                           "passes": bv > target,
                           "identity_holds": st["uncapped"] == st["identity_rhs"],
                           "set": sorted(int(x) for x in best),
                           "level": "exact counts; seeded heuristic search (upper bound on the minimum only)"})
                emit(st)


def main():
    emit({"check": "header", "script": "research/paley-331-five-routes-check.py",
          "audit": "research/claude-independent-audit-five-routes-331.md"})
    route1()
    route2()
    route3()
    route4()
    route5()


if __name__ == "__main__":
    main()
