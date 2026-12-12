"""R346 audit: spatial moments, the trimmed distance, the product statistic D_v and the identity (40)-(41).

Finite evidence only (binary64). Notation of research/gpt-jr-low-energy-346.md, Section 4:
  P_A(x) = m^{-1/2} sum_{a in A} a(x) on Q (probability measure), E|P_A|^4 = E(A)/m^2,
  dist4(P, C) = L^2 distance from P to the L^4 ball of radius C (exact projection, bisection),
  pi_A = |P_A|^2/n, w_z(x) = pi_A(x) pi_B(zx), c(z) = sum_x w_z(x),
  D_v = sum_z (c(z) - top-v mass of w_z), v = floor(1.03 r),
  identity (41): R(A,B) = sum_z <F_z, T F_z>/n^2,  F_z(x) = P_A(x) conj P_B(zx).
Cases: random m-sets; alternating-optimized rectangles (code of research/paley-345-audit-rectangles.py,
imported by path); random m-subsets of an interval of length ceil(m^1.5) (Section 4.6.2);
coset unions with a shared subgroup and with complementary subgroups (Sections 4.8, 5.3);
the square extremals (norm-one circle, annihilator of F_r^x).
Also: the multiplier inequality (23) quantities at small L; a check of the inclusion (5) of
Proposition 1 at squares; a brute-force check of the balanced order-two subgroups (Pomerance-Ulmer).
Usage: python3 paley-346-audit-moments.py [seed]
"""
import importlib.util, math, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r345", os.path.join(HERE, "paley-345-audit-rectangles.py"))
r345 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r345)
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 346


def P(A, n):
    ind = np.zeros(n); ind[A] = 1
    # P_A(x_i) = |A|^-1/2 sum_a e^{2 pi i a i/n} = n * ifft(ind)[i] / sqrt|A|
    return n * np.fft.ifft(ind) / math.sqrt(len(A))


def dist4(Pv, C):
    a = np.abs(Pv)
    if np.mean(a ** 4) <= C ** 4:
        return 0.0
    def mag(lam):
        # nonnegative root of u + lam u^3 = a (Newton from u = a)
        u = a.copy()
        for _ in range(60):
            u = u - (u + lam * u ** 3 - a) / (1 + 3 * lam * u ** 2)
            u = np.maximum(u, 0)
        return u
    lo, hi = 0.0, 1.0
    while np.mean(mag(hi) ** 4) > C ** 4:
        hi *= 2
    for _ in range(80):
        mid = (lo + hi) / 2
        if np.mean(mag(mid) ** 4) > C ** 4:
            lo = mid
        else:
            hi = mid
    u = mag(hi)
    return float(math.sqrt(np.mean((a - u) ** 2)))


def moments(Pv):
    a = np.abs(Pv)
    return float(np.mean(a ** 3)), float(np.mean(a ** 4)), float(a.max())


def product_stats(PA, PB, s, rr, v, chunk=400):
    """D_v and sum_z <F_z, T F_z>/n^2 (identity (41)); also min over z of the per-z B2 margin."""
    n = len(PA)
    piA, piB = np.abs(PA) ** 2 / n, np.abs(PB) ** 2 / n
    Dv = 0.0; tot = 0.0 + 0.0j; ctot = 0.0; maxrq = 0.0
    idx = np.arange(n)
    for k0 in range(0, n, chunk):
        ks = np.arange(k0, min(n, k0 + chunk))
        sh = (idx[None, :] + ks[:, None]) % n
        W = piA[None, :] * piB[sh]
        c = W.sum(1)
        top = -np.partition(-W, v - 1, axis=1)[:, :v].sum(1) if v < n else c
        Dv += float((c - top).sum()); ctot += float(c.sum())
        F = PA[None, :] * np.conj(PB[sh])
        Fh = np.fft.fft(F, axis=1)
        Cc = np.fft.ifft(np.abs(Fh) ** 2, axis=1)      # C[t] = sum_i conj F_i F_{i+t}
        num = Cc @ s / rr                              # <F, T F>
        tot += num.sum()
        nrm = (np.abs(F) ** 2).sum(1)
        ok = nrm > 1e-14
        if ok.any():
            maxrq = max(maxrq, float(np.abs(num[ok] / nrm[ok]).max()))
    return Dv, tot / n ** 2, ctot, maxrq


