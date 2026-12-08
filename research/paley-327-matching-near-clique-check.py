"""R327 checker: matching bad graphs (statement M1) and the certified forced-vanishing scheme.

All arithmetic is exact (integers modulo a prime). One seeded pseudo-random
generator supplies abstract point sets; nothing else is random.

Row kinds written to stdout as JSON lines:

  exhaustive     Exact maximum size M(p) of a set A in F_p whose bad graph has
                 maximum degree at most 1, by complete search (0 in A without
                 loss of generality), next to the exact clique number.
  theoremA_real  Theorem A of the report checked on genuine sets whose bad
                 graph is a perfect matching: rank bound, exact vanishing
                 orders of F at every point, nonvanishing of F.
  rank_frontier  Abstract point sets (positions only, no residue pattern):
                 dimension of the solution space of the identities, compared
                 with the counting bound n*D - (kappa^2 - 1).
  nv_test        Abstract point sets in the uncertified regime (identity range
                 equal to the multiplicity): dimension of the solution space S
                 and of its part on which F is identically zero.
  pade           Lemma P of the report (perfectness of the local system) on
                 seeded instances.

Replay (about two and a half minutes):
  OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
    .venv/bin/python -B research/paley-327-matching-near-clique-check.py \
    > research/paley-327-matching-near-clique-check.jsonl
"""
import json
import math
import random
import sys

import numpy as np


def emit(row):
    print(json.dumps(row, sort_keys=True))
    sys.stdout.flush()


# ---------------------------------------------------------------- field tools

def squares(p):
    sq = [False] * p
    for x in range(1, p):
        sq[x * x % p] = True
    return sq


def masks(p):
    sq = squares(p)
    good = [0] * p
    bad = [0] * p
    for x in range(p):
        g = b = 0
        for y in range(p):
            if y == x:
                continue
            if sq[(x - y) % p]:
                g |= 1 << y
            else:
                b |= 1 << y
        good[x] = g
        bad[x] = b
    return good, bad


def popcount(x):
    return bin(x).count("1")


def max_matching_set(p, want_perfect_size=None):
    """Complete search over sets containing 0 whose bad graph has max degree <= 1.

    C0: candidates with no bad neighbour among the chosen points.
    C1: candidates with exactly one bad neighbour among the chosen points,
        that neighbour being still unmatched.
    If want_perfect_size is given, return the first set of that size in which
    every point has exactly one bad neighbour (lexicographic search order).
    """
    good, bad = masks(p)
    full = (1 << p) - 1
    best = [0, 0, 0]
    found = []

    def rec(chosen, free, c0_all, c1_all, size, last):
        if found:
            return
        if want_perfect_size is None:
            if size > best[0]:
                best[0], best[1], best[2] = size, chosen, free
        elif size == want_perfect_size:
            if free == 0:
                found.append(chosen)
            return
        hi = full ^ ((1 << (last + 1)) - 1)
        c0 = c0_all & hi
        c1 = c1_all & hi
        cand = c0 | c1
        if want_perfect_size is None:
            if size + popcount(cand) <= best[0]:
                return
        elif size + popcount(cand) < want_perfect_size:
            return
        while cand:
            x = (cand & -cand).bit_length() - 1
            cand &= cand - 1
            bit = 1 << x
            if c0 & bit:
                rec(chosen | bit, free | bit, c0_all & good[x],
                    (c1_all & good[x]) | (c0_all & bad[x]), size + 1, x)
            else:
                cm = bad[x] & free
                c = cm.bit_length() - 1
                rec(chosen | bit, free & ~cm, c0_all & good[x],
                    c1_all & good[x] & good[c], size + 1, x)
            if found:
                return
            if want_perfect_size is None and size + 1 + popcount(cand) <= best[0]:
                return

    rec(1, 1, good[0], bad[0], 1, 0)
    if want_perfect_size is not None:
        if not found:
            return None
        return [i for i in range(p) if found[0] >> i & 1]
    return best[0], [i for i in range(p) if best[1] >> i & 1], popcount(best[2])


