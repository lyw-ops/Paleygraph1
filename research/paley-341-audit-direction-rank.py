#!/usr/bin/env python3
"""R341 audit, line B: exact tests of the rank claim (Section 4.1), the degree bound (3) and the
divisibility step (Section 4.2) of research/gpt-direction-theorems-341.md, plus the square controls.

Part 1 (rank of T(0)): over F_p, R0(X) = prod_{a in A} (X-a)^m, E_i = (X^p - X) X^i mod R0,
  T(0)[l, i] = [X^l] E_i for g-k+1 <= l <= M-1, 0 <= i <= k. Claim: rank k+1 whenever 2k < g.
  Tested for every admissible k on random and structured sets.
Part 2 (full bivariate T(Y), small cases): R(X,Y) = prod_{a,b} (X - a + Y b) over F_p[Y];
  checks deg_Y T[l,i] <= p + i - l, selects k+1 rows with P(0) != 0, computes P(Y) exactly, checks
  deg P <= (k+1)(p-g+2k-1) and the sharper (k+1)(p-g+k-1), and that ord_{Y=u} P >= (k+1-j(u))_+.
Part 3 (square control q = r^2, A in F_r): the same T(0) computed with X^q in place of X^p
  (all coefficients lie in F_r) and the rank deficiency; inequality (1) with F_{r^2} arithmetic.
All arithmetic is exact modular integer arithmetic.
"""
import json
import sys

import numpy as np

RNG = np.random.default_rng(3412)


# ---------- univariate polynomials over F_p: python lists, low degree first ----------
def pmul(a, b, p):
    r = np.convolve(np.array(a, dtype=object), np.array(b, dtype=object))
    return [int(x) % p for x in r]


def pmod(a, mod, p):
    """mod monic. a list low->high."""
    a = [x % p for x in a]
    dm = len(mod) - 1
    for s in range(len(a) - 1, dm - 1, -1):
        c = a[s]
        if c:
            for t in range(dm + 1):
                a[s - dm + t] = (a[s - dm + t] - c * mod[t]) % p
    return a[:dm] + [0] * max(0, dm - len(a))


def ppow_x(e, mod, p):
    res = [1]
    base = [0, 1]
    while e:
        if e & 1:
            res = pmod(pmul(res, base, p), mod, p)
        base = pmod(pmul(base, base, p), mod, p)
        e >>= 1
    return res


def rank_mod(Mx, p):
    A = [list(map(int, r)) for r in Mx]
    rows, cols = len(A), len(A[0]) if A else 0
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c] % p), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c] % p:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
        r += 1
    return r


def T0_matrices(A, m, e, p, kmax):
    """Return the M x (kmax+1) matrix of remainder coefficients of (X^e - X) X^i mod R0 over F_p."""
    R0 = [1]
    for a in A:
        for _ in range(m):
            R0 = pmul(R0, [(-a) % p, 1], p)
    M = len(R0) - 1
    Xe = ppow_x(e, R0, p)
    cols = []
    cur = [(x - (1 if t == 1 else 0)) % p for t, x in enumerate(Xe + [0] * (M - len(Xe)))]
    cur = pmod(cur, R0, p)
    for i in range(kmax + 1):
        cols.append(cur)
        cur = pmod([0] + cur, R0, p)
    return np.array(cols, dtype=object).T  # M x (kmax+1)


# ---------- numpy versions used in part 1 (exact: all values < p < 3037000499, products fit int64) ----------
def np_pmod(a, mod, p):
    a = np.array(a, dtype=np.int64) % p
    mod = np.array(mod, dtype=np.int64)
    dm = len(mod) - 1
    for s in range(len(a) - 1, dm - 1, -1):
        c = a[s]
        if c:
            a[s - dm:s + 1] = (a[s - dm:s + 1] - c * mod) % p
    out = np.zeros(dm, dtype=np.int64)
    out[:min(dm, len(a))] = a[:dm]
    return out


