"""R342 line A2: exact certificate for the two-level barrier (Theorem B of
research/claude-weighted-wronskian-342.md, section 4.5).

Input: a rational point (alpha, beta, eA, eB, eAB) and a slack mu0.  The script
proves, by branch and bound with interval arithmetic in exact rational
arithmetic (fractions.Fraction, no floating point in any decision), that

    Psi(yA, yB, lamA, lamB, t, nu) <= -mu0

on the whole domain 0 <= yA <= alpha, 0 <= yB <= beta, 0 <= lamA, lamB <= 1,
0 < t <= 1/2, nu in {+1, -1}, where (section 4.4 of the report)

    Psi = (y/t) * sum_k w_k g(zeta_k) - 1/2,   g(z) = (t - z)_+ (1 - t - z)_+,
    y = yA + yB,
    M_A/y = nu (muAA yA (2 lamA - 1) + muAB yB (2 lamB - 1)) / y,  mu = 1 - 2e,
    M_B/y = nu (muAB yA (2 lamA - 1) + muBB yB (2 lamB - 1)) / y,
    groups of A: weight yA lamA at zeta = (1 - M_A/y)/2,
                 weight yA (1 - lamA) at zeta = (1 + M_A/y)/2,
                 weight alpha - yA at zeta = (1 - |M_A/y|)/2,
    and the same for B.

Implementation: with phi = yA/y the zeta's depend only on (phi, lamA, lamB) and
    Psi = (1/t) [ y^2 (phi cA + (1 - phi) cB) + y (alpha gAo + beta gBo) ] - 1/2,
    cX = lamX gX+ + (1 - lamX) gX- - gXo <= 0   (g is nonincreasing in zeta,
    and zeta_out = min(zeta+, zeta-), so gXo = max(gX+, gX-)),
a quadratic in y on 0 <= y <= min(alpha/phi, beta/(1-phi)) that is maximised in
closed form; the branch and bound runs over the box (phi, lamA, lamB, t) in
[0,1]^3 x [0,1/2].  Every bound used is monotone, so each leaf bound is an upper
bound of Psi on its box.

It also checks exactly that the 2 x 2 mean matrix [[alpha muAA, c], [c, beta muBB]],
c^2 = alpha beta muAB^2, has both eigenvalues in (-1, 1) and top eigenvalue
>= lam_target (a rational lower bound, checked by the sign of the characteristic
polynomial).

Usage (defaults are the point recorded in the report):
  .venv/bin/python -B research/paley-342-wronskian-barrier-certificate.py
Output: JSON lines; the last line is a summary with "all_ok".
"""
import json
import sys
from fractions import Fraction as F


def imul(a, b):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(c), max(c))


def iadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iscale(k, a):
    return (k * a[0], k * a[1]) if k >= 0 else (k * a[1], k * a[0])


def iabs(a):
    if a[0] >= 0:
        return a
    if a[1] <= 0:
        return (-a[1], -a[0])
    return (F(0), max(-a[0], a[1]))


def g_bounds(t, z):
    """lower and upper bounds of g = (t - z)_+ (1 - t - z)_+ on t in t, z in z."""
    u1 = t[1] - z[0]
    u2 = 1 - t[0] - z[0]
    hi = u1 * u2 if (u1 > 0 and u2 > 0) else F(0)
    l1 = t[0] - z[1]
    l2 = 1 - t[1] - z[1]
    lo = l1 * l2 if (l1 > 0 and l2 > 0) else F(0)
    return lo, hi


def quad_max(Q, L, Y):
    """upper bound of max_{0 <= y <= Y} (Q y^2 + L y) for Q <= 0 <= L (monotone in Q, L)."""
    if Q >= 0:
        return Q * Y * Y + L * Y
    ystar = L / (-2 * Q)
    if ystar <= Y:
        return L * L / (-4 * Q)
    return Q * Y * Y + L * Y