def clique_number(p):
    good, _ = masks(p)
    best = [0]

    def rec(cand, size, last):
        if size > best[0]:
            best[0] = size
        cand &= ~((1 << (last + 1)) - 1)
        while cand:
            if size + popcount(cand) <= best[0]:
                return
            x = (cand & -cand).bit_length() - 1
            cand &= cand - 1
            rec(cand & good[x], size + 1, x)

    rec(good[0], 1, 0)
    return best[0]


# ------------------------------------------------------- linear algebra mod p

def rref_mod(mat, p):
    """Row reduce a copy of mat modulo p. Returns (reduced matrix, pivot columns)."""
    a = np.array(mat, dtype=np.int64) % p
    rows, cols = a.shape
    pivots = []
    r = 0
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(a[r:, c])[0]
        if nz.size == 0:
            continue
        piv = r + int(nz[0])
        if piv != r:
            a[[r, piv]] = a[[piv, r]]
        inv = pow(int(a[r, c]), p - 2, p)
        a[r] = (a[r] * inv) % p
        col = a[:, c].copy()
        col[r] = 0
        idx = np.nonzero(col)[0]
        if idx.size:
            a[idx] = (a[idx] - np.outer(col[idx], a[r])) % p
        pivots.append(c)
        r += 1
    return a, pivots


def rank_mod(mat, p):
    if mat.size == 0:
        return 0
    return len(rref_mod(mat, p)[1])


def nullspace_mod(mat, p):
    """Basis of {x : mat x = 0} modulo p, as rows of an int64 array."""
    rows, cols = mat.shape
    red, pivots = rref_mod(mat, p)
    free = [c for c in range(cols) if c not in set(pivots)]
    basis = np.zeros((len(free), cols), dtype=np.int64)
    for i, f in enumerate(free):
        basis[i, f] = 1
        for r, c in enumerate(pivots):
            basis[i, c] = (-red[r, f]) % p
    return basis


def binom_table(nmax, p):
    t = np.zeros((nmax + 1, nmax + 1), dtype=np.int64)
    for i in range(nmax + 1):
        t[i, 0] = 1
        for j in range(1, i + 1):
            t[i, j] = (t[i - 1, j - 1] + t[i - 1, j]) % p
    return t


def shift_matrix(a, size, binom, p):
    """T[r, l] = coefficient of t^r in (t - a)^l, for r, l < size."""
    t = np.zeros((size, size), dtype=np.int64)
    pw = [1] * size
    for i in range(1, size):
        pw[i] = pw[i - 1] * (-a) % p
    for l in range(size):
        for r in range(l + 1):
            t[r, l] = binom[l, r] * pw[l - r] % p
    return t


def polymul(x, y, p):
    return np.convolve(x.astype(object), y.astype(object)) % p


def falling(x, k, p):
    v = 1
    for i in range(k):
        v = v * ((x - i) % p) % p
    return v


def taylor_at(poly, b, count, binom, p):
    """First `count` Taylor coefficients of poly (object array, low to high) at b."""
    deg = len(poly) - 1
    out = []
    pw = [1] * (deg + 1)
    for i in range(1, deg + 1):
        pw[i] = pw[i - 1] * b % p
    for l in range(count):
        s = 0
        for r in range(l, deg + 1):
            if poly[r]:
                s += int(poly[r]) * int(binom[r, l]) * pw[r - l]
        out.append(s % p)
    return out


def order_at(poly, b, cap, binom, p):
    tc = taylor_at(poly, b, cap, binom, p)
    for i, v in enumerate(tc):
        if v:
            return i
    return cap


# ------------------------------------------------------------ the scheme

