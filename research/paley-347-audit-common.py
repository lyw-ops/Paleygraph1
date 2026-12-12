"""R347 audit helpers: Paley cross-block data on Q for primes and prime squares.

Conventions (research/fourier.md): Q = squares, n = |Q|, Q = {g^(2i)}, characters
eta_j(g^(2i)) = exp(2 pi i j i / n), hat f(j) = sum_x f(x) eta_j(x),
s(x) = chi(1 - x), k(j) = (1/r) sum_Q s(x) eta_j(x), b_j = sqrt(1 - k(j)^2) for j != 0, b_0 = 0.
All data are indexed by the log coordinate i in Z/n.
"""
import numpy as np


def is_prime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def factor(m):
    out, d = [], 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def primitive_root(p):
    fs = factor(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fs):
            return g
    raise ValueError


def prime_data(p):
    """Return dict with n, r, s (sign on Q in log order), k, b, and log positions."""
    assert p % 4 == 1 and is_prime(p)
    n = (p - 1) // 2
    g = primitive_root(p)
    g2 = g * g % p
    # powers g2^i, i < n, computed in blocks
    B = 1 << 10
    small = np.ones(B, dtype=np.int64)
    for i in range(1, B):
        small[i] = small[i - 1] * g2 % p
    step = pow(g2, B, p)
    blocks = (n + B - 1) // B
    xs = np.empty(blocks * B, dtype=np.int64)
    cur = 1
    for b in range(blocks):
        xs[b * B:(b + 1) * B] = small * cur % p
        cur = cur * step % p
    xs = xs[:n]
    sq = np.zeros(p, dtype=np.int8)
    sq[xs] = 1  # nonzero squares
    chi = np.where(sq == 1, 1, -1).astype(np.int8)
    chi[0] = 0
    s = chi[(1 - xs) % p].astype(float)
    return finish(n, np.sqrt(p), s, xs, p)


def finish(n, r, s, xs, q):
    # k(j) = (1/r) sum_i s_i exp(2 pi i j i/n): numpy ifft has + sign and 1/n factor
    k = np.fft.ifft(s) * n / r
    assert np.max(np.abs(k.imag)) < 1e-8
    k = k.real
    b2 = 1 - k ** 2
    b = np.sqrt(np.clip(b2, 0, None))
    b[0] = 0.0
    return dict(q=q, n=n, r=r, s=s, xs=xs, k=k, b=b)


# ---- prime squares q = r^2: F_q = F_r[w], w^2 = c ----
def square_data(rr):
    assert is_prime(rr) and rr % 2 == 1
    q = rr * rr
    n = (q - 1) // 2
    c = next(a for a in range(2, rr) if pow(a, (rr - 1) // 2, rr) == rr - 1)

    def mul(x, y):
        return ((x[0] * y[0] + c * x[1] * y[1]) % rr, (x[0] * y[1] + x[1] * y[0]) % rr)

    def pw(x, e):
        res, base = (1, 0), x
        while e:
            if e & 1:
                res = mul(res, base)
            base = mul(base, base)
            e >>= 1
        return res

    fs = factor(q - 1)
    gen = None
    for a in range(rr):
        for bb in range(1, rr):
            x = (a, bb)
            if all(pw(x, (q - 1) // f) != (1, 0) for f in fs):
                gen = x
                break
        if gen:
            break
    g2 = mul(gen, gen)
    xs = []
    cur = (1, 0)
    for _ in range(n):
        xs.append(cur)
        cur = mul(cur, g2)
    leg = np.zeros(rr, dtype=int)
    for t in range(1, rr):
        leg[t * t % rr] = 1
    def chi(x):
        N = (x[0] * x[0] - c * x[1] * x[1]) % rr
        if N == 0:
            return 0
        return 1 if leg[N] else -1
    s = np.array([chi(((1 - x[0]) % rr, (-x[1]) % rr)) for x in xs], dtype=float)
    d = finish(n, float(rr), s, xs, q)
    d['subfield_logs'] = np.array([i for i, x in enumerate(xs) if x[1] == 0])
    return d


def masks(d):
    """Log-index masks on Q: one = {1}, Dp, Dm."""
    s = d['s']
    n = d['n']
    one = np.zeros(n, bool)
    one[0] = True
    Dp = (s == 1)
    Dm = (s == -1)
    return one, Dp, Dm
