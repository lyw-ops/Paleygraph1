#!/usr/bin/env python3
"""R341 line D (Claude Opus re-dispatch). Exact identities and LP structure of the
free codegree completion at primes p = 1 mod 4.

Part A (exact integer arithmetic, a check [N] of identities proved in the report):
  for t in Q, t != 1:  2 (s*s)(t) = tau(t) - 2,   (s*s)(1) = n - 1,
  tau(1/t) = tau(t),  tau(1 - t) = tau(t)  (when 1 - t in Q),
  where s(t) = chi(1 - t) on Q, (s*s)(t) = sum_{u in Q} s(u) s(t/u), and
  tau(t) = sum_{c in F_p} chi(c (c-1) (c-t)).
Part B (binary64 LP, HiGHS through SciPy; diagnostics [N], not certified):
  the primal completion LP  c_free = min M  subject to
      H_k + ghat(k) <= M  for every character k of Q,
  g real, inversion-even, supported on the nonedge ratios D_- = {t in Q: 1-t in N}.
  H_k = p (2 X_k^2 - 1)/8 + 7/8 + 1/n (k != 0), H_0 = -h - n/2, h = n/4 - 1/n,
  X_k = shat(k)/sqrt(p).  (R201, R202 audit "Consequence for subsequent work".)
  It prints c_free/p, the dual optimum (cross-check), and least-squares fits of the
  optimal completion g on D_- against fixed trace functions.

Usage: paley-341-burgess-completion-structure.py P [P ...]
"""
import sys
import math
import numpy as np
from scipy.optimize import linprog


def factor(m):
    fs, d = [], 2
    while d * d <= m:
        if m % d == 0:
            fs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


