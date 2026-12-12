"""R345 audit: Jacobi rectangle averages R(A,B) at primes p = 1 mod 4 and at squares q = r^2.

Finite evidence only (binary64). For each field order q:
  k(j) = r^{-1} sum_{x in Q} chi(1-x) j(x) on the character group G = Z/n of Q (discrete-log order),
  R(A,B) = m^{-2} sum_{a in A, b in B} k(a-b), m = floor(n/r).
Alternating optimization of A and B (top-m rows / columns), both signs, many random and structured
starts; then overlap profiles, energies, the overlap set H of Theorem R345 (threshold 0.5001),
the finite-size versions of (9), (43)/(46), and the abstract random-subgroup controls of Section 6.2.
Usage: python3 paley-345-audit-rectangles.py [seed]
"""
import sys, math, time
import numpy as np

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 345


def is_prime(x):
    if x < 2:
        return False
    i = 2
    while i * i <= x:
        if x % i == 0:
            return False
        i += 1
    return True


def factor_set(x):
    fs, d = set(), 2
    while d * d <= x:
        while x % d == 0:
            fs.add(d); x //= d
        d += 1
    if x > 1:
        fs.add(x)
    return fs


# ---------- field arithmetic: prime field or F_{r^2} = F_r[w]/(w^2 - nu) ----------
class Field:
    def __init__(self, r, square):
        self.r, self.square = r, square
        self.q = r * r if square else r
        if square:
            self.nu = next(a for a in range(2, r) if pow(a, (r - 1) // 2, r) == r - 1)

    def mul(self, x, y):
        if not self.square:
            return x * y % self.r
        r = self.r
        a, b = x % r, x // r
        c, d = y % r, y // r
        return ((a * c + self.nu * b * d) % r) + r * ((a * d + b * c) % r)

    def one_minus(self, x):
        if not self.square:
            return (1 - x) % self.r
        r = self.r
        return ((1 - x % r) % r) + r * ((-(x // r)) % r)

    def log_table(self):
        q = self.q
        fs = factor_set(q - 1)
        for g in range(2, q):
            ok = True
            for f in fs:
                # power g^((q-1)/f)
                e, acc, base = (q - 1) // f, 1, g
                while e:
                    if e & 1:
                        acc = self.mul(acc, base)
                    base = self.mul(base, base); e >>= 1
                if acc == 1:
                    ok = False; break
            if ok:
                break
        pw = np.zeros(q - 1, dtype=np.int64)
        lg = -np.ones(q, dtype=np.int64)
        x = 1
        for i in range(q - 1):
            pw[i] = x; lg[x] = i
            x = self.mul(x, g)
        return g, pw, lg


def kernel(r0, square):
    F = Field(r0, square)
    q = F.q
    g, pw, lg = F.log_table()
    n = (q - 1) // 2
    s = np.zeros(n)
    for i in range(n):
        x = pw[2 * i]
        y = F.one_minus(x)
        s[i] = 0.0 if y == 0 else (1.0 if lg[y] % 2 == 0 else -1.0)
    rr = math.sqrt(q)
    k = np.fft.fft(s).real / rr  # k(j) = r^-1 sum_i s_i e^{-2 pi i ij/n}; k is even so sign of exponent is immaterial
    return q, n, rr, s, k


class Rect:
    def __init__(self, k, m):
        self.k, self.n, self.m = k, len(k), m
        self.fk = np.fft.fft(k)

    def conv(self, ind):
        return np.fft.ifft(self.fk * np.fft.fft(ind)).real

    def R(self, A, B):
        ind = np.zeros(self.n); ind[B] = 1
        return self.conv(ind)[A].sum() / self.m ** 2

    def alt(self, B, sigma, iters=200):
        n, m = self.n, self.m
        best = -9
        for _ in range(iters):
            ind = np.zeros(n); ind[B] = 1
            sc = sigma * self.conv(ind)
            A = np.argpartition(-sc, m - 1)[:m]
            ind = np.zeros(n); ind[A] = 1
            sc2 = sigma * self.conv(ind)
            B = np.argpartition(-sc2, m - 1)[:m]
            val = sc2[B].sum() / m ** 2
            if val <= best + 1e-14:
                break
            best = val
        return np.sort(A), np.sort(B), sigma * self.R(A, B)

    def swap_polish(self, A, B, sigma, rounds=50):
        # single-element swaps on A then B given the other (exact improvement), alternated
        n, m = self.n, self.m
        A, B = A.copy(), B.copy()
        for _ in range(rounds):
            improved = False
            for side in (0, 1):
                X, Y = (A, B) if side == 0 else (B, A)
                ind = np.zeros(n); ind[Y] = 1
                sc = sigma * self.conv(ind)
                inX = np.zeros(n, bool); inX[X] = True
                worst = X[np.argmin(sc[X])]
                cand = np.where(~inX)[0]
                bestc = cand[np.argmax(sc[cand])]
                if sc[bestc] > sc[worst] + 1e-12:
                    X = X.copy(); X[X == worst] = bestc; improved = True
                    if side == 0:
                        A = X
                    else:
                        B = X
            if not improved:
                break
        return np.sort(A), np.sort(B), sigma * self.R(A, B)


def overlaps(X, n):
    ind = np.zeros(n); ind[X] = 1
    f = np.fft.fft(ind)
    d = np.fft.ifft(f * np.conj(f)).real  # d(t) = |X cap (X+t)|
    return np.rint(d).astype(int)


def mixed(dA, dB):
    return float((dA * dB).sum())


def analyse(rect, A, B, sigma):
    n, m, k = rect.n, rect.m, rect.k
    dA, dB = overlaps(A, n), overlaps(B, n)
    EA, EB, EAB = (dA ** 2).sum() / m ** 3, (dB ** 2).sum() / m ** 3, mixed(dA, dB) / m ** 3
    aA, aB = dA / m, dB / m
    H = np.where(np.maximum(aA, aB) > 0.5001)[0]
    maxA = aA[np.arange(n) != 0].max(); maxB = aB[np.arange(n) != 0].max()
    # row means and deficits
    indB = np.zeros(n); indB[B] = 1
    rowB = sigma * rect.conv(indB) / m          # rho(x) = m^-1 sum_b sigma k(x-b)
    defA = 1 - rowB[A]                          # deficit of row a (per m)
    inA = np.zeros(n, bool); inA[A] = True
    ext = np.where(~inA)[0]
    # finite (9)/(43)/(46): for exterior x and j=1,2 good translates a_i in A with x - a_i = t_i,
    # |B cap U(B+t_i)|/m <= (1 + rho(x) + sum def_i)/2.  Check j=1 for all (x,a); j=2 for best pairs.
    setB = set(B.tolist())
    viol1 = 0; margin1 = 9.0; cov1max = 0.0
    viol2 = 0; margin2 = 9.0; cov2max = 0.0
    Bt = {}
    for x in ext:
        covs = []
        for ai, a in enumerate(A):
            t = (x - a) % n
            C = frozenset(b for b in B if (b - t) % n in setB)
            covs.append((C, defA[ai]))
            c1 = len(C) / m
            rhs = (1 + rowB[x] + defA[ai]) / 2
            cov1max = max(cov1max, c1)
            margin1 = min(margin1, rhs - c1)
            if c1 > rhs + 1e-9:
                viol1 += 1
        # j = 2: the two largest single covers
        covs.sort(key=lambda z: -len(z[0]))
        for i1 in range(min(4, len(covs))):
            for i2 in range(i1 + 1, min(4, len(covs))):
                C = covs[i1][0] | covs[i2][0]
                c2 = len(C) / m
                rhs = (1 + rowB[x] + covs[i1][1] + covs[i2][1]) / 2
                cov2max = max(cov2max, c2)
                margin2 = min(margin2, rhs - c2)
                if c2 > rhs + 1e-9:
                    viol2 += 1
    return dict(EA=EA, EB=EB, EAB=EAB, maxalphaA=maxA, maxalphaB=maxB, H=len(H),
                rowdef_mean=float(defA.mean()), rowdef_max=float(defA.max()),
                ext_rowmean_maxabs=float(np.abs(rowB[ext]).max()),
                ext_rowmean_rms=float(np.sqrt((rowB[ext] ** 2).mean())),
                cov1max=cov1max, margin1=margin1, viol1=viol1,
                cov2max=cov2max, margin2=margin2, viol2=viol2)


def search(rect, nstarts, rng, label):
    n, m = rect.n, rect.m
    out = {}
    for sigma in (1, -1):
        best = (-9, None, None)
        vals = []
        starts = []
        for _ in range(nstarts):
            starts.append(rng.choice(n, m, replace=False))
        # structured starts: an interval, multiples of a divisor-step, top-m of sigma k
        starts.append(np.arange(m))
        for d in sorted(factor_set(n)):
            if n // d >= m:
                starts.append((np.arange(m) * d) % n)
        starts.append(np.argsort(-sigma * rect.k)[:m])
        for B0 in starts:
            A, B, val = rect.alt(B0, sigma)
            A, B, val = rect.swap_polish(A, B, sigma)
            vals.append(val)
            if val > best[0]:
                best = (val, A, B)
        out[sigma] = (best, np.array(vals))
    return out


def main():
    rng = np.random.default_rng(SEED)
    t0 = time.time()
    print(f"seed {SEED}")
    cases = [(4001, False, 300), (9973, False, 150), (10009, False, 150),
             (31, True, 100), (43, True, 100), (59, True, 100), (67, True, 100), (101, True, 60)]
    for r0, square, nst in cases:
        q, n, rr, s, k = kernel(r0, square)
        M = n / rr; m = int(math.floor(M))
        rect = Rect(k, m)
        lab = f"q={r0}^2={q}" if square else f"p={q}"
        print(f"\n== {lab}: n={n} r={rr:.4f} M={M:.4f} m={m}  k(0)={k[0]:.6f} (-1/r={-1/rr:.6f})  max|k(j!=0)|={np.abs(k[1:]).max():.6f}")
        if square:
            step = r0 - 1
            H0 = np.arange(0, n, step)
            print(f"   annihilator H0 = multiples of {step}, |H0|={len(H0)} (m+1={m+1}); k on H0 minus 0: min {k[H0[1:]].min():.12f} max {k[H0[1:]].max():.12f}")
            A = H0[1:]
            print(f"   A=B=H0 minus 0: R={rect.R(A, A):.6f}  formula 1-(1+1/r)/m={1-(1+1/rr)/m:.6f}  E/m^3={(overlaps(A,n)**2).sum()/m**3:.6f} formula={(m**3-m**2+m)/m**3:.6f}")
            print(f"   spatial quotient of 1_Z: (1/r) sum_Z s = {(s[np.arange(0, n, (r0+1)//2)].sum())/rr:.6f} vs (r-2)/r={(r0-2)/r0:.6f}")
        res = search(rect, nst, rng, lab)
        for sigma in (1, -1):
            (val, A, B), vals = res[sigma]
            an = analyse(rect, A, B, sigma)
            q95 = np.quantile(vals, 0.95)
            print(f"   sigma={sigma:+d}: best sigma*R={val:.6f}  (95% quantile over starts {q95:.4f}, median {np.median(vals):.4f}); 1-sigma*R={1-val:.4f}; m/M={m/M:.4f}")
            print(f"      E(A)/m^3={an['EA']:.4f} E(B)/m^3={an['EB']:.4f} E(A,B)/m^3={an['EAB']:.4f}  max alpha_A(t!=0)={an['maxalphaA']:.4f} max alpha_B(t!=0)={an['maxalphaB']:.4f} |H(0.5001)|={an['H']}  |A cap B|={len(set(A.tolist()) & set(B.tolist()))}")
            print(f"      row deficits on A: mean {an['rowdef_mean']:.4f} max {an['rowdef_max']:.4f}; exterior row means: max|.| {an['ext_rowmean_maxabs']:.4f} rms {an['ext_rowmean_rms']:.4f}")
            print(f"      finite (9)/(46): j=1 max cover {an['cov1max']:.4f} min margin {an['margin1']:.4f} violations {an['viol1']}; j=2 max cover {an['cov2max']:.4f} min margin {an['margin2']:.4f} violations {an['viol2']}")
            print(f"      A={A.tolist()}")
            print(f"      B={B.tolist()}")
    # abstract controls of Section 6.2 item 5
    print("\n== abstract overlap-profile controls (no kernel)")
    for (N, sub, m, trials) in [(2000, 80, 31, 200), (1984, 62, 31, 200), (4000, 2 * 500, 500, 20)]:
        Es, mx = [], []
        for _ in range(trials):
            if sub == N:
                X = rng.choice(N, m, replace=False)
            else:
                X = (rng.choice(sub, m, replace=False) * (N // sub)) % N if N % sub == 0 else rng.choice(sub, m, replace=False)
            d = overlaps(X, N)
            Es.append((d ** 2).sum() / m ** 3); mx.append(d[1:].max() / m)
        print(f"   group Z/{N}, random {m}-subsets of a {'subgroup' if N % sub == 0 else 'interval'} of order {sub}: E/m^3 mean {np.mean(Es):.4f} [min {np.min(Es):.4f}, max {np.max(Es):.4f}], max nonzero overlap mean {np.mean(mx):.4f}")
    print(f"\nelapsed {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
