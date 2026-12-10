#!/usr/bin/env python3
"""R341 line D audit. Independent floating-point evaluation of c_free at primes and
at prime squares q = r^2, and of the S1 sum at the subfield subgroup of a square.

Written by the line D auditor, independently of the worker scripts (no import).

Field model.  For a prime q the field is Z/q.  For q = r^2 it is F_r[x]/(x^2 - a) with
a a nonresidue mod r; an element u + v x is stored as the integer u + r v.  A
primitive element g is found by brute force, and Q = {g^(2j)}, n = (q-1)/2.

Free completion (R201, R202 audit, "Consequence for subsequent work"):
    c_free(q) = max sum_k w(k) H_k over probabilities w on the characters of Q with
    w(k) = w(-k) and f(t) = sum_k w(k) k(t) = 0 at every t in Q with chi(1-t) = -1,
    H_0 = -(n/4 - 1/n) - n/2, H_k = q (2 X_k^2 - 1)/8 + 7/8 + 1/n (k != 0),
    X_k = sum_{t in Q} chi(1-t) k(t) / sqrt(q).
X_k is computed here by a direct cosine matrix product (no FFT).  The LP is solved by
HiGHS (binary64).  After the solve the script checks primal residuals and dual
feasibility A^T y >= c with the HiGHS equality marginals y, and prints the dual value
y_0 (an upper bound up to the printed dual residual) next to the primal value.
All LP figures are binary64 diagnostics, not certified intervals.

For q = r^2 it also prints the proved lower bound 1/8 - (q+1)/((r+1) q) (R202 audit,
square control) and M = sum_{t in F_r^*, t != 1} tau_q(t), tau_q(t) =
sum_{c in F_q} chi(c (c-1) (c-t)), computed in exact integers.

Output per field: q r cfree/q dual/q primal_res dual_res maxdens sumf2 m81 nw0 [bound M/q]

Usage: paley-341-audit-burgess-cfree.py q1 q2 ...   (q prime = 1 mod 4 or q = r^2)
"""
import sys
import math
import numpy as np
from scipy.optimize import linprog


def is_prime(m):
    return m > 1 and all(m % d for d in range(2, int(math.isqrt(m)) + 1))


class Field:
    def __init__(self, q):
        self.q = q
        if is_prime(q):
            self.r, self.a = q, None
        else:
            r = math.isqrt(q)
            assert r * r == q and is_prime(r)
            self.r = r
            sq = {(x * x) % r for x in range(1, r)}
            self.a = next(x for x in range(2, r) if x not in sq)

    def mul(self, x, y):
        r = self.r
        if self.a is None:
            return x * y % r
        u1, v1, u2, v2 = x % r, x // r, y % r, y // r
        u = (u1 * u2 + self.a * v1 * v2) % r
        v = (u1 * v2 + u2 * v1) % r
        return u + r * v

    def sub_arrays(self, x, y):
        r = self.r
        if self.a is None:
            return (x - y) % r
        return ((x % r - y % r) % r) + r * (((x // r) - (y // r)) % r)

    def exp_table(self):
        q = self.q
        fs, m, d = [], q - 1, 2
        while d * d <= m:
            if m % d == 0:
                fs.append(d)
                while m % d == 0:
                    m //= d
            d += 1
        if m > 1:
            fs.append(m)
        for g in range(2, q):
            tab = np.empty(q - 1, dtype=np.int64)
            x = 1
            for j in range(q - 1):
                tab[j] = x
                x = self.mul(x, g)
            if x == 1 and len(set(tab.tolist())) == q - 1:
                return g, tab
        raise RuntimeError("no primitive element")


def analyse(q):
    F = Field(q)
    g, ex = F.exp_table()
    n = (q - 1) // 2
    log = np.empty(q, dtype=np.int64)
    log[ex] = np.arange(q - 1)
    chi = np.where(log % 2 == 0, 1, -1)
    chi[0] = 0
    t = ex[0::2]                                   # Q in the order g^(2j)
    one = np.ones_like(t)
    s = chi[F.sub_arrays(one, t)]                   # chi(1 - t), s[0] = 0
    half = n // 2
    ks = np.arange(half + 1)
    js = np.arange(n)
    C = np.cos(2 * np.pi * np.outer(ks, js) / n)    # (half+1) x n
    X = (C @ s.astype(float)) / math.sqrt(q)
    mult = np.where((ks == 0) | (ks == half), 1.0, 2.0)
    H = q * (2 * X ** 2 - 1) / 8 + 7 / 8 + 1 / n
    H[0] = -(n / 4 - 1 / n) - n / 2
    nonedge = [j for j in range(1, half + 1) if s[j] == -1]
    rows = [0] + nonedge
    A = C[:, rows].T * mult[None, :]
    b = np.zeros(len(rows))
    b[0] = 1.0
    c = H * mult
    res = linprog(-c, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    assert res.status == 0, res.message
    x = res.x
    val = float(c @ x)
    pres = float(np.max(np.abs(A @ x - b)))
    y = -res.eqlin.marginals                       # dual of the max problem
    dres = float(max(0.0, np.max(c - A.T @ y)))
    dual = float(y[0])
    w = x                                           # weight per character
    maxdens = float(n * w.max())
    fvals = (C.T @ (x * mult))                      # f on all of Q
    sumf2 = float(np.sum(fvals ** 2))
    m81 = float(np.sum((x * mult)[X ** 2 >= 0.81]))
    nw0 = float(n * w[0])
    out = [q, F.r, val / q, dual / q, pres, dres, maxdens, sumf2, m81, nw0]
    if F.a is not None:
        r = F.r
        bound = 1 / 8 - (q + 1) / ((r + 1) * q)
        call = np.arange(q)
        u = chi * chi[F.sub_arrays(call, np.ones_like(call))]   # chi(c (c-1))
        M = 0
        for tt in range(2, r):                      # t in F_r^*, t != 1
            M += int(np.sum(u * chi[F.sub_arrays(call, np.full_like(call, tt))]))
        out += [bound, M / q]
    return out


def main():
    for arg in sys.argv[1:]:
        o = analyse(int(arg))
        fmt = "%d %d %.6f %.6f %.1e %.1e %.2f %.3f %.4f %.4f"
        line = fmt % tuple(o[:10])
        if len(o) > 10:
            line += " %.6f %.6f" % (o[10], o[11])
        print(line, flush=True)


if __name__ == "__main__":
    main()
