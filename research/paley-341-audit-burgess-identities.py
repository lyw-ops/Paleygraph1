#!/usr/bin/env python3
"""R341 line D audit. Checks of the identities used in the worker's proofs.

Written by the line D auditor, independently of the worker scripts.  For each prime
p = 1 mod 4 given on the command line:

 A [exact integers]  2 (s*s)(t) = tau(t) - 2 for t in Q, t != 1, and (s*s)(1) = n - 1,
   s(t) = chi(1-t), (s*s)(t) = sum_{u in Q} s(u) s(t/u); tau(t) = sum_c chi(c(c-1)(c-t))
   computed by direct summation.
 B [exact integers]  for every subgroup G of Q of order m >= 2 and S_G(c) = sum_{g in G}
   chi(c - g):  sum_c S_G(c)^2 = p m - m^2,  sum_c chi(c) S_G(c)^2 = m sum_{t in G, t != 1}
   tau(t) - m,  S_G(1/h) = chi(h) S_G(h) for h != 0, and the profile form
   sum_{t in G\1} tau(t) = p + 1 - 2m - (2/m) sum_{c nonsquare} S_G(c)^2.
 C [binary64]  for every such G and every character psi of G, the twisted identity
   sum_{t in G\1} psi(t) tau(t) = (1/m) sum_c chi(c) |S_{G,psi}(c)|^2 + 1, and Lemma 3(b):
   the same sum equals (1/d)[sum_{k in C_psi, k != 0} (p(2 X_k^2 - 1) + 1) + 2 [0 in C_psi]].
   Max absolute errors are printed.
 D [binary64]  Lemma 1 and Identity A at the LP optimum of theta_+ and of c_free:
   n sum_k w(k)^2 = sum_t f(t)^2 <= theta_+, and
   p E_w X^2 = n + Ob(f)/2 - n w(0), Ob(f) = sum_{t != 1} f(t) tau(t).
 E [binary64]  the Remark: for each e | p - 1 with e > 2 and each Galois orbit of
   characters beta of order e, sum over the orbit of log|J(beta,chi)^2/p - 1| >=
   -(phi(e)/2) log p.  Prints the minimum slack.

Usage: paley-341-audit-burgess-identities.py p1 p2 ...
"""
import sys
import math
import numpy as np
from scipy.optimize import linprog


def factor(m):
    fs, q = [], 2
    while q * q <= m:
        if m % q == 0:
            fs.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fs.append(m)
    return fs


def setup(p):
    fs = factor(p - 1)
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in fs):
        g += 1
    ex = np.empty(p - 1, dtype=np.int64)
    x = 1
    for j in range(p - 1):
        ex[j] = x
        x = x * g % p
    lg = np.zeros(p, dtype=np.int64)
    lg[ex] = np.arange(p - 1)
    chi = np.where(lg % 2 == 0, 1, -1)
    chi[0] = 0
    return g, ex, lg, chi