def Rval(k, A, B, m1=None, m2=None):
    n = len(k)
    D = (np.asarray(A)[:, None] - np.asarray(B)[None, :]) % n
    return float(k[D].sum() / (len(A) * len(B)))


def energy(X, n):
    d = r345.overlaps(np.asarray(X), n)
    return float((d.astype(float) ** 2).sum())


def mixed_energy(X, Y, n):
    return float((r345.overlaps(np.asarray(X), n).astype(float) * r345.overlaps(np.asarray(Y), n)).sum())


def harm_mult(k, M, L, sigma):
    T = [np.ones_like(k), k.copy()]
    for l in range(2, L + 1):
        T.append(2 * k * T[-1] - T[-2])
    J = sum((sigma ** l) * np.fft.fft(T[l]) / M / l for l in range(1, L + 1))
    J = J.copy(); J[0] = 0
    return J


def report(label, k, s, rr, M, A, B, sigma=None, do_prod=True):
    n = len(k)
    PA, PB = P(A, n), P(B, n)
    R = Rval(k, A, B)
    a3, a4, amax = moments(PA); b3, b4, bmax = moments(PB)
    v = int(math.floor(1.03 * rr))
    line = (f"   {label}: |A|={len(A)} |B|={len(B)} R={R:+.4f} | E|P_A|^3={a3:.3f} E|P_A|^4={a4:.2f} max|P_A|={amax:.2f} "
            f"dist4(P_A,2)={dist4(PA,2.0):.3f} | E|P_B|^3={b3:.3f} E|P_B|^4={b4:.2f} dist4(P_B,2)={dist4(PB,2.0):.3f}")
    print(line)
    EA, EB, EAB = energy(A, n), energy(B, n), mixed_energy(A, B, n)
    mA, mB = len(A), len(B)
    print(f"      E(A)/m^2={EA/mA**2:.2f} E(B)/m^2={EB/mB**2:.2f} E(A,B)/(|A||B|)={EAB/(mA*mB):.2f}  E(A)/m^3={EA/mA**3:.4f}")
    if do_prod:
        Dv, tot, ctot, maxrq = product_stats(PA, PB, s, rr, v)
        print(f"      D_v (v={v})={Dv:.5f}; identity (41): sum_z <F_z,TF_z>/n^2 = {tot.real:+.6f}{tot.imag:+.1e}i vs R={R:+.6f} (diff {abs(tot-R):.1e}); sum_z c(z)={ctot:.6f}; max_z |RQ(F_z)|={maxrq:.4f}")
    if sigma is not None:
        iso = float(np.sqrt(np.mean(np.abs(PB - sigma * s * PA) ** 2)))
        out = [f"||P_B - sigma s P_A||_2={iso:.4f}"]
        for L in (4, 8):
            J = harm_mult(k, M, L, sigma)
            lhs = float(np.mean(J * PA * np.conj(PB)).real)
            rhs = float(np.mean(np.abs(J) * np.abs(PA) ** 2))
            out.append(f"L={L}: Re E J P_A conj P_B={lhs:.3f} (S={sum(1/l for l in range(1,L+1)):.3f}), E|J||P_A|^2={rhs:.3f}")
        print("      " + "; ".join(out))
    return R