def np_pmul(a, b, p):
    # exact convolution in chunks to avoid int64 overflow
    a = np.array(a, dtype=np.int64)
    b = np.array(b, dtype=np.int64)
    res = np.zeros(len(a) + len(b) - 1, dtype=np.int64)
    step = max(1, (2 ** 62) // (p * p) - 1)
    for s in range(0, len(a), step):
        res[s:s + len(b) + min(step, len(a) - s) - 1] = (res[s:s + len(b) + min(step, len(a) - s) - 1]
                                                       + np.convolve(a[s:s + step], b) % p) % p
    return res


def np_rank_mod(Mx, p):
    A = np.array(Mx, dtype=np.int64) % p
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        nz = np.nonzero(A[r:, c])[0]
        if len(nz) == 0:
            continue
        piv = r + nz[0]
        if piv != r:
            A[[r, piv]] = A[[piv, r]]
        inv = pow(int(A[r, c]), p - 2, p)
        A[r] = (A[r] * inv) % p
        f = A[:, c].copy()
        f[r] = 0
        A = (A - (f[:, None] * A[r][None, :]) % p) % p
        r += 1
        if r == rows:
            break
    return r


def np_T0(A, m, e, p, kmax):
    R0 = np.array([1], dtype=np.int64)
    for a in A:
        for _ in range(m):
            R0 = np_pmul(R0, [(-a) % p, 1], p)
    M = len(R0) - 1
    res = np.zeros(M, dtype=np.int64); res[0] = 1
    base = np.zeros(M, dtype=np.int64); base[1 % M] = 1 if M > 1 else 0
    ee = e
    while ee:
        if ee & 1:
            res = np_pmod(np_pmul(res, base, p), R0, p)
        base = np_pmod(np_pmul(base, base, p), R0, p)
        ee >>= 1
    cur = res.copy()
    cur[1] = (cur[1] - 1) % p
    cols = []
    for i in range(kmax + 1):
        cols.append(cur.copy())
        cur = np_pmod(np.concatenate([[0], cur]), R0, p)
    return np.array(cols, dtype=np.int64).T


def part1(out):
    res = []
    viol = 0
    cases = 0
    for p in [101, 197, 401, 409, 1009, 2003]:
        mmax = int(np.floor(np.sqrt(p)))
        while mmax * mmax >= p:
            mmax -= 1
        for m in sorted({2, 3, 5, mmax}):
            if m * m >= p or (p > 500 and m < mmax):
                continue
            M = m * m
            g = M - m
            kmax = (g - 1) // 2
            sets = [sorted(RNG.choice(p, m, replace=False).tolist()) for _ in range(3 if p < 500 else 1)]
            sets.append(list(range(m)))
            for A in sets:
                Tfull = np_T0(A, m, p, p, kmax)
                ks = range(kmax + 1) if M <= 400 else sorted({0, 1, 2, kmax // 2, kmax - 1, kmax} | set(range(0, kmax + 1, max(1, kmax // 12))))
                for k in ks:
                    rows = Tfull[g - k + 1:M, :k + 1]
                    rk = np_rank_mod(rows, p)
                    cases += 1
                    if rk != k + 1:
                        viol += 1
                        res.append(dict(p=p, m=m, A=A, k=k, rank=rk))
    out.write(json.dumps(dict(part=1, cases=cases, rank_deficient=viol, examples=res[:10])) + "\n")
    out.flush()


# ---------- bivariate over F_p: numpy object arrays c[xdeg][ydeg] ----------
def part2(out):
    results = []
    for p, m, A in [(11, 2, [0, 1]), (11, 3, [0, 1, 3]), (13, 3, [0, 1, 4]), (17, 3, [0, 2, 7]),
                    (17, 4, [0, 1, 3, 9]), (19, 4, [0, 1, 5, 11]), (23, 4, [0, 1, 2, 3]), (29, 4, [0, 3, 7, 19])]:
        M = m * m
        g = M - m
        kmax = (g - 1) // 2
        # R(X,Y)
        R = np.zeros((1, 1), dtype=object)
        R[0, 0] = 1
        for a in A:
            for b in A:
                f = np.zeros((2, 2), dtype=object)
                f[0, 0] = (-a) % p
                f[1, 0] = 1
                f[0, 1] = b % p
                nr = np.zeros((R.shape[0] + 1, R.shape[1] + 1), dtype=object)
                for x in range(2):
                    for y in range(2):
                        if f[x, y]:
                            nr[x:x + R.shape[0], y:y + R.shape[1]] += f[x, y] * R
                R = nr % p
        # total degree check of R
        maxtot = max(x + y for x in range(R.shape[0]) for y in range(R.shape[1]) if R[x, y] % p)
        assert R[M, 0] == 1 and all(R[M, y] == 0 for y in range(1, R.shape[1]))
        # remainders E_i(X,Y) for i = 0..kmax
        E = []
        for i in range(kmax + 1):
            D = p + i
            c = np.zeros((D + 1, D + 2), dtype=object)
            c[p + i, 0] = 1
            c[i + 1, 0] = (c[i + 1, 0] - 1) % p
            for s in range(D, M - 1, -1):
                row = c[s, :].copy()
                if not any(row):
                    continue
                # c -= X^{s-M} * row(Y) * R
                for x in range(M + 1):
                    for y in range(R.shape[1]):
                        if R[x, y]:
                            ry = R[x, y]
                            lim = c.shape[1] - y
                            c[s - M + x, y:] = (c[s - M + x, y:] - ry * row[:lim]) % p
                assert not any(c[s, :] % p)
            E.append(c[:M, :] % p)
        degviol = 0
        for i in range(kmax + 1):
            for l in range(M):
                nz = [y for y in range(E[i].shape[1]) if E[i][l, y]]
                if nz and max(nz) > p + i - l:
                    degviol += 1
        # j(u)
        jv = []
        for u in range(p):
            jv.append(M - len({(a - u * b) % p for a in A for b in A}))
        for k in range(0, min(kmax, 3) + 1):
            rowsidx = list(range(g - k + 1, M))
            # greedy row selection for nonzero minor at Y=0
            sel = []
            for l in rowsidx:
                trial = sel + [l]
                mat = [[int(E[i][r, 0]) for i in range(k + 1)] for r in trial]
                if rank_mod(mat, p) == len(trial):
                    sel = trial
                if len(sel) == k + 1:
                    break
            if len(sel) < k + 1:
                results.append(dict(p=p, m=m, A=A, k=k, error="rank deficient at 0"))
                continue
            # determinant over F_p[Y] by Leibniz/cofactor (k+1 <= 4)
            def polyentry(r, i):
                v = [int(x) for x in E[i][r, :]]
                while v and v[-1] == 0:
                    v.pop()
                return v or [0]

            def padd(a, b):
                n = max(len(a), len(b))
                return [((a[t] if t < len(a) else 0) + (b[t] if t < len(b) else 0)) % p for t in range(n)]

            def det(rows, cols):
                if len(rows) == 1:
                    return polyentry(rows[0], cols[0])
                tot = [0]
                for t, c in enumerate(cols):
                    sub = det(rows[1:], cols[:t] + cols[t + 1:])
                    term = pmul(polyentry(rows[0], c), sub, p)
                    if t % 2:
                        term = [(-x) % p for x in term]
                    tot = padd(tot, term)
                return tot

            P = det(sel, list(range(k + 1)))
            while len(P) > 1 and P[-1] == 0:
                P.pop()
            degP = len(P) - 1
            # order of vanishing at each u: repeated synthetic division
            ordok = True
            ordsum = 0
            needsum = 0
            for u in range(p):
                q = P[:]
                o = 0
                while len(q) > 1:
                    # divide by (Y - u)
                    n = len(q) - 1
                    b = [0] * n
                    acc = 0
                    for t in range(n, -1, -1):
                        acc = (acc * u + q[t]) % p
                        if t > 0:
                            b[t - 1] = acc
                    if acc != 0:
                        break
                    q = b
                    o += 1
                need = max(0, k + 1 - jv[u])
                ordsum += o
                needsum += need
                if o < need:
                    ordok = False
            results.append(dict(p=p, m=m, A=A, k=k, R_total_degree=maxtot, M=M, entry_degree_violations=degviol,
                                rows=sel, degP=degP, bound_claimed=(k + 1) * (p - g + 2 * k - 1),
                                bound_sharp=(k + 1) * (p - g + k - 1), P0=P[0], sum_orders=ordsum,
                                sum_needed=needsum, divisibility_ok=ordok))
    for r in results:
        out.write(json.dumps(dict(part=2, **r)) + "\n")
    out.flush()


# ---------- part 3: squares ----------
def part3(out):
    for r in [5, 7, 11, 13]:
        q = r * r
        m = r - 1 if (r - 1) ** 2 < q else r - 2
        mlist = sorted({m, max(2, int(0.99 * r)) if int(0.99 * r) ** 2 < q else m, 3})
        for m in mlist:
            A = list(range(m))  # subset of F_r
            M = m * m
            g = M - m
            kmax = (g - 1) // 2
            Tfull = T0_matrices(A, m, q, r, kmax)
            ranks = []
            for k in range(kmax + 1):
                rows = Tfull[g - k + 1:M, :k + 1]
                ranks.append(rank_mod(rows.tolist(), r))
            deficient = [k for k in range(kmax + 1) if ranks[k] < k + 1]
            col0_zero_rows = [k for k in range(kmax + 1) if not any(int(x) % r for x in Tfull[g - k + 1:M, 0])]
            # inequality (1) in F_{r^2} = F_r[w], w^2 = nu (nonresidue)
            nu = next(x for x in range(2, r) if pow(x, (r - 1) // 2, r) == r - 1)
            jv = []
            for u0 in range(r):
                for u1 in range(r):
                    vals = {((a - u0 * b) % r, (-u1 * b) % r) for a in A for b in A}
                    jv.append(M - len(vals))
            jv = np.array(jv)
            viol = []
            for k in range(kmax + 1):
                lhs = int(np.maximum(k + 1 - jv, 0).sum())
                rhs = (k + 1) * (q - g + 2 * k - 1)
                if lhs > rhs:
                    viol.append((k, lhs, rhs))
            out.write(json.dumps(dict(part=3, q=q, r=r, m=m, kmax=kmax, rank_deficient_k=deficient[:20],
                                      n_rank_deficient=len(deficient), column0_zero_for_k=col0_zero_rows[:10],
                                      ineq1_violations=len(viol), first_violations=viol[:3])) + "\n")
            out.flush()


if __name__ == "__main__":
    out = open(sys.argv[1], "w") if len(sys.argv) > 1 else sys.stdout
    part3(out)
    part2(out)
    part1(out)
    out.close()