def psi_upper(box, nu, P):
    """Upper bound of Psi on a box of (phi, lamA, lamB, t), maximised over y.

    Psi = (1/t) [ y^2 (phi cA + (1 - phi) cB) + y (alpha gAo + beta gBo) ] - 1/2,
    phi = yA / y, cX = lamX gX+ + (1 - lamX) gX- - gXo <= 0, y <= min(alpha/phi, beta/(1-phi)).
    """
    alpha, beta, muAA, muBB, muAB = P
    ph, lA, lB, t = box
    if t[1] <= 0:
        return F(-1, 2)
    sA = (2 * lA[0] - 1, 2 * lA[1] - 1)
    sB = (2 * lB[0] - 1, 2 * lB[1] - 1)
    xA = imul(ph, sA)
    xB = imul((1 - ph[1], 1 - ph[0]), sB)
    mA = iscale(nu, iadd(iscale(muAA, xA), iscale(muAB, xB)))
    mB = iscale(nu, iadd(iscale(muAB, xA), iscale(muBB, xB)))
    cs = []
    gos = []
    for (m, lam) in ((mA, lA), (mB, lB)):
        zp = ((1 - m[1]) / 2, (1 - m[0]) / 2)
        zm = ((1 + m[0]) / 2, (1 + m[1]) / 2)
        am = iabs(m)
        zo = ((1 - am[1]) / 2, (1 - am[0]) / 2)
        gp = g_bounds(t, zp)
        gm = g_bounds(t, zm)
        go = g_bounds(t, zo)
        go_lo = max(go[0], gp[0], gm[0])
        c_hi = min(F(0), lam[1] * gp[1] + (1 - lam[0]) * gm[1] - go_lo)
        cs.append(c_hi)
        gos.append(go[1])
    Q = max(ph[1] * cs[0], ph[0] * cs[0]) + max((1 - ph[0]) * cs[1], (1 - ph[1]) * cs[1])
    Lc = alpha * gos[0] + beta * gos[1]
    Y = alpha + beta
    if ph[0] > 0:
        Y = min(Y, alpha / ph[0])
    if ph[1] < 1:
        Y = min(Y, beta / (1 - ph[1]))
    br = quad_max(Q, Lc, Y)
    if br <= 0:
        return br / t[1] - F(1, 2)
    if t[0] <= 0:
        return F(10 ** 9)
    return br / t[0] - F(1, 2)


def split(box):
    widths = [b[1] - b[0] for b in box]
    i = max(range(len(box)), key=lambda k: widths[k] * (2 if k == 3 else 1))
    lo, hi = box[i]
    mid = (lo + hi) / 2
    b1 = list(box)
    b2 = list(box)
    b1[i] = (lo, mid)
    b2[i] = (mid, hi)
    return tuple(b1), tuple(b2)


def certify(P, mu0, max_cells=4_000_000):
    root = ((F(0), F(1)), (F(0), F(1)), (F(0), F(1)), (F(0), F(1, 2)))
    stats = {}
    worst_leaf = None
    for nu in (1, -1):
        stack = [root]
        cells = 0
        leaves = 0
        while stack:
            box = stack.pop()
            cells += 1
            if cells > max_cells:
                return False, {"nu": nu, "cells": cells, "reason": "cell limit"}
            ub = psi_upper(box, nu, P)
            if ub <= -mu0:
                leaves += 1
                if worst_leaf is None or ub > worst_leaf:
                    worst_leaf = ub
                continue
            stack.extend(split(box))
        stats[nu] = {"cells": cells, "leaves": leaves}
    return True, {"stats": stats, "max_leaf_upper_bound": float(worst_leaf)}


def eig_check(P, lam_target):
    alpha, beta, muAA, muBB, muAB = P
    a = alpha * muAA
    b = beta * muBB
    c2 = alpha * beta * muAB * muAB

    def charp(x):  # (x - a)(x - b) - c^2
        return (x - a) * (x - b) - c2
    # both eigenvalues in (-1, 1): charp(1) > 0, charp(-1) > 0, -1 < (a+b)/2 < 1
    inside = charp(F(1)) > 0 and charp(F(-1)) > 0 and -1 < (a + b) / 2 < 1
    # top eigenvalue >= lam_target: lam_target >= (a+b)/2 implies charp(lam_target) <= 0
    top_ok = lam_target >= (a + b) / 2 and charp(lam_target) <= 0
    return inside, top_ok


def main():
    args = sys.argv[1:]
    if len(args) >= 7:
        alpha, beta, eA, eB, eAB, mu0, lam_t = (F(x) for x in args[:7])
    else:
        alpha, beta = F(1), F(1)
        eA, eB, eAB = F(877, 10000), F(4126, 10000), F(3101, 10000)
        mu0, lam_t = F(1, 50), F(999, 1000)
    P = (alpha, beta, 1 - 2 * eA, 1 - 2 * eB, 1 - 2 * eAB)
    inside, top_ok = eig_check(P, lam_t)
    ok, info = certify(P, mu0)
    row = {"kind": "barrier_point", "alpha": str(alpha), "beta": str(beta),
           "eA": str(eA), "eB": str(eB), "eAB": str(eAB), "mu0": str(mu0),
           "lam_target": str(lam_t), "eigs_inside_open_interval": inside,
           "top_eig_at_least_target": top_ok, "slack_certified": ok, "info": info,
           "ok": bool(inside and top_ok and ok)}
    print(json.dumps(row, sort_keys=True))
    print(json.dumps({"kind": "summary", "all_ok": row["ok"]}))


if __name__ == "__main__":
    main()
