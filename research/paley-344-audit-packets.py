#!/usr/bin/env python3
"""R344 audit: quartic modes, coset packets, ratio counts and the same packets on D.

Finite binary64 diagnostics only (eigenvalue comparisons, Rayleigh quotients,
mass fractions, ratio counts). Nothing here is a certificate.

Usage: python3.13 paley-344-audit-packets.py P [P ...]   (primes p = 1 mod 4)
"""
import math
import sys

import numpy as np


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def primitive_root(p):
    fac = []
    n = p - 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            fac.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        fac.append(n)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fac):
            return g
    raise ValueError


def rq(T, f):
    f = np.asarray(f)
    return float(np.real(np.vdot(f, T @ f)) / np.real(np.vdot(f, f)))


def top_mass(f, b):
    a = np.sort(np.abs(f) ** 2)[::-1]
    return float(a[:b].sum() / a.sum())


def run(p, out):
    assert is_prime(p) and p % 4 == 1
    r = math.sqrt(p)
    g = primitive_root(p)
    N1 = p - 1
    pw = np.zeros(N1, dtype=np.int64)
    lg = np.full(p, -1, dtype=np.int64)
    x = 1
    for j in range(N1):
        pw[j] = x
        lg[x] = j
        x = x * g % p
    chi = np.zeros(p, dtype=np.int64)
    chi[pw] = np.where(np.arange(N1) % 2 == 0, 1, -1)
    n = N1 // 2
    m = N1 // 4
    K = int(math.floor((r + 1) / 4))
    B = int(math.floor(1.03 * r))
    out(f"\n=== p = {p}, g = {g}, r = {r:.4f}, |H| = m = {m}, k = {K}, 1.03r block = {B}")

    def Tmat(S):
        S = np.asarray(S)
        return chi[(S[:, None] - S[None, :]) % p].astype(float) / r

    # ---- 1. eigenvalues of T on H by the character transform and directly
    Hpts = pw[4 * np.arange(m)]
    wrow = chi[(1 - Hpts) % p].astype(float)
    lam = np.fft.fft(wrow) / r  # symmetric row: real
    out(f"max |imag| of character transform: {np.max(np.abs(lam.imag)):.2e}")
    lam = lam.real
    TH = Tmat(Hpts)
    ev = np.linalg.eigvalsh(TH)
    out(f"max |sorted transform - eigvalsh| on H: {np.max(np.abs(np.sort(lam) - ev)):.2e}")
    out(f"lambda_max(T_H) = {ev[-1]:.6f}; constant mode (k=0) = {lam[0]:.6f} = {lam[0]*r:.3f}/r")

    # ---- Gauss sums and the eigenvalue formula of 4.2
    E = np.exp(2j * np.pi * pw / p)
    G = np.fft.ifft(E) * N1  # G[t] = sum_j e(2 pi i t j/(p-1)) e(g^j/p)
    gam = G / r
    out(f"G(chi) = {G[n].real:.6f}+{G[n].imag:.1e}i vs sqrt p {r:.6f}; "
        f"max ||G(psi)|-sqrt p| (psi nontrivial) = {np.max(np.abs(np.abs(G[1:]) - r)):.2e}")
    ks = np.arange(1, m)
    form = 0.5 * np.real(gam[ks] / gam[(ks + n) % N1] + gam[(ks + m) % N1] / gam[(ks + 3 * m) % N1])
    out(f"max |formula 4.2 - transform| over nontrivial characters of H: {np.max(np.abs(form - lam[1:])):.2e}")

    # ---- Kunisky Thm 3.9 bound for small monomials z1^a z2^b
    exc = {0, n, m, 3 * m}
    psis = np.array([t for t in range(N1) if t not in exc])
    z1 = gam[psis] / gam[(psis + n) % N1]
    z2 = gam[(psis + m) % N1] / gam[(psis + 3 * m) % N1]
    worst = 0.0
    for a in range(-3, 4):
        for b in range(-3, 4):
            if a == 0 and b == 0:
                continue
            S = abs(np.sum(z1 ** a * z2 ** b))
            bound = (2 * abs(a) + 2 * abs(b)) * r + 8
            worst = max(worst, S / bound)
    out(f"Kunisky 3.9 check, |a|,|b| <= 3: max |sum| / ((2|a|+2|b|) sqrt p + 8) = {worst:.3f}")
    # fraction of nontrivial H-characters with eigenvalue > 1 - eps vs Haar
    rng = np.random.default_rng(1)
    al = rng.uniform(0, 2 * np.pi, (2, 400000))
    haar = (np.cos(al[0]) + np.cos(al[1])) / 2
    for eps in (0.02, 0.05, 0.1, 0.2):
        out(f"  eps={eps}: fraction of nontrivial H-modes with eigenvalue > 1-eps = "
            f"{np.mean(lam[1:] > 1 - eps):.4f}; Haar prediction {np.mean(haar > 1 - eps):.4f}")

    # ---- best K nonreal conjugate pairs
    reps = [k for k in range(1, m) if k < m - k]
    reps.sort(key=lambda k: -lam[k])
    sel = np.array(reps[:K])
    sl = lam[sel]
    out(f"best {K} pairs: max {sl.max():.6f}, min {sl.min():.6f}, mean {sl.mean():.6f}; "
        f"r(1-mean) = {r*(1-sl.mean()):.3f}, r(1-min) = {r*(1-sl.min()):.3f}")

    def psi_vals(t, pts):
        return np.exp(2j * np.pi * t * lg[pts] / N1)

    # ---- packets on the coset C = g^2 H, deletion of z = g^2
    Cpts = pw[2 + 4 * np.arange(m)]
    Xpts = Cpts[1:]
    TC = Tmat(Cpts)
    TX = TC[1:, 1:]
    Psi_C = np.stack([psi_vals(t, Cpts) for t in sel], axis=1)
    phases = {"all ones": np.ones(K, complex)}
    for s in range(4):
        phases[f"random seed {s}"] = np.exp(2j * np.pi * np.random.default_rng(100 + s).uniform(size=K))
    phases["aligned at z"] = np.conj(Psi_C[0])
    ev_X = np.linalg.eigvalsh(TX)
    out(f"lambda_max(T_X) (coset minus z, |X| = {len(Xpts)}) = {ev_X[-1]:.6f}")
    # Theorem of record: D
    Qmask = np.zeros(p, bool)
    Qmask[pw[0::2]] = True
    Dpts = np.array([x for x in range(2, p) if Qmask[x] and chi[(1 - x) % p] == 1])
    assert len(Dpts) == (p - 5) // 4
    TD = Tmat(Dpts)
    evD = np.linalg.eigvalsh(TD)
    out(f"|D| = {len(Dpts)}; lambda_max(M) = {evD[-1]:.6f}, second {evD[-2]:.6f}")
    Psi_D = np.stack([psi_vals(t, Dpts) for t in sel], axis=1)
    # K kernel of identity (3) on Q: K(x,y)=1 iff x != y and chi(x-y) = -1
    for name, b in phases.items():
        f = np.real(Psi_C @ b)
        q_C = rq(TC, f)
        fx = f[1:]
        q_X = rq(TX, fx)
        f4 = np.sum(f ** 4) / (m * K * K)
        npos, nneg = int(np.sum(fx > 0)), int(np.sum(fx < 0))
        # identity (3) with the genuine kernel (mask D) on the support X
        fp, fm = np.maximum(fx, 0), np.maximum(-fx, 0)
        Kmat = ((chi[(Xpts[:, None] - Xpts[None, :]) % p] == -1)).astype(float)
        lhs = r * fx @ TX @ fx
        rhs = fx.sum() ** 2 - fx @ fx - 2 * fp @ Kmat @ fp - 2 * fm @ Kmat @ fm + 4 * fp @ Kmat @ fm
        # the same formula with the mask X as ratio mask: every ratio of two points of C lies in H
        model = (fx.sum() ** 2 - fx @ fx - 2 * (fx.sum() ** 2 - fx @ fx)) / (r * (fx @ fx))
        fd = np.real(Psi_D @ b)
        q_D = rq(TD, fd)
        out(f"[{name}] RQ on C = {q_C:.6f} (mean eig {sl.mean():.6f}); RQ on X = {q_X:.6f}; "
            f"sum f^4/(m k^2) = {f4:.3f} (bound 0.75); top-{B} mass on X = {top_mass(fx, B):.4f} "
            f"(bound sqrt(3B/m) = {math.sqrt(3*B/m):.4f}); signs +{npos}/-{nneg}; "
            f"identity (3) residual {abs(lhs-rhs):.1e}; mask-X formula / (r||f||^2) = {model:.4f}")
        out(f"    same packet on D: RQ = {q_D:.6f}; top-{B} mass = {top_mass(fd, B):.4f}; "
            f"signs +{int(np.sum(fd>0))}/-{int(np.sum(fd<0))}; |sum f_D| = {abs(fd.sum()):.1f} "
            f"(bound k(r+1)/2 = {K*(r+1)/2:.1f}); sum f_D^4/(|D| k^2) = {np.sum(fd**4)/(len(Dpts)*K*K):.3f}")
    # Random phases on D: distribution
    qs = []
    for s in range(200):
        b = np.exp(2j * np.pi * np.random.default_rng(1000 + s).uniform(size=K))
        qs.append(rq(TD, np.real(Psi_D @ b)))
    qs = np.array(qs)
    out(f"D, 200 random phase draws on the quartic modes: RQ min {qs.min():.4f}, median {np.median(qs):.4f}, max {qs.max():.4f}")
    # Max over the real span of the 2K functions Re psi_j, Im psi_j on D (all amplitudes, not only unit)
    def span_max(Psi, T):
        P = np.concatenate([Psi.real, Psi.imag], axis=1)
        A = P.T @ T @ P
        Bm = P.T @ P
        w, V = np.linalg.eigh(Bm)
        keep = w > 1e-9 * w.max()
        W = V[:, keep] / np.sqrt(w[keep])
        return float(np.linalg.eigvalsh(W.T @ A @ W)[-1]), float(w.min() / w.max())
    smax, cond = span_max(Psi_D, TD)
    out(f"D: max RQ over the whole span of the selected quartic modes = {smax:.4f}")
    # Gram matrix of the 2K complex restricted characters on D
    Full = np.concatenate([Psi_D, np.conj(Psi_D)], axis=1)
    Gr = Full.conj().T @ Full / len(Dpts)
    off = Gr - np.diag(np.diag(Gr))
    eg = np.linalg.eigvalsh(Gr)
    out(f"D: Gram of the {2*K} restricted characters / |D|: max |offdiag| = {np.max(np.abs(off)):.4f} "
        f"(bound (r+1)/(2|D|) = {(r+1)/(2*len(Dpts)):.4f}); eigenvalues in [{eg.min():.3f}, {eg.max():.3f}]")
    # single-character tests on D versus Lambda_Q/2
    Qpts = pw[0::2]
    wq = chi[(1 - Qpts) % p].astype(float)
    LamQ = np.real(np.fft.fft(wq)) / r  # eigenvalue of T_Q at eta_t, t = index mod n
    single = [rq(TD, Psi_D[:, j]) for j in range(K)]
    lq = LamQ[sel % n]
    out(f"D: single restricted characters: RQ mean {np.mean(single):.4f}; Lambda_Q/2 mean {np.mean(lq)/2:.4f}; "
        f"max |RQ - Lambda_Q/2| = {np.max(np.abs(np.array(single) - lq/2)):.4f}")
    # best K nonreal pairs of characters of Q itself, on D
    repsQ = [t for t in range(1, n) if t < n - t]
    repsQ.sort(key=lambda t: -LamQ[t])
    selQ = np.array(repsQ[:K])
    PsiQD = np.stack([np.exp(2j * np.pi * t * (lg[Dpts] // 2) / n) for t in selQ], axis=1)
    smaxQ, _ = span_max(PsiQD, TD)
    qsQ = [rq(TD, np.real(PsiQD @ np.exp(2j * np.pi * np.random.default_rng(5000 + s).uniform(size=K)))) for s in range(50)]
    out(f"D with the best {K} Q-modes (Lambda_Q min {LamQ[selQ].min():.4f}): random-phase RQ median {np.median(qsQ):.4f}, "
        f"max over span {smaxQ:.4f}")
    # interval control
    Ipts = np.arange(1, (p - 5) // 4 + 1)
    TI = Tmat(Ipts)
    PsiI = np.stack([psi_vals(t, Ipts) for t in sel], axis=1)
    qsI = [rq(TI, np.real(PsiI @ np.exp(2j * np.pi * np.random.default_rng(7000 + s).uniform(size=K)))) for s in range(50)]
    smaxI, _ = span_max(PsiI, TI)
    out(f"interval [1,(p-5)/4], quartic modes: random-phase RQ median {np.median(qsI):.4f}, max over span {smaxI:.4f}; "
        f"lambda_max(T_I) = {np.linalg.eigvalsh(TI)[-1]:.4f}")

    # ---- ratio counts for (1)
    def counts(A):
        A = np.asarray(A)
        la = lg[A]
        d = (la[None, :] - la[:, None]) % N1  # log of y/x
        off = ~np.eye(len(A), dtype=bool)
        d = d[off]
        u = pw[d]
        inD = (chi[(1 - u) % p] == 1)
        inX4 = (d % 4 == 0)
        inX = (d % 4 == 2) & (d != 2)
        tot = len(d)
        return (1 - inD.mean(), 1 - inX4.mean(), 1 - inX.mean(), inX.mean(), tot)
    rngA = np.random.default_rng(7)
    for v in (int(math.ceil(0.99 * r)), int(2 * r)):
        for label, pool in (("A random in Q", Qpts), ("A in X_4", Hpts), ("A in coset C", Cpts)):
            res = np.array([counts(rngA.choice(pool, v, replace=False))[:4] for _ in range(20)])
            mn = res.min(axis=0)
            mx = res.max(axis=0)
            out(f"ratio fractions, v={v}, {label} (20 trials, min..max): outside D {mn[0]:.3f}..{mx[0]:.3f}; "
                f"outside X_4 {mn[1]:.3f}..{mx[1]:.3f}; outside X {mn[2]:.3f}..{mx[2]:.3f}; inside X {mn[3]:.3f}..{mx[3]:.3f}")
    # weighted (1) with mask X
    worst = np.inf
    for s in range(20):
        supp = rngA.choice(Qpts, 400, replace=False)
        h = rngA.exponential(size=400) * (rngA.uniform(size=400) < 0.7)
        la = lg[supp]
        d = (la[None, :] - la[:, None]) % N1
        outX = ~((d % 4 == 2) & (d != 2))
        np.fill_diagonal(outX, False)
        lhs = h @ outX @ h
        rhs = h.sum() ** 2 / 2 - h @ h
        worst = min(worst, lhs - rhs)
    out(f"weighted (1), mask X, 20 random weights on 400 points: min(LHS - RHS) = {worst:.3f} (must be >= 0)")


def main():
    ps = [int(a) for a in sys.argv[1:]] or [4001]
    for p in ps:
        run(p, lambda s: print(s, flush=True))


if __name__ == "__main__":
    main()
