#!/usr/bin/env python3
"""R341 line D. Binary64 diagnostics [N] for the compression statements.

For a prime p = 1 mod 4, with Q the nonzero squares, N the nonsquares,
D_+ = {t in Q : 1 - t in Q}, T_Q = [chi(a-b)]/sqrt(p) on Q, and
P = [chi(c-a)] for c in N, a in Q:

  U2:    top eigenvalue of T_Q^2 compressed to D_+, equivalently
         1 - (2 (sum u)^2 + |P u|^2)/p maximised over unit u on D_+;
         free-compression prediction (2 + sqrt 3)/4 = 0.93301.
  U:     top and bottom eigenvalue of T compressed to D_+
         (prediction +-sqrt(3)/2 = 0.86603; R325).
  COMP:  operator norm of Xi compressed to S_eps = {k : |X_k| >= 1 - eps},
         Xi = (sqrt(p)/n) [X_{k-k'}] (the conjugate of multiplication by
         chi(1-a)); random-model value 2 sqrt(mu (1 - mu)).
  KEY:   max over k in S_eps of (Xi 1_{S_eps})(k), to compare with 1 - mu.
  MC:    LP maximum of w(S_eps) over the dual polytope W; random-model
         value mu + sqrt(mu (1 - mu) / 2).

Nothing here is certified. Usage: paley-341-burgess-edge-compression.py P [P ...]
"""
import sys
import math
import importlib.util
import os
import numpy as np
from scipy.optimize import linprog

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "scan", os.path.join(_here, "paley-341-burgess-cfree-scan.py"))
scan = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(scan)


def run(p):
    n, g, a, chi, sigma = scan.setup(p)
    rt = math.sqrt(p)
    # T_Q in the cyclic coordinates of Q: entry (i, j) = chi(a_i - a_j)/sqrt p
    diff = (a[:, None] - a[None, :]) % p
    TQ = chi[diff].astype(float) / rt
    dplus = np.where(sigma > 0)[0]
    M = TQ[np.ix_(dplus, dplus)]
    ev = np.linalg.eigvalsh(M)
    TQ2 = TQ @ TQ
    ev2 = np.linalg.eigvalsh(TQ2[np.ix_(dplus, dplus)])
    out = [p, len(dplus), ev[-1], ev[0], ev2[-1], ev2[0]]
    # frequency side
    X = np.fft.fft(sigma).real / rt
    idx = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n
    Xi = (rt / n) * X[idx]
    half = n // 2
    ks = np.arange(0, half + 1)
    mult = np.where((ks == 0) | (ks == half), 1.0, 2.0)
    js = np.arange(1, half + 1)
    rows = np.concatenate(([0], js[sigma[js] < 0]))
    Aeq = np.cos(2 * np.pi * np.outer(rows, ks) / n) * mult[None, :]
    beq = np.zeros(len(rows))
    beq[0] = 1.0
    res = []
    for eps in (0.002, 0.01, 0.05):
        S = np.where(np.abs(X) >= 1 - eps)[0]
        S = S[S != 0]
        mu = len(S) / n
        XS = Xi[np.ix_(S, S)]
        e = np.linalg.eigvalsh(XS)
        comp = max(abs(e[0]), abs(e[-1]))
        key = XS.sum(axis=1).max()
        ind = np.zeros(n)
        ind[S] = 1.0
        keyall = (Xi @ ind).max()
        c = ind[ks]
        r = linprog(-(c * mult), A_eq=Aeq, b_eq=beq, bounds=(0, None), method="highs")
        mc = -r.fun
        res.append((eps, mu, comp, 2 * math.sqrt(mu * (1 - mu)), key, keyall, 1 - mu,
                    mc, mu + math.sqrt(mu * (1 - mu) / 2)))
    return out, res


def main():
    for arg in sys.argv[1:]:
        p = int(arg)
        out, res = run(p)
        print("p=%d |D_+|=%d  U: lmax=%.5f lmin=%.5f   U2: lmax=%.5f lmin=%.5f" % tuple(out),
              flush=True)
        for r in res:
            print("   eps=%.3f mu=%.4f  COMP=%.4f (rand %.4f)  KEY max_S=%.4f max_all=%.4f "
                  "(need < %.4f)  MC=%.4f (rand %.4f)" % r, flush=True)


if __name__ == "__main__":
    main()
