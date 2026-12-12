"""R349 independent audit: exact and floating-point checks.

Usage: python paley-349-audit-checks.py PART [args]
  lemma1      exact tests of the rectangular lifting lemma (1) over F_P, P = 1 mod n
  injexact    exact full-rank certificates of F_{E_t, D_-} over F_p (reduction of Section 7)
  lemma2      sample and frequency class counts against the constants of Lemma 2
  squares     prime-square controls q = r^2 (lambda_min, kernel 1_Z, test (1))
  density     finite statistics for P^+(n) >= C sqrt p and for E Y, Var Y of Theorem 4
  arcs        does some unit multiple of E_t lie in an arc of length d (Section 7 shortcut)
All finite evidence. Exact parts use integer arithmetic modulo a prime.
"""
import math
import random
import sys
import time

import numpy as np
from scipy.linalg import eigh


def factors(v):
    out = []
    f = 2
    while f * f <= v:
        if v % f == 0:
            out.append(f)
            while v % f == 0:
                v //= f
        f += 1
    if v > 1:
        out.append(v)
    return out


def isprime(v):
    if v < 2:
        return False
    f = 2
    while f * f <= v:
        if v % f == 0:
            return False
        f += 1
    return True


def eligible(lo, hi):
    return [p for p in range(lo + (1 - lo) % 4, hi + 1, 4) if p >= 5 and isprime(p)]