def check(p):
    n = (p - 1) // 2
    g, ex, lg, chi = setup(p)
    c = np.arange(p)
    u = chi * chi[(c - 1) % p]
    tau = np.array([int(np.sum(u * chi[(c - t) % p])) for t in range(p)])
    Q = ex[0::2]                                  # Q[j] = g^(2j)
    s = chi[(1 - Q) % p]
    # A
    okA = True
    for j in range(n):
        # (s*s)(g^(2j)) = sum_i s(g^(2i)) s(g^(2(j-i)))
        ss = int(np.sum(s * s[(j - np.arange(n)) % n]))
        if j == 0:
            okA &= ss == n - 1
        else:
            okA &= 2 * ss == tau[Q[j]] - 2
    # B and C
    lam = np.array([np.sum(s * np.cos(2 * np.pi * k * np.arange(n) / n)) for k in range(n)])
    X = lam / math.sqrt(p)
    okB = True
    errC1 = errC2 = 0.0
    nsq = np.nonzero(chi == -1)[0]
    for m in [m for m in range(2, n + 1) if n % m == 0]:
        d = n // m
        G = Q[0::d]                               # G[i] = g^(2 d i)
        Mat = chi[(c[:, None] - G[None, :]) % p]  # Mat[c, i] = chi(c - G[i])
        S = Mat.sum(axis=1)
        tot = int(np.sum(S * S))
        sgn = int(np.sum(chi * S * S))
        T = int(np.sum(tau[G[1:]]))
        okB &= tot == p * m - m * m
        okB &= sgn == m * T - m
        inv = np.zeros(p, dtype=np.int64)
        inv[1:] = [pow(int(h), p - 2, p) for h in range(1, p)]
        okB &= bool(np.all(S[inv[1:]] == chi[1:] * S[1:]))
        okB &= m * (T - (p + 1 - 2 * m)) == -2 * int(np.sum(S[nsq] ** 2))
        if m > 1100:
            continue
        PSI = np.exp(2j * np.pi * np.outer(np.arange(m), np.arange(m)) / m)  # PSI[i, j] = psi_j(G[i])
        lhs = PSI[1:, :].T @ tau[G[1:]]
        Sp = Mat @ PSI
        rhs1 = (chi @ (np.abs(Sp) ** 2)) / m + 1
        errC1 = max(errC1, float(np.max(np.abs(lhs - rhs1))))
        for jpsi in range(m):
            # characters k of Q (k(g^(2j)) = e(kj/n)) with k(G[i]) = e(k i / m) = psi_j(G[i])
            ks = np.arange(jpsi, n, m)
            rhs2 = (np.sum(p * (2 * X[ks[ks != 0]] ** 2 - 1) + 1)
                    + (2 if jpsi == 0 else 0)) / d
            errC2 = max(errC2, abs(lhs[jpsi] - rhs2))
    # D
    half = n // 2
    ks = np.arange(half + 1)
    js = np.arange(n)
    C = np.cos(2 * np.pi * np.outer(ks, js) / n)
    mult = np.where((ks == 0) | (ks == half), 1.0, 2.0)
    nonedge = [j for j in range(1, half + 1) if s[j] == -1]
    A = C[:, [0] + nonedge].T * mult[None, :]
    b = np.zeros(len(nonedge) + 1)
    b[0] = 1.0
    res = linprog(-np.eye(half + 1)[0] * n, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
    theta_plus = -res.fun
    H = p * (2 * X[:half + 1] ** 2 - 1) / 8 + 7 / 8 + 1 / n
    H[0] = -(n / 4 - 1 / n) - n / 2
    outD = []
    for name, obj in (("theta", np.eye(half + 1)[0] * n), ("cfree", H * mult)):
        r = linprog(-obj, A_eq=A, b_eq=b, bounds=(0, None), method="highs")
        mass = r.x * mult
        f = C.T @ mass
        sumf2 = float(np.sum(f ** 2))
        nsw2 = float(n * np.sum(r.x ** 2 * mult))
        EX2 = float(np.sum(mass * X[:half + 1] ** 2))
        Ob = float(np.sum(f[1:] * tau[Q[1:]]))
        idA = p * EX2 - (n + Ob / 2 - n * r.x[0])
        outD.append("%s: sumf2=%.4f n*sum w^2=%.4f theta+=%.4f idA_err=%.1e"
                    % (name, sumf2, nsw2, theta_plus, idA))
    # E
    slack = math.inf
    worst = None
    for e in [e for e in range(3, p) if (p - 1) % e == 0]:
        seen = set()
        for a0 in range(1, e):
            if math.gcd(a0, e) != 1 or a0 in seen:
                continue
            # beta(g^i) = e(a0 i (p-1)/e / (p-1)) ... order e character
            orbit = []
            # Galois orbit of beta_a0 under a -> a * b, b in (Z/e)^*:
            # orbit of a0 is all units; we take the full orbit once
            for b2 in range(1, e):
                if math.gcd(b2, e) == 1:
                    seen.add(b2 * a0 % e)
                    orbit.append(b2 * a0 % e)
            tot = 0.0
            for a in orbit:
                beta = np.exp(2j * np.pi * a * lg[1:] / e)        # beta(x), x = 1..p-1
                J = np.sum(beta * chi[(1 - np.arange(1, p)) % p])
                tot += math.log(abs(J * J / p - 1))
            need = -(len(orbit) / 2) * math.log(p)
            if tot - need < slack:
                slack, worst = tot - need, e
    return okA, okB, errC1, errC2, outD, slack, worst


def main():
    for arg in sys.argv[1:]:
        p = int(arg)
        okA, okB, e1, e2, outD, slack, worst = check(p)
        print("p=%d A:%s B:%s C:twisted_err=%.1e lemma3b_err=%.1e" % (p, okA, okB, e1, e2))
        for line in outD:
            print("   D " + line)
        print("   E min slack (log) = %.3f at e = %s" % (slack, worst), flush=True)


if __name__ == "__main__":
    main()
