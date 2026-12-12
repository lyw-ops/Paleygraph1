"""Generation 12 replay for R348 (independent of the audit; finite evidence only).
Field setup by discrete logs; s[i] = chi(1 - g^(2i)) on Q in log coordinates.
"""
import sys, math
import numpy as np

def is_prime(m):
    if m < 2: return False
    i = 2
    while i * i <= m:
        if m % i == 0: return False
        i += 1
    return True

def setup_prime(p):
    # generator
    fac = set(); m = p - 1; f = 2
    while f * f <= m:
        while m % f == 0: fac.add(f); m //= f
        f += 1
    if m > 1: fac.add(m)
    g = next(a for a in range(2, p) if all(pow(a, (p - 1) // f, p) != 1 for f in fac))
    log = [0] * p; x = 1
    for i in range(p - 1):
        log[x] = i; x = x * g % p
    n = (p - 1) // 2
    s = np.zeros(n); x = 1; g2 = g * g % p
    for i in range(n):
        y = (1 - x) % p
        s[i] = 0 if y == 0 else (1 if log[y] % 2 == 0 else -1)
        x = x * g2 % p
    return n, s, None

def setup_square(r):
    # F_q = F_r[w], w^2 = nu, elements (a, b) = a + b w
    nu = next(a for a in range(2, r) if pow(a, (r - 1) // 2, r) == r - 1)
    q = r * r
    def mul(u, v):
        return ((u[0] * v[0] + nu * u[1] * v[1]) % r, (u[0] * v[1] + u[1] * v[0]) % r)
    for a in range(r):
        for b in range(1, r):
            gen = (a, b); x = (1, 0); log = {}
            ok = True
            for i in range(q - 1):
                if x in log: ok = False; break
                log[x] = i; x = mul(x, gen)
            if ok and len(log) == q - 1: break
        else: continue
        break
    n = (q - 1) // 2
    g2 = mul(gen, gen); s = np.zeros(n); x = (1, 0)
    inZ = np.zeros(n, dtype=bool)
    for i in range(n):
        y = ((1 - x[0]) % r, (-x[1]) % r)
        s[i] = 0 if y == (0, 0) else (1 if log[y] % 2 == 0 else -1)
        inZ[i] = (x[1] == 0)
        x = mul(x, g2)
    return n, s, inZ

def spectrum(n, s, rt):
    k = np.fft.fft(s).real / rt          # k(j), real since s is inversion-even
    assert np.abs(np.fft.fft(s).imag).max() < 1e-6
    return k

def gram(n, s, E):
    dm = (s == -1).astype(float); d = dm.sum()
    c = np.fft.fft(dm)                   # c(m) = sum over D_- of omega^(-m i); real
    assert np.abs(c.imag).max() < 1e-6
    E = np.asarray(E)
    A = c.real[(E[:, None] - E[None, :]) % n] / d
    return A

def gapT(n, s, rt):
    idx = np.where(s == 1)[0]
    M = s[(idx[:, None] - idx[None, :]) % n] / rt
    w = np.linalg.eigvalsh(M)
    return 1 - w[-1], len(idx)

def report(q, kind):
    rt = math.sqrt(q)
    if kind == 'prime': n, s, inZ = setup_prime(q)
    else: n, s, inZ = setup_square(int(round(rt)))
    k = spectrum(n, s, rt)
    b2 = 1 - k * k; b2[0] = 0
    t = q ** (-0.2)
    E = np.where(b2 <= t * t + 1e-13)[0]
    e = len(E)
    A = gram(n, s, E)
    # check Lemma 6 formula for the off-diagonal entries
    F = (-1 - rt * k[(E[:, None] - E[None, :]) % n]) / n; np.fill_diagonal(F, 1.0)
    lem6 = np.abs(A - F).max()
    w = np.linalg.eigvalsh(A)
    V = float(((w - 1) ** 2).sum())
    pos = w[w > 1e-10]
    out = dict(q=q, kind=kind, n=n, e=e, lam_min=float(w[0]), lam2=float(w[1]), lam_max=float(w[-1]),
               V=V, e2n=e * e / n, logdet_pos=float(np.log(pos).sum()), mV4=-V / 4,
               m1ml2V=-(1 - math.log(2)) * V, below_half=int((w <= 0.5).sum()), bound18=V / 0.25, lem6=float(lem6))
    # random hole of the same cardinality
    rng = np.random.default_rng(348)
    R = np.sort(rng.choice(n, size=e, replace=False))
    wr = np.linalg.eigvalsh(gram(n, s, R))
    out.update(rand_lam_min=float(wr[0]), rand_V=float(((wr - 1) ** 2).sum()), rand_logdet=float(np.log(np.maximum(wr, 1e-300)).sum()))
    g, dplus = gapT(n, s, rt)
    out.update(gap=float(g), gap_sqrt_q=float(g * rt), dplus=dplus)
    b = np.sqrt(np.maximum(b2[1:], 0))
    out.update(min_b=float(b.min()), cnt={u: int((b <= u).sum()) for u in (1e-1, 1e-2, 1e-3)},
               expect={u: round(2 * (n - 1) / math.pi * math.asin(u), 1) for u in (1e-1, 1e-2, 1e-3)})
    if kind == 'square':
        E0 = np.where(b2 <= 1e-9)[0]
        w0 = np.linalg.eigvalsh(gram(n, s, E0))
        out.update(E0=len(E0), E0_zero_eigs=int((w0 < 1e-9).sum()), E0_second=float(w0[1]), E0_first=float(w0[0]))
    return out

if __name__ == '__main__':
    for arg in sys.argv[1:]:
        kind, q = arg.split(':'); q = int(q)
        o = report(q, kind)
        print(o, flush=True)
