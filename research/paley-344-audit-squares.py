#!/usr/bin/env python3
"""R344 audit: the exact annihilator packet of report Section 4.4 at q = r^2.

For r prime, r = 1 mod 4, builds F_{r^2} = F_r[s]/(s^2 - c) with c a nonsquare,
a primitive element, the squares Q, D = {x : chi(x) = chi(1-x) = 1}, and
B = F_r^*. Takes the k = (r-1)/4 nonreal conjugate pairs of the annihilator of
B in the character group of Q, one representative per pair, all phases one, and
checks f_D = (1/2) 1_D (h 1_B - 1) with h = (r+1)/2, then its Rayleigh quotient
for T = [chi(x-y)/r] on D. Binary64 diagnostics; the identity is checked to
rounding error.

Usage: python3.13 paley-344-audit-squares.py [r ...]
"""
import math
import sys

import numpy as np


def run(r):
    q = r * r
    c = next(a for a in range(2, r) if pow(a, (r - 1) // 2, r) == r - 1)

    def mul(x, y):
        a, b = divmod(x, r)[1], x // r
        a2, b2 = y % r, y // r
        return ((a * a2 + c * b * b2) % r) + r * ((a * b2 + a2 * b) % r)

    def sub(x, y):
        return ((x % r - y % r) % r) + r * ((x // r - y // r) % r)

    # primitive element
    N1 = q - 1
    fac = [d for d in range(2, N1 + 1) if N1 % d == 0 and all(d % e for e in range(2, int(d ** 0.5) + 1))]
    for gam in range(r, q):
        ok = True
        for f in fac:
            e, base, acc = N1 // f, gam, 1
            while e:
                if e & 1:
                    acc = mul(acc, base)
                base = mul(base, base)
                e >>= 1
            if acc == 1:
                ok = False
                break
        if ok:
            break
    lg = np.full(q, -1, dtype=np.int64)
    x = 1
    for j in range(N1):
        lg[x] = j
        x = mul(x, gam)
    chi = np.zeros(q, dtype=np.int64)
    nz = lg >= 0
    chi[nz] = np.where(lg[nz] % 2 == 0, 1, -1)
    one = 1
    D = np.array([x for x in range(q) if chi[x] == 1 and chi[sub(one, x)] == 1])
    assert len(D) == (q - 5) // 4
    n = N1 // 2
    h = (r + 1) // 2
    k = (r - 1) // 4
    assert k == math.floor((r + 1) / 4)
    # characters of Q: eta_t(gam^{2i}) = e(t i / n); annihilator of F_r^* = <gam^{r+1}>: t = 0 mod (r-1)
    ts = [j * (r - 1) for j in range(1, (h - 1) // 2 + 1)]
    assert len(ts) == k
    iD = lg[D] // 2
    f = np.zeros(len(D))
    for t in ts:
        f += np.cos(2 * np.pi * t * iD / n)
    inB = np.array([(x // r) == 0 for x in D])  # element of F_r
    target = 0.5 * (h * inB - 1)
    S = np.array([[chi[sub(x, y)] for y in D] for x in D], dtype=float) / r
    rqv = f @ S @ f / (f @ f)
    lead = inB.astype(float)
    rql = lead @ S @ lead / (lead @ lead)
    lmax = np.linalg.eigvalsh(S)[-1]
    print(f"r={r} q={q} |D|={len(D)} k={k} h={h}: max|f - (1/2)1_D(h1_B - 1)| = {np.max(np.abs(f-target)):.1e}; "
          f"|D cap B| = {int(inB.sum())} (r-2 = {r-2}); signs +{int((f>0).sum())}/-{int((f<0).sum())}; "
          f"RQ(f) = {rqv:.5f}; RQ(1_(D cap B)) = {rql:.5f} ((r-3)/r = {(r-3)/r:.5f}); r(1-RQ(f)) = {r*(1-rqv):.3f}; "
          f"lambda_max(M) = {lmax:.5f}", flush=True)


if __name__ == "__main__":
    for a in (sys.argv[1:] or ["13", "17", "29", "37", "41"]):
        run(int(a))
