"""R346 audit: numerical test of Lemma 3 (Chebyshev harmonics of the Jacobi kernel) and of Lemma 4.

Finite evidence only (binary64). For each field order q (primes p = 1 mod 4 and squares q = r^2):
  k(j) = r^{-1} sum_{x in Q} chi(1-x) j(x) on G = Z/n (discrete-log order, x_i = g^{2i}),
  H_l(x_i) = M^{-1} sum_j T_l(k(j)) conj(j(x_i)),   M = n/r.
Checks: H_1 = s exactly; sup_{x != 1} |H_l(x)| against l (the Katz bound (13));
E_Q H_l conj(H_j) against 1_{l=j} (14); H_l(1)/r; the identity (12) on random rectangles;
the multiplier J = 1_{x != 1} sum_{l <= L} l^{-1} H_l: sup norm, L^2 norm, L^3 moment against the
bound 216 + 33 log(1.01 L/6) of Lemma 4 at small L.
Also: direct evaluation of the hypergeometric sum for l = 2 at one prime (elliptic-curve form).
Uses the field and kernel code of research/paley-345-audit-rectangles.py (imported by path).
Usage: python3 paley-346-audit-lemma3.py
"""
import importlib.util, math, os, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("r345", os.path.join(HERE, "paley-345-audit-rectangles.py"))
r345 = importlib.util.module_from_spec(spec); spec.loader.exec_module(r345)


def harmonics(k, Lmax):
    # T_l(k) by the three-term recurrence
    T = [np.ones_like(k), k.copy()]
    for l in range(2, Lmax + 1):
        T.append(2 * k * T[-1] - T[-2])
    return T


def main():
    t0 = time.time()
    rng = np.random.default_rng(346)
    cases = [(4001, False), (9973, False), (10009, False), (31, True), (43, True), (59, True), (67, True)]
    Lmax = 12
    for r0, square in cases:
        q, n, rr, s, k = r345.kernel(r0, square)
        M = n / rr; m = int(math.floor(M))
        lab = f"q={r0}^2={q}" if square else f"p={q}"
        T = harmonics(k, 2 * Lmax)
        # H_l(x_i) = M^-1 sum_j T_l(k_j) e^{-2 pi i ij/n} = fft(T_l)/M
        H = [None] + [np.fft.fft(T[l]) / M for l in range(1, 2 * Lmax + 1)]
        print(f"\n== {lab}: n={n} r={rr:.3f} M={M:.3f} m={m}")
        print(f"   H_1 - s: max abs {np.abs(H[1] - s).max():.2e}")
        line = []
        for l in range(1, Lmax + 1):
            sup = np.abs(H[l][1:]).max()
            line.append(f"l={l}: sup|H_l|={sup:.4f} ratio {sup/l:.3f}")
        print("   " + "; ".join(line[:6])); print("   " + "; ".join(line[6:]))
        G = np.array([[np.mean(H[a] * np.conj(H[b])).real for b in range(1, 9)] for a in range(1, 9)])
        print(f"   E_Q H_l conj H_j, l,j<=8: diag min {np.diag(G).min():.4f} max {np.diag(G).max():.4f}; max |offdiag| {np.abs(G - np.diag(np.diag(G))).max():.4f}")
        print("   H_l(1)/r for l=1..8: " + " ".join(f"{H[l][0].real/rr:+.4f}" for l in range(1, 9)))
        # identity (12) on random rectangles, l = 1..4
        err = 0.0
        for _ in range(3):
            A = rng.choice(n, m, replace=False); B = rng.choice(n, m, replace=False)
            i = np.arange(n)
            PA = np.exp(2j * np.pi * np.outer(i, A) / n).sum(1) / math.sqrt(m)
            PB = np.exp(2j * np.pi * np.outer(i, B) / n).sum(1) / math.sqrt(m)
            D = (A[:, None] - B[None, :]) % n
            for l in range(1, 5):
                lhs = np.mean(H[l] * PA * np.conj(PB))
                rhs = (m / M) * T[l][D].sum() / m ** 2
                err = max(err, abs(lhs - rhs))
        print(f"   identity (12), 3 random rectangles, l=1..4: max |lhs - rhs| {err:.2e}")
        # Lemma 4 multiplier at small L
        for L in (4, 8, 12):
            J = sum(H[l] / l for l in range(1, L + 1)); J = J.copy(); J[0] = 0
            S = sum(1 / l for l in range(1, L + 1))
            m3 = np.mean(np.abs(J) ** 3)
            print(f"   L={L}: S={S:.3f} sup|J|={np.abs(J).max():.3f} (D=L={L}) ||J||_2^2={np.mean(np.abs(J)**2):.4f} (sum b^2={sum(1/l**2 for l in range(1,L+1)):.4f}) E|J|^3={m3:.3f} (Lemma-4 bound {216+33*math.log(1.01*L/6):.1f})")
    # direct l = 2 check at p = 4001 via the elliptic-curve formula:
    # H_2(x) = (2/r) sum_{y in Q} chi((1-y)(1-x/y)) for x != 1 (derived in the audit), |H_2| <= 2 + 1/r by Hasse
    p = 4001
    q, n, rr, s, k = r345.kernel(p, False)
    M = n / rr
    T = harmonics(k, 2)
    H2 = np.fft.fft(T[2]) / M
    F = r345.Field(p, False); g, pw, lg = F.log_table()
    chi = lambda y: 0 if y % p == 0 else (1 if lg[y % p] % 2 == 0 else -1)
    Qs = [int(pw[2 * i]) for i in range(n)]
    worst = 0.0
    for idx in list(range(1, 40)) + list(rng.choice(np.arange(1, n), 40, replace=False)):
        x = Qs[idx]
        tot = 0
        for y in Qs:
            xy = x * pow(y, p - 2, p) % p
            tot += chi((1 - y) * (1 - xy))
        val = 2 * tot / rr
        worst = max(worst, abs(val - H2[idx].real) + abs(H2[idx].imag))
    print(f"\n== p=4001 direct l=2 formula H_2(x) = (2/r) sum_y chi((1-y)(1-x/y)) on 79 points: max deviation from FFT value {worst:.2e}")
    print(f"\nelapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
