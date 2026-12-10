#!/usr/bin/env python3
"""R341 line D. Binary64 / integer diagnostics [N] for the window lemma W(kappa).

For a prime p = 1 mod 4 and t in Q (nonzero squares), t != 1, let
    tau(t) = sum_{c in F_p} chi(c (c-1) (c-t))      (exact integers, |tau| <= 2 sqrt p).
For u supported on Q,
    |P u|^2 = n |u|^2 - sum_{a != b} u_a u_b (1 + tau(a/b)/2),
P = [chi(c-a)] with c nonsquare, a in Q.  W(kappa) asks for |P u|^2 >= kappa p |u|^2
when the support has at most (1/2 + kappa) sqrt p points.

Part 1 (exact integers): checks tau-hat(k) = p (2 X_k^2 - 1) + 1 to rounding, and the
        identities H = (p/4) T_Q^2 - (p/8 - 7/8 - 1/n) I - (1/2 + 1/n) J and
        T_Q^2 = I - 2J/p - P^T P / p when p < 700 (dense matrices, binary64 compare).
Part 2: sup over k != 0 of |S_j(k)| / sqrt p for j = 1..4, where
        S_j(k) = sum_{t in Q, t != 1} U_j(tau(t) / (2 sqrt p)) psi_k(t)
        (U_j Chebyshev of the second kind).  The Deligne count used in the report is j.
Part 3: greedy plus swap local search for a flat set U inside D_+ of size m that
        maximises Sigma(U) = sum_{a != b in U} tau(a/b); prints Sigma / (p m), which
        must tend to 1 for saturation, next to the Hasse value 2 (m-1) / sqrt p.
        A local search gives lower bounds for the maximum only.

Usage: paley-341-burgess-window-search.py P [P ...]
"""
import sys
import math
import os
import importlib.util
import numpy as np

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "scan", os.path.join(_here, "paley-341-burgess-cfree-scan.py"))
scan = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan)


def tau_table(p, a, chi):
    """tau(a_i) for the cyclic listing a_i = g^(2i) of Q; exact integers; tau(1) set to 0."""
    n = len(a)
    c = np.arange(p, dtype=np.int64)
    base = chi[(c * (c - 1)) % p].astype(np.int64)
    out = np.zeros(n, dtype=np.int64)
    step = max(1, 4000000 // p)
    for lo in range(0, n, step):
        t = a[lo:lo + step].astype(np.int64)
        m = chi[(c[None, :] - t[:, None]) % p].astype(np.int64)
        out[lo:lo + step] = m @ base
    out[0] = 0
    return out


def part1(p, n, a, chi, sigma, tau):
    rt = math.sqrt(p)
    X = np.fft.fft(sigma).real / rt
    th = np.fft.fft(tau.astype(float)).real
    err = np.abs(th[1:] - (p * (2 * X[1:] ** 2 - 1) + 1)).max()
    print("  part1: max_k |tau-hat(k) - (p(2X_k^2-1)+1)| = %.2e ; max |tau|/(2 sqrt p) = %.5f"
          % (err, np.abs(tau).max() / (2 * rt)))
    if p < 700:
        S = chi[(a[:, None] - a[None, :]) % p].astype(float)
        A = (S + 1) / 2
        np.fill_diagonal(A, 0)
        J = np.ones((n, n))
        I = np.eye(n)
        B = J - I - A
        d = n / 2 - 1
        h = n / 4 - 1 / n
        C = A @ A - (d * d / n) * J - h * I
        H = C - B
        T2 = (S @ S) / p
        H2 = (p / 4) * T2 - (p / 8 - 7 / 8 - 1 / n) * I - (0.5 + 1 / n) * J
        nons = np.array([x for x in range(1, p) if chi[x] == -1])
        P = chi[(nons[:, None] - a[None, :]) % p].astype(float)
        e1 = np.abs(H - H2).max()
        e2 = np.abs(T2 - (I - 2 * J / p - P.T @ P / p)).max()
        print("  part1: max |H - formula| = %.2e ; max |T_Q^2 - (I - 2J/p - P^T P/p)| = %.2e"
              % (e1, e2))


def part2(p, n, tau):
    rt = math.sqrt(p)
    x = tau / (2 * rt)
    u_prev = np.ones(n)
    u_cur = 2 * x
    res = []
    for j in range(1, 5):
        v = u_cur.copy()
        v[0] = 0.0
        s = np.abs(np.fft.fft(v))[1:].max() / rt
        res.append(s)
        u_prev, u_cur = u_cur, 2 * x * u_cur - u_prev
    print("  part2: sup_k |S_j(k)|/sqrt p for j=1..4: " + " ".join("%.4f" % s for s in res))


def part3(p, n, sigma, tau, rng):
    rt = math.sqrt(p)
    cand = np.where(sigma > 0)[0]
    W = tau.astype(np.int64)
    for mult in (0.5, 0.75, 1.0, 2.0):
        m = int(round(mult * rt))
        best = None
        for trial in range(6):
            start = int(rng.choice(cand))
            U = [start]
            inU = np.zeros(n, dtype=bool)
            inU[start] = True
            G = W[(cand - start) % n].astype(np.int64)
            while len(U) < m:
                Gm = np.where(inU[cand], -10 ** 12, G)
                x = int(cand[int(np.argmax(Gm))])
                U.append(x)
                inU[x] = True
                G = G + W[(cand - x) % n]
            improved = True
            rounds = 0
            while improved and rounds < 200:
                improved = False
                rounds += 1
                Uarr = np.array(U)
                pos_u = np.searchsorted(cand, Uarr)
                gu = G[pos_u]
                i = int(np.argmin(gu))
                y = U[i]
                Gy = G - W[(cand - y) % n]
                Gm = np.where(inU[cand], -10 ** 12, Gy)
                jx = int(np.argmax(Gm))
                if Gm[jx] > gu[i]:
                    x = int(cand[jx])
                    inU[y] = False
                    inU[x] = True
                    U[i] = x
                    G = Gy + W[(cand - x) % n]
                    improved = True
            Uarr = np.array(U)
            Sigma = int(W[(Uarr[:, None] - Uarr[None, :]) % n].sum())
            if best is None or Sigma > best:
                best = Sigma
        print("  part3: m=%d (%.2f sqrt p)  best Sigma/(p m) = %.4f   Hasse 2(m-1)/sqrt p = %.4f"
              "   |P u|^2/p >= %.4f"
              % (m, mult, best / (p * m), 2 * (m - 1) / rt,
                 (p - 1) / (2 * p) - (m - 1) / p - best / (2 * p * m)), flush=True)


def main():
    rng = np.random.default_rng(341)
    for arg in sys.argv[1:]:
        p = int(arg)
        n, g, a, chi, sigma = scan.setup(p)
        tau = tau_table(p, a, chi)
        print("p=%d n=%d" % (p, n), flush=True)
        part1(p, n, a, chi, sigma, tau)
        part2(p, n, tau)
        part3(p, n, sigma, tau, rng)


if __name__ == "__main__":
    main()