class Scheme:
    """G_a = (t-a)^sigma (t-a')^m g_a, deg g_a < D; identities R_k = 0, 1 <= k < kappa.

    Requires kappa <= sigma. Unknown index: (position of a) * D + i for the
    basis element (t-a)^(sigma+i) (t-a')^m.
    """

    def __init__(self, p, pts, partner, m, D, sigma, kappa):
        assert kappa <= sigma
        self.p, self.pts, self.partner = p, pts, partner
        self.m, self.D, self.sigma, self.kappa = m, D, sigma, kappa
        self.d = (p - 1) // 2
        self.L = sigma + m + D          # deg G_a < L
        self.n = len(pts)
        self.binom = binom_table(self.d + self.L + 1, p)
        self.T = {a: shift_matrix(a, self.L, self.binom, p) for a in pts}
        # gamma[(a, i)] : coefficients of the basis element in powers of (t - a)
        self.gamma = {}
        for a in pts:
            u = (a - partner[a]) % p
            for i in range(D):
                g = np.zeros(self.L, dtype=np.int64)
                for l in range(m + 1):
                    g[sigma + i + l] = int(self.binom[m, l]) * pow(u, m - l, p) % p
                self.gamma[(a, i)] = g

    def identity_matrix(self):
        p, d, L = self.p, self.d, self.L
        blocks = []
        for k in range(1, self.kappa):
            w = np.zeros(L, dtype=np.int64)
            for j in range(k, L):
                w[j] = (falling(d + j, k, p) - falling(j, k, p)) % p
            block = np.zeros((L, self.n * self.D), dtype=np.int64)
            for ia, a in enumerate(self.pts):
                for i in range(self.D):
                    g = self.gamma[(a, i)]
                    c = np.zeros(L, dtype=np.int64)
                    c[: L - k] = (g[k:] * w[k:]) % p      # powers of (t-a)
                    block[:, ia * self.D + i] = (self.T[a] @ c) % p
            blocks.append(block)
        if not blocks:
            return np.zeros((0, self.n * self.D), dtype=np.int64)
        mat = np.vstack(blocks)
        return mat[np.any(mat != 0, axis=1)]

    def G_monomial(self, vec, a_index):
        a = self.pts[a_index]
        g = np.zeros(self.L, dtype=np.int64)
        for i in range(self.D):
            g = (g + int(vec[a_index * self.D + i]) * self.gamma[(a, i)]) % self.p
        return (self.T[a] @ g) % self.p

    def F_matrix(self):
        """Matrix of the linear map (unknowns) -> F = sum_a G_a ((t-a)^d - 1)."""
        p, d, L = self.p, self.d, self.L
        out = np.zeros((d + L, self.n * self.D), dtype=np.int64)
        for ia, a in enumerate(self.pts):
            pw = np.array([int(self.binom[d, r]) * pow(-a, d - r, p) % p
                           for r in range(d + 1)], dtype=object)
            for i in range(self.D):
                gm = (self.T[a] @ self.gamma[(a, i)]) % p
                f = polymul(gm, pw, p)
                f[:L] = (f[:L] - gm) % p
                out[:, ia * self.D + i] = np.array([int(v) for v in f], dtype=np.int64)
        return out


def rank_bound(Lam, kappa):
    """Counting bound for the identities R_k = 0, 1 <= k < kappa, levels kappa..kappa+Lam-1."""
    total = 0
    for i in range(1, kappa + Lam):
        eqs = min(i, kappa - 1)
        unk = Lam if i <= kappa else kappa + Lam - i
        total += min(eqs, unk)
    return total


# ------------------------------------------------------------------- rows

def part_exhaustive():
    primes = [p for p in range(5, 242) if p % 4 == 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))]
    for p in primes:
        size, A, unmatched = max_matching_set(p)
        emit({"kind": "exhaustive", "p": p, "clique_number": clique_number(p),
              "max_matching_set": size, "ratio_to_sqrt_p": round(size / math.sqrt(p), 4),
              "witness": A, "witness_unmatched_points": unmatched,
              "hanson_petridis_K_p": round((1 + math.sqrt(2 * p - 1)) / 2, 4),
              "second_moment_bound": round(math.sqrt(p) + 3, 4)})