def rank_mod(M, P):
    """Rank of an integer matrix modulo the prime P (P < 2^31)."""
    A = np.array(M, dtype=np.int64) % P
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        if r == rows:
            break
        piv = np.flatnonzero(A[r:, c])
        if len(piv) == 0:
            continue
        i = r + piv[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        inv = pow(int(A[r, c]), P - 2, P)
        A[r] = (A[r] * inv) % P
        f = A[:, c].copy()
        f[r] = 0
        nz = np.flatnonzero(f)
        if len(nz):
            A[nz] = (A[nz] - np.outer(f[nz], A[r])) % P
        r += 1
    return r


def element_of_order(n, P):
    """An element of order n in F_P (requires n | P - 1)."""
    fs = factors(n)
    for x in range(2, P):
        g = pow(x, (P - 1) // n, P)
        if all(pow(g, n // f, P) != 1 for f in fs):
            return g
    raise ValueError


def setup_prime(p):
    """Logs, mask, hole E_t (float with margin), for p = 1 mod 4 prime."""
    n = (p - 1) // 2
    fs = factors(p - 1)
    a = next(x for x in range(2, p) if all(pow(x, (p - 1) // f, p) != 1 for f in fs))
    g = a * a % p
    squares = [1]
    for _ in range(n - 1):
        squares.append(squares[-1] * g % p)
    chi = -np.ones(p)
    chi[0] = 0
    chi[squares] = 1
    s = chi[(1 - np.array(squares)) % p]
    mask = s == -1
    k = np.fft.fft(s).real / math.sqrt(p)
    diff = 1 - k ** 2 - p ** (-0.4)
    margin = float(np.min(np.abs(diff[1:])))
    diff[0] = -1
    E = np.flatnonzero(diff <= 0)
    return dict(p=p, n=n, g=g, squares=squares, s=s, mask=mask, k=k, E=E, margin=margin)


def lam_min(mask, E):
    n = len(mask)
    d = int(mask.sum())
    c = np.fft.fft(mask.astype(float)).real / d
    A = c[(E[:, None] - E) % n]
    return float(eigh(A, eigvals_only=True, subset_by_index=[0, 0])[0])


# ---------------------------------------------------------------- lemma1
def part_lemma1(seed=349, trials=400):
    rng = random.Random(seed)
    cases = [(2, 5), (3, 7), (4, 5), (6, 7), (9, 5), (8, 3), (12, 5), (10, 7), (15, 7), (14, 5), (6, 11), (4, 13)]
    stats = dict(pass_full=0, pass_def=0, fail_full=0, fail_def_both=0, fail_def_one=0)
    worst = []
    for (m, L) in cases:
        n = m * L
        Ps = [P for P in range(n + 1, 200000, n) if isprime(P)][:2]
        zs = [element_of_order(n, P) for P in Ps]
        for _ in range(trials):
            # target sizes: choose D first, then E with max h_a around min d_u
            dens = rng.choice([0.3, 0.5, 0.7])
            D = [x for x in range(n) if rng.random() < dens]
            du = [sum(1 for x in D if x % m == u) for u in range(m)]
            mn = min(du)
            if mn == 0:
                continue
            delta = rng.choice([0, 0, 1])  # 0: (1) holds with equality allowed, 1: barely fails
            H = min(L, mn + delta)
            E = []
            for a in range(m):
                ha = rng.randint(0, H)
                if a == 0:
                    ha = H
                bs = rng.sample(range(L), ha)
                # residue a mod m and b mod L -> j by CRT
                for b in bs:
                    j = next(j for j in range(a, n, m) if j % L == b)
                    E.append(j)
            e = len(E)
            holds = max(sum(1 for j in E if j % m == a) for a in range(m)) <= mn
            if e > len(D):
                continue
            ranks = []
            for P, z in zip(Ps, zs):
                M = [[pow(z, (j * x) % n, P) for x in D] for j in E]
                ranks.append(rank_mod(M, P))
            full = max(ranks) == e
            if holds:
                if full:
                    stats['pass_full'] += 1
                else:
                    stats['pass_def'] += 1
                    worst.append((m, L, E, D, ranks))
            else:
                if full:
                    stats['fail_full'] += 1
                elif min(ranks) < e and max(ranks) < e:
                    # numerical confirmation of a genuine complex deficiency
                    F = np.exp(2j * np.pi * np.outer(E, D) / n)
                    sv = np.linalg.svd(F, compute_uv=False)
                    stats['fail_def_both'] += 1
                    if len(worst) < 3:
                        worst.append(('deficient when (1) fails', m, L, e, len(D), ranks, float(sv[-1])))
    # an exact structured failure: n = 2L, D inside the even logs, rows j and j + L
    L = 7
    n = 2 * L
    P = next(P for P in range(n + 1, 10000, n) if isprime(P))
    z = element_of_order(n, P)
    D = [0, 2, 4, 6, 8, 10]
    E = [1, 1 + L]
    r = rank_mod([[pow(z, (j * x) % n, P) for x in D] for j in E], P)
    print('lemma1 stats', stats)
    print('lemma1 counterexamples to (1) => full rank (must be empty):', [w for w in worst if w[0] != 'deficient when (1) fails'])
    print('lemma1 deficiencies when (1) fails (finite, floating sv):', [w for w in worst if w[0] == 'deficient when (1) fails'])
    print('structured failure n=14, D even, E={1,8}: rank mod', P, '=', r, '(exactly 1 over C: rows equal on even logs)')


# ---------------------------------------------------------------- injexact
def part_injexact(plist):
    rng = random.Random(7)
    for p in plist:
        t0 = time.perf_counter()
        S = setup_prime(p)
        n, E, mask, squares = S['n'], S['E'], S['mask'], S['squares']
        Dm = [squares[x] for x in np.flatnonzero(mask)]
        e, d = len(E), len(Dm)
        if e > d:
            print(p, 'e > d', e, d)
            continue
        # use a random subset of 2e columns first, all columns if that fails
        cols = rng.sample(Dm, min(d, 2 * e + 10))
        M = [[pow(y, int(j), p) for y in cols] for j in E]
        r = rank_mod(M, p)
        if r < e:
            M = [[pow(y, int(j), p) for y in Dm] for j in E]
            r = rank_mod(M, p)
        L = max(factors(n))
        print(p, 'n', n, 'P+(n)', L, 'L/sqrt p %.2f' % (L / math.sqrt(p)), 'e', e, 'd', d,
              'rank_Fp', r, 'CERTIFIED' if r == e else 'not certified', 'margin %.2e' % S['margin'],
              '%.2fs' % (time.perf_counter() - t0))


# ---------------------------------------------------------------- lemma2
def part_lemma2(plist):
    print('p n L C=L/sqrt(p) m maxh bound_h(13/50L+57/50r+1) mind bound_d((L-r-1)/2) lam_min test(1)')
    for p in plist:
        S = setup_prime(p)
        n, E, mask = S['n'], S['E'], S['mask']
        r = math.sqrt(p)
        for L in factors(n):
            m = n // L
            if m % L == 0:
                continue
            hmax = int(np.bincount(E % m, minlength=m).max())
            dmin = int(np.bincount(np.flatnonzero(mask) % m, minlength=m).min())
            if L < 0.5 * r and L != max(factors(n)):
                continue
            print(p, n, L, '%.2f' % (L / r), m, hmax, '%.1f' % (13 / 50 * L + 57 / 50 * r + 1), dmin,
                  '%.1f' % ((L - r - 1) / 2), '%.4f' % lam_min(mask, E), int(hmax <= dmin))


# ---------------------------------------------------------------- squares
def part_squares(rlist):
    for r in rlist:
        q = r * r
        nu = next(v for v in range(2, r) if pow(v, (r - 1) // 2, r) == r - 1)

        def mul(a, b):
            return ((a[0] * b[0] + nu * a[1] * b[1]) % r, (a[0] * b[1] + a[1] * b[0]) % r)

        def pw(a, e):
            out = (1, 0)
            while e:
                if e & 1:
                    out = mul(out, a)
                a = mul(a, a)
                e >>= 1
            return out
        fs = factors(q - 1)
        gen = None
        for a0 in range(r):
            for a1 in range(1, r):
                if all(pw((a0, a1), (q - 1) // f) != (1, 0) for f in fs):
                    gen = (a0, a1)
                    break
            if gen:
                break
        n = (q - 1) // 2
        g2 = mul(gen, gen)
        sq = [(1, 0)]
        for _ in range(n - 1):
            sq.append(mul(sq[-1], g2))

        def chi(z):
            if z == (0, 0):
                return 0
            N = (z[0] * z[0] - nu * z[1] * z[1]) % r
            return 1 if pow(N, (r - 1) // 2, r) == 1 else -1
        s = np.array([chi(((1 - z[0]) % r, (-z[1]) % r)) for z in sq], dtype=float)
        mask = s == -1
        k = np.fft.fft(s).real / r
        diff = 1 - k ** 2 - q ** (-0.4)
        diff[0] = -1
        E = np.flatnonzero(diff <= 0)
        lam = lam_min(mask, E)
        # kernel 1_Z: Z = F_r^x inside Q; its Fourier support is the annihilator of Z
        Zlog = [i for i, z in enumerate(sq) if z[1] == 0]
        ann = [j for j in range(n) if all((j * x) % n == 0 for x in Zlog[:2]) and all((j * x) % n == 0 for x in Zlog)]
        inE = all(j in set(E.tolist()) for j in ann)
        onD = any(mask[x] for x in Zlog)
        L = max(factors(n))
        m = n // L
        hmax = int(np.bincount(E % m, minlength=m).max())
        dmin = int(np.bincount(np.flatnonzero(mask) % m, minlength=m).min())
        print('q=%d^2' % r, 'n', n, 'e', len(E), 'd', int(mask.sum()), 'lam_min %.2e' % lam,
              '|Z|', len(Zlog), 'supp(1_Z^) in E_t', inE, 'Z meets D_-', onD,
              'P+(n)', L, 'L/r %.2f' % (L / r), 'L||n', m % L != 0, 'maxh', hmax, 'mind', dmin, 'test(1)', int(m % L != 0 and hmax <= dmin))


# ---------------------------------------------------------------- density
def part_density(X):
    X = int(X)
    spf = np.zeros(X + 1, dtype=np.int64)
    for i in range(2, int(X ** 0.5) + 1):
        if spf[i] == 0:
            blk = spf[i * i::i]
            blk[blk == 0] = i
    idx = np.flatnonzero(spf == 0)
    spf[idx] = idx
    primes = np.flatnonzero((spf == np.arange(X + 1)) & (np.arange(X + 1) >= 2))
    for x in [10 ** 5, 10 ** 6, X]:
        ps = primes[(primes % 4 == 1) & (primes <= x)]
        cnt = dict(A7=0, half=0)
        a = 0.24
        Ys = []
        inA = []
        for p in ps:
            v = int(p) - 1
            big = 1
            Y = 0.0
            while v > 1:
                f = int(spf[v])
                while v % f == 0:
                    v //= f
                big = max(big, f)
                if 2 < f <= x ** a:
                    Y += math.log(f) / math.log(x)
            cnt['A7'] += big >= 7 * math.sqrt(p)
            cnt['half'] += big > math.sqrt(p)
            Ys.append(Y)
            inA.append(big > 7 * math.sqrt(x))
        Ys = np.array(Ys)
        inA = np.array(inA)
        N = len(ps)
        al = inA.mean()
        print('x', x, 'N', N, 'P(P+(n)>=7sqrt p) %.4f' % (cnt['A7'] / N), 'P(P+(p-1)>sqrt p) %.4f' % (cnt['half'] / N),
              'alpha=P(P+>7sqrt x) %.4f' % al, 'a', a, 'EY %.4f' % Ys.mean(), 'VarY %.4f' % Ys.var(), 'a^2/2 %.4f' % (a * a / 2),
              'E[1_A Y] %.4f' % (Ys * inA).mean(), 'bound a*al - a*sqrt(al(1-al)/2) %.4f' % (a * al - a * math.sqrt(al * (1 - al) / 2)))


# ---------------------------------------------------------------- arcs
def part_arcs(plist):
    for p in plist:
        S = setup_prime(p)
        n, E = S['n'], S['E']
        d = n // 2
        best = 0
        for a in range(1, n):
            if math.gcd(a, n) != 1:
                continue
            pts = np.sort((a * E) % n)
            gaps = np.diff(np.concatenate([pts, [pts[0] + n]])) - 1
            best = max(best, int(gaps.max()))
        print(p, 'n', n, 'e', len(E), 'max over units a of the longest run missing aE_t', best, 'needed for the shortcut', n - d)


if __name__ == '__main__':
    part = sys.argv[1]
    args = sys.argv[2:]
    t0 = time.perf_counter()
    if part == 'lemma1':
        part_lemma1()
    elif part == 'injexact':
        part_injexact([int(a) for a in args])
    elif part == 'lemma2':
        part_lemma2([int(a) for a in args])
    elif part == 'squares':
        part_squares([int(a) for a in args])
    elif part == 'density':
        part_density(args[0])
    elif part == 'arcs':
        part_arcs([int(a) for a in args])
    print('elapsed %.1fs' % (time.perf_counter() - t0))