def setup(p):
    assert p % 4 == 1
    n = (p - 1) // 2
    fs = factor(p - 1)
    g = 2
    while not all(pow(g, (p - 1) // q, p) != 1 for q in fs):
        g += 1
    chi = np.zeros(p, dtype=np.int64)
    x = 1
    for j in range(p - 1):
        chi[x] = 1 if j % 2 == 0 else -1
        x = x * g % p
    a = np.empty(n, dtype=np.int64)
    x = 1
    g2 = g * g % p
    for j in range(n):
        a[j] = x
        x = x * g2 % p
    s = chi[(1 - a) % p]          # s[0] = chi(0) = 0
    return n, g, a, chi, s


def tau_table(p, a, chi):
    c = np.arange(p, dtype=np.int64)
    base = chi[(c * (c - 1)) % p]
    n = len(a)
    out = np.zeros(n, dtype=np.int64)
    step = max(1, 2000000 // p)
    for lo in range(0, n, step):
        t = a[lo:lo + step]
        m = chi[(c[None, :] - t[:, None]) % p]
        out[lo:lo + step] = m @ base
    return out


def part_a(p, n, a, chi, s, tau):
    # exact cyclic autocorrelation in the exponent coordinates
    conv = np.zeros(n, dtype=np.int64)
    for i in range(n):
        if s[i] != 0:
            conv += s[i] * np.roll(s, i)
    ok1 = bool(conv[0] == n - 1) and bool(np.all(2 * conv[1:] == tau[1:] - 2))
    inv = np.array([(-j) % n for j in range(n)])
    ok2 = bool(np.all(tau[1:] == tau[inv[1:]]))
    pos = {int(v): j for j, v in enumerate(a)}
    ok3 = True
    for j in range(1, n):
        u = int((1 - a[j]) % p)
        if u in pos:
            ok3 = ok3 and (tau[j] == tau[pos[u]])
    hasse = int(np.max(np.abs(tau[1:]))) ** 2 <= 4 * p
    return ok1, ok2, ok3, hasse


def part_b(p, n, s, tau):
    rt = math.sqrt(p)
    X = np.fft.fft(s.astype(float)).real / rt
    half = n // 2
    ks = np.arange(half + 1)
    h = n / 4 - 1 / n
    H = p * (2 * X[ks] ** 2 - 1) / 8 + 7 / 8 + 1 / n
    H[0] = -h - n / 2
    js = np.arange(1, half + 1)
    dm = js[s[js] < 0]                       # nonedge representatives
    mult = np.where(dm == half, 1.0, 2.0)    # t = -1 is its own inverse
    C = np.cos(2 * np.pi * np.outer(ks, dm) / n) * mult[None, :]
    # variables: g_j (free), M (free); minimize M; H_k + C g - M <= 0
    nv = len(dm) + 1
    cvec = np.zeros(nv)
    cvec[-1] = 1.0
    Aub = np.hstack([C, -np.ones((len(ks), 1))])
    bub = -H
    res = linprog(cvec, A_ub=Aub, b_ub=bub, bounds=[(None, None)] * nv, method="highs")
    if res.status != 0:
        return None
    gj = res.x[:-1]
    M = res.x[-1]
    dual = -res.ineqlin.marginals            # weights on representatives
    kmult = np.where((ks == 0) | (ks == half), 1.0, 2.0)
    w = dual / kmult                          # per-character weight
    ghat = C @ gj
    # fits of g on D_- (representatives) against fixed trace functions
    tdm = tau[dm].astype(float)
    # chi(1 + t): need t = a[dm]; recompute from s at the opposite point
    return dict(M=M, gj=gj, dm=dm, ghat=ghat, X=X[ks], w=w, kmult=kmult, tdm=tdm)


def fits(p, n, a, chi, s, tau, r):
    dm = r["dm"]
    t = a[dm]
    gj = r["gj"]
    rt = math.sqrt(p)
    cols = {
        "const": np.ones(len(dm)),
        "tau/sqrt p": tau[dm] / rt,
        "chi(1+t)": chi[(1 + t) % p].astype(float),
        "chi(1+t) tau/sqrt p": chi[(1 + t) % p] * tau[dm] / rt,
        "tau^2/p": tau[dm].astype(float) ** 2 / p,
    }
    names = list(cols)
    A = np.stack([cols[k] for k in names], axis=1)
    coef, *_ = np.linalg.lstsq(A, gj, rcond=None)
    resid = gj - A @ coef
    r2 = 1 - resid.var() / gj.var()
    return names, coef, r2


def main():
    for arg in sys.argv[1:]:
        p = int(arg)
        n, g, a, chi, s = setup(p)
        tau = tau_table(p, a, chi)
        tau[0] = 0
        ok = part_a(p, n, a, chi, s, tau)
        print("p=%d  exact identities (conv, inversion, 1-t, Hasse): %s" % (p, ok), flush=True)
        r = part_b(p, n, s, tau)
        if r is None:
            print("  LP failed")
            continue
        X2 = r["X"] ** 2
        wm = r["w"] * r["kmult"]
        print("  c_free/p = %.6f   E_w X^2 = %.4f   mass(X^2>=0.9)=%.3f  |g|_inf=%.3f  |g|_2^2/n=%.3f"
              % (r["M"] / p, float(wm @ X2), float(wm[X2 >= 0.9].sum()),
                 float(np.abs(r["gj"]).max()), float((r["gj"] ** 2 * 2).sum() / n)), flush=True)
        names, coef, r2 = fits(p, n, a, chi, s, tau, r)
        print("  LS fit of g on D_-: R^2=%.3f  " % r2 +
              "  ".join("%s:%+.3f" % (k, c) for k, c in zip(names, coef)), flush=True)
        gh = r["ghat"] / p
        cc = np.corrcoef(gh[1:], X2[1:])[0, 1]
        print("  corr(ghat/p, X^2) over k!=0 = %+.3f ; ghat/p range [%.3f, %.3f]"
              % (cc, gh[1:].min(), gh[1:].max()), flush=True)


if __name__ == "__main__":
    main()