def partner_map(p, A):
    sq = squares(p)
    partner = {}
    for a in A:
        nb = [b for b in A if b != a and not sq[(a - b) % p]]
        assert len(nb) == 1, "bad graph is not a perfect matching"
        partner[a] = nb[0]
    return partner


def part_theoremA():
    plans = [(97, 8, [(1, 1), (1, 2), (2, 2)]),
             (193, 10, [(1, 1), (2, 2), (2, 3), (2, 4)])]
    for p, n, params in plans:
        A = max_matching_set(p, want_perfect_size=n)
        if A is None:
            emit({"kind": "theoremA_real", "p": p, "n": n, "found": False})
            continue
        partner = partner_map(p, A)
        for m, D in params:
            kappa = m + D
            sch = Scheme(p, A, partner, m, D, kappa, kappa)
            mat = sch.identity_matrix()
            rk = rank_mod(mat, p)
            ns = nullspace_mod(mat, p)
            Fm = sch.F_matrix()
            vectors = [ns[i] for i in range(len(ns))]
            if len(ns) > 1:
                vectors.append(ns.sum(axis=0) % p)
            ok_order = True
            ok_nonzero = True
            max_deg = -1
            min_order = None
            for v in vectors:
                F = (Fm @ v) % p
                F = np.array([int(x) for x in F], dtype=object)
                nzF = [i for i in range(len(F)) if F[i]]
                if not nzF:
                    ok_nonzero = False
                    continue
                max_deg = max(max_deg, nzF[-1])
                for ib, b in enumerate(A):
                    ibp = A.index(partner[b])
                    Gp = np.array([int(x) for x in sch.G_monomial(v, ibp)], dtype=object)
                    mu = order_at(Gp, b, kappa, sch.binom, p)   # min(ord_b G_{b'}, kappa)
                    oF = order_at(F, b, kappa, sch.binom, p)    # min(ord_b F, kappa)
                    if oF != mu:
                        ok_order = False
                    min_order = oF if min_order is None else min(min_order, oF)
            emit({"kind": "theoremA_real", "p": p, "n": n, "A": A, "m": m, "D": D, "kappa": kappa,
                  "unknowns": n * D, "identity_rank": rk, "rank_bound_kappa2_minus_1": kappa * kappa - 1,
                  "rank_within_bound": rk <= kappa * kappa - 1,
                  "solution_dim": int(len(ns)), "vectors_tested": len(vectors),
                  "all_F_nonzero": ok_nonzero,
                  "order_of_F_equals_partner_order_at_every_point": ok_order,
                  "min_order_of_F_over_points": min_order,
                  "max_deg_F": max_deg, "degree_bound_d_plus_2kappa_minus_1": (p - 1) // 2 + 2 * kappa - 1})


def abstract_set(p, n, seed):
    rng = random.Random(seed)
    pts = rng.sample(range(p), n)
    partner = {}
    for i in range(0, n, 2):
        partner[pts[i]] = pts[i + 1]
        partner[pts[i + 1]] = pts[i]
    return pts, partner


def part_rank_frontier():
    p = 1009
    plans = []
    for m in (1, 2, 3, 4):
        for n in (4 * m - 2, 4 * m, 4 * m + 2):
            if n >= 2:
                plans.append((m, m, n))
    plans += [(3, 2, 12), (3, 2, 14), (2, 3, 12), (2, 3, 14), (4, 2, 18), (4, 2, 20)]
    for m, D, n in plans:
        kappa = m + D
        pts, partner = abstract_set(p, n, 327000 + 100 * m + 10 * D + n)
        sch = Scheme(p, pts, partner, m, D, kappa, kappa)
        rk = rank_mod(sch.identity_matrix(), p)
        emit({"kind": "rank_frontier", "p": p, "n": n, "m": m, "D": D, "kappa": kappa,
              "unknowns": n * D, "identity_rank": rk,
              "counting_bound": rank_bound(m + D, kappa),
              "solution_dim": n * D - rk,
              "predicted_dim_from_count": max(0, n * D - rank_bound(m + D, kappa)),
              "theorem_condition_nD_ge_kappa2": n * D >= kappa * kappa})


def structured_sets(p, n, seed):
    out = []
    pts, partner = abstract_set(p, n, seed)
    out.append(("seeded_random", pts, partner))
    pts = list(range(n))
    out.append(("interval_matched_by_half_shift", pts,
                {x: (x + n // 2) % n for x in pts}))
    out.append(("interval_matched_neighbours", pts, {x: x ^ 1 for x in pts}))
    pts = [(x - n // 2) % p for x in range(n + 1) if x != n // 2]
    out.append(("symmetric_interval_matched_by_negation", pts, {x: (-x) % p for x in pts}))
    g = next(x for x in range(2, p) if len({pow(x, e, p) for e in range(p - 1)}) == p - 1)
    pts = [pow(g, e, p) for e in range(n)]
    out.append(("geometric_progression_matched_neighbours", pts,
                {pts[i]: pts[i ^ 1] for i in range(n)}))
    return out


def part_nv():
    plans = [(101, 12, 8, 13, None), (101, 12, 9, 26, None), (197, 16, 11, 21, None),
             (1009, 28, 23, 89, ("seeded_random", "interval_matched_by_half_shift"))]
    for p, n, m, D, only in plans:
        d = (p - 1) // 2
        for name, pts, partner in structured_sets(p, n, 327500 + p + n):
            if only is not None and name not in only:
                continue
            sch = Scheme(p, pts, partner, m, D, m, m)
            ns = nullspace_mod(sch.identity_matrix(), p)
            Fm = sch.F_matrix()
            images = (Fm @ ns.T) % p if len(ns) else np.zeros((1, 0), dtype=np.int64)
            rkF = rank_mod(images.T, p) if len(ns) else 0
            emit({"kind": "nv_test", "p": p, "n": n, "m": m, "D": D, "configuration": name,
                  "n_over_sqrt_p": round(n / math.sqrt(p), 4),
                  "unknowns": n * D, "degree_bound_N": d + 2 * m + D,
                  "n_times_m": n * m, "zeros_would_exceed_degree": n * m >= d + 2 * m + D,
                  "parametrization_injective_possible": n * D <= d + 2 * m + D,
                  "counting_bound_on_rank": rank_bound(m + D, m),
                  "solution_dim": int(len(ns)),
                  "dim_of_solutions_with_F_identically_zero": int(len(ns)) - rkF,
                  "some_solution_has_F_nonzero": rkF > 0})


def part_pade():
    rng = random.Random(327900)
    mismatches = 0
    cases = 0
    for p in (101, 197):
        d = (p - 1) // 2
        for _ in range(40):
            delta = rng.randint(1, 4)
            pts = rng.sample(range(p), delta + 1)
            b, shifts = pts[0], pts[1:]
            degs = [rng.randint(1, 5) for _ in shifts]
            e = d + rng.randint(0, 6)
            rho = rng.randint(1, sum(degs) + 3)
            size = e + max(degs) + 1
            binom = binom_table(size, p)
            cols = []
            for a, E in zip(shifts, degs):
                for i in range(E):
                    # (t-a)^(e+i) expanded at b: coefficient of (t-b)^l is binom(e+i,l)(b-a)^(e+i-l)
                    cols.append([int(binom[e + i, l]) * pow(b - a, e + i - l, p) % p for l in range(rho)])
            mat = np.array(cols, dtype=np.int64).T
            nullity = sum(degs) - rank_mod(mat, p)
            cases += 1
            if nullity != max(0, sum(degs) - rho):
                mismatches += 1
    emit({"kind": "pade", "cases": cases, "mismatches_with_max_0_sumE_minus_rho": mismatches})


def main():
    part_exhaustive()
    part_theoremA()
    part_rank_frontier()
    part_nv()
    part_pade()


if __name__ == "__main__":
    main()