def main():
    rng = np.random.default_rng(SEED)
    t0 = time.time()
    print(f"seed {SEED}")
    for r0, square, nst in [(4001, False, 120), (9973, False, 60), (10009, False, 60)]:
        q, n, rr, s, k = r345.kernel(r0, square)
        M = n / rr; m = int(math.floor(M))
        print(f"\n== p={q}: n={n} r={rr:.3f} m={m} sqrt(m)={math.sqrt(m):.3f} m^(1/4)={m**0.25:.3f} (a bound for ||P_A||_4 of every m-set)")
        # random sets: moments and energies
        e3, e4 = [], []
        for _ in range(300):
            A = rng.choice(n, m, replace=False)
            a3, a4, _ = moments(P(A, n)); e3.append(a3); e4.append(a4)
        print(f"   300 random m-sets: E|P|^3 mean {np.mean(e3):.3f} max {np.max(e3):.3f}; E(A)/m^2 mean {np.mean(e4):.3f} (claim (31): 5/2 asymptotically; finite 2 - 1/m + m^2/n = {2 - 1/m + m*m/n:.3f})")
        for i in range(2):
            A = rng.choice(n, m, replace=False); B = rng.choice(n, m, replace=False)
            report(f"random pair {i}", k, s, rr, M, A, B)
        # optimized rectangles
        rect = r345.Rect(k, m)
        res = r345.search(rect, nst, rng, "")
        for sigma in (1, -1):
            (val, A, B), vals = res[sigma]
            report(f"best sigma={sigma:+d} rectangle (sigma R={val:.4f})", k, s, rr, M, A, B, sigma=sigma)
            # third moments over all optimizer outputs are not stored; report class membership of the best
        # interval family of Section 4.6.2
        N = int(math.ceil(m ** 1.5))
        A = rng.choice(N, m, replace=False); B = rng.choice(N, m, replace=False)
        report(f"random m-subsets of an interval of length {N} (Section 4.6.2), ||V||_2^2=m/N={m/N:.3f}", k, s, rr, M, A, B)
        # coset unions with a shared subgroup H (Section 5.3) and complementary subgroups (Corollary 6)
        divs = [d for d in range(2, m + 1) if n % d == 0]
        h = max(d for d in divs if d <= m // 3) if any(d <= m // 3 for d in divs) else divs[0]
        step = n // h
        H = np.arange(0, n, step)
        nq = step
        I = rng.choice(nq, m // h, replace=False); Jq = rng.choice(nq, m // h, replace=False)
        A = (I[:, None] + H[None, :]).ravel() % n; B = (Jq[:, None] + H[None, :]).ravel() % n
        report(f"random unions of cosets of one subgroup of order {h}", k, s, rr, M, A, B)
        if r0 == 4001:
            H1 = np.arange(0, n, n // 5); H2 = np.arange(0, n, n // 16)
            A = (rng.choice(n // 5, 6, replace=False)[:, None] + H1[None, :]).ravel() % n
            B = (rng.choice(n // 16, 2, replace=False)[:, None] + H2[None, :]).ravel() % n
            report("unions of cosets of complementary subgroups of orders 5 and 16 (Corollary 6: n/|H1+H2| = 25 <= 1.03 r)", k, s, rr, M, A, B)
    # squares
    for r0 in (31, 43, 59, 67, 101):
        q, n, rr, s, k = r345.kernel(r0, True)
        M = n / rr; m = int(math.floor(M))
        print(f"\n== q={r0}^2={q}: n={n} m={m} sqrt(m)={math.sqrt(m):.3f}")
        H = np.arange(0, n, r0 + 1); v0 = (r0 + 1) // 2
        A = (H + v0) % n; B = H
        sig = 1 if Rval(k, A, B) > 0 else -1
        report("norm-one circle A = v + H, B = H", k, s, rr, M, A, B, sigma=sig)
        H0 = np.arange(0, n, r0 - 1)
        report("annihilator of F_r^x minus 0, A = B", k, s, rr, M, H0[1:], H0[1:], sigma=1)
        # inclusion (5) of Proposition 1: {j : |k(j)| = 1}
        X = np.where(np.abs(k) > 1 - 1e-9)[0]
        inH0 = X[X % (r0 - 1) == 0]; incirc = X[X % (r0 + 1) == v0]; inH = X[(X % (r0 + 1) == 0)]
        rest = sorted(set(X.tolist()) - set(inH0.tolist()) - set(incirc.tolist()))
        orders = sorted(set(n // math.gcd(int(j), n) for j in rest))
        print(f"   Proposition 1 (5): |{{|k|=1}}|={len(X)}; in H0: {len(inH0)} of {len(H0)} (incl. 0? {0 in X}); in v+H: {len(incirc)} of {m}; in H: {len(inH)}; outside H0 u (v+H): {len(rest)}, element orders {orders}")
    # balanced order-two subgroups
    exc = []
    for d in range(3, 2501):
        units = [w for w in range(1, d) if math.gcd(w, d) == 1]
        for b in range(2, d):
            if b * b % d != 1 or math.gcd(b, d) != 1:
                continue
            if all(((w < d / 2) != ((b * w) % d < d / 2)) for w in units):
                if b == d - 1 or (d % 4 == 0 and b == 1 + d // 2):
                    continue
                exc.append((d, b))
    print(f"\n== balanced order-two subgroups <b> of (Z/d)^x, 3 <= d <= 2500, other than b = -1 and (4|d, b = 1 + d/2): {exc}")
    print(f"\nelapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
