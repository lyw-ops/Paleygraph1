"""Round 196 audit: independent numerical core (auditor's own code).

Floating-point diagnostics only (float64).  Nothing here certifies anything.

Deliberately does NOT import the two audited calls' scripts, nor
research/paley-194-nsuniv-field.py / research/paley-195-nsscan-field.py:
  * sign arrays are rebuilt here from scratch
      - primes: table of squares, powers of g^2 by doubling;
      - r^2:    F_r[t]/(t^2 - d), chi_q = chi_r o Norm;
      - p^k:    F_p[t]/(f) with f found here (t of exact order q-1), discrete-log table;
  * solver for v = K Phi(v): Picard, or Newton with GMRES on the exact Jacobian
    (a different path from the Anderson mixing used by the audited call);
    acceptance is the residual ||K Phi(v) - v||_2 in every case.

Objects (research/signed-drift.md): w_0 = 1, w_i = tau/n, W = sum w, K x = irfft(s * rfft(x)),
Phi(x) = sqrt(x^2 + 4w), A_+- = (Phi(v) +- v)/2 at v = K Phi(v).

Self-test:  .venv/bin/python -B research/paley-196-audit-core.py
"""

import sys
from math import isqrt, sqrt

import numpy as np
import scipy.fft as sf
from scipy.sparse.linalg import LinearOperator, gmres

WORKERS = 4


# ------------------------------------------------------------------ arithmetic

def factor(m):
    out = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        out.append(m)
    return out


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    return all(m % d for d in range(3, isqrt(m) + 1, 2))


def primitive_root(p):
    fs = factor(p - 1)
    for g in range(2, p):
        if all(pow(g, (p - 1) // f, p) != 1 for f in fs):
            return g
    raise ValueError(p)


def powers_mod(h, count, p):
    """h^0 .. h^(count-1) mod p by doubling (int64; needs p < 2^31)."""
    out = np.empty(count, dtype=np.int64)
    out[0] = 1
    filled = 1
    step = h % p
    while filled < count:
        m = min(filled, count - filled)
        out[filled:filled + m] = out[:m] * step % p
        filled += m
        step = step * step % p
    return out


def sign_prime(p):
    assert is_prime(p) and p % 4 == 1
    g = primitive_root(p)
    n = (p - 1) // 2
    x = np.arange(1, n + 1, dtype=np.int64)
    is_sq = np.zeros(p, dtype=bool)
    is_sq[x * x % p] = True
    pw = powers_mod(g * g % p, n, p)
    s = np.where(is_sq[(1 - pw) % p], 1, -1).astype(np.int8)
    s[0] = 0
    return s


def sign_square(r):
    """Paley localisation sign at q = r^2: s(j) = chi_q(1 - h^j), h a generator of the squares."""
    assert is_prime(r) and r % 2 == 1
    q = r * r
    n = (q - 1) // 2
    chi = np.full(r, -1, dtype=np.int8)
    chi[0] = 0
    chi[np.arange(1, r, dtype=np.int64) ** 2 % r] = 1
    d = next(u for u in range(2, r) if chi[u] == -1)

    def mul(x, y):
        return ((x[0] * y[0] + d * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)

    def power(x, e):
        acc = (1, 0)
        while e:
            if e & 1:
                acc = mul(acc, x)
            x = mul(x, x)
            e >>= 1
        return acc

    fs = factor(q - 1)
    g = next((a, 1) for a in range(r) if all(power((a, 1), (q - 1) // f) != (1, 0) for f in fs))
    h = mul(g, g)
    A = np.empty(n, dtype=np.int64)
    B = np.empty(n, dtype=np.int64)
    A[0], B[0] = 1, 0
    filled = 1
    step = h
    while filled < n:
        m = min(filled, n - filled)
        a, b = A[:m], B[:m]
        A[filled:filled + m] = (a * step[0] + d * (b * step[1] % r)) % r
        B[filled:filled + m] = (a * step[1] + b * step[0]) % r
        filled += m
        step = mul(step, step)
    norm = ((1 - A) * (1 - A) - d * (B * B % r)) % r
    s = chi[norm].astype(np.int8)
    assert s[0] == 0 and np.all(s[1:] != 0)
    return s


def _polymulmod(a, b, f, p):
    """a*b mod (monic f, low-first, len k+1) over F_p; a, b low-first lists of length k."""
    k = len(f) - 1
    prod = [0] * (2 * k - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] = (prod[i + j] + ai * bj) % p
    for i in range(2 * k - 2, k - 1, -1):
        c = prod[i]
        if c:
            for j in range(k):
                prod[i - k + j] = (prod[i - k + j] - c * f[j]) % p
            prod[i] = 0
    return prod[:k]


def _polypow(a, e, f, p):
    k = len(f) - 1
    acc = [1] + [0] * (k - 1)
    while e:
        if e & 1:
            acc = _polymulmod(acc, a, f, p)
        a = _polymulmod(a, a, f, p)
        e >>= 1
    return acc


def primitive_modulus(p, k):
    """First monic f (lexicographic in the low coefficients, base p) for which t has order q-1."""
    q = p ** k
    fs = factor(q - 1)
    one = [1] + [0] * (k - 1)
    t = [0, 1] + [0] * (k - 2)
    code = 1
    while True:
        low = [(code // p ** i) % p for i in range(k)]
        code += 1
        if low[0] == 0:
            continue
        f = low + [1]
        if _polypow(t, q - 1, f, p) != one:
            continue
        if all(_polypow(t, (q - 1) // ell, f, p) != one for ell in fs):
            return f


def sign_prime_power(p, k):
    """Sign array at q = p^k (k >= 2), by a discrete-log table.  s(j) = chi_q(1 - g^(2j))."""
    q = p ** k
    assert q % 4 == 1
    n = (q - 1) // 2
    f = primitive_modulus(p, k)
    t = [0, 1] + [0] * (k - 2)

    def matrix(c):
        # rows: coefficient vectors of t^j * c ; x (as a row vector) -> x @ M is x*c
        rows = []
        cur = list(c)
        for _ in range(k):
            rows.append(cur)
            cur = _polymulmod(cur, t, f, p)
        return np.array(rows, dtype=np.int64)

    P = np.zeros((q - 1, k), dtype=np.int32)
    P[0, 0] = 1
    filled = 1
    step = list(t)
    while filled < q - 1:
        m = min(filled, q - 1 - filled)
        P[filled:filled + m] = (P[:m].astype(np.int64) @ matrix(step)) % p
        filled += m
        step = _polymulmod(step, step, f, p)
    place = p ** np.arange(k, dtype=np.int64)
    codes = P.astype(np.int64) @ place
    dlog = np.full(q, -1, dtype=np.int64)
    dlog[codes] = np.arange(q - 1)
    assert dlog[1] == 0 and np.all(dlog[1:] >= 0), "t is not primitive"
    X = P[0:q - 1:2].astype(np.int64)            # g^(2j), j < n
    Y = (-X) % p
    Y[:, 0] = (Y[:, 0] + 1) % p
    ycode = Y @ place
    s = np.where(dlog[ycode] % 2 == 0, 1, -1).astype(np.int8)
    s[0] = 0
    return s, f


def sign_for(order):
    if "^" in order:
        p, k = map(int, order.split("^"))
    else:
        p, k = int(order), 1
    if k == 1:
        return sign_prime(p)
    if k == 2:
        return sign_square(p)
    return sign_prime_power(p, k)[0]


# ------------------------------------------------------------------ analysis

class Kernel:
    def __init__(self, sign):
        self.n = len(sign)
        j = np.arange(self.n)
        assert sign[0] == 0 and np.array_equal(sign, sign[(-j) % self.n])
        self.half = np.asarray(sign[: self.n // 2 + 1], dtype=np.float64)

    def __call__(self, x):
        return sf.irfft(self.half * sf.rfft(x, workers=WORKERS), self.n, workers=WORKERS)


def weights(n, tau):
    w = np.full(n, tau / n)
    w[0] = 1.0
    return w


def solve_picard(K, tau, tol=1e-10, max_steps=400000):
    w4 = 4.0 * weights(K.n, tau)
    v = np.zeros(K.n)
    for step in range(1, max_steps + 1):
        full = K(np.sqrt(v * v + w4))
        res = float(np.linalg.norm(full - v))
        if res <= tol:
            return v, res, step
        v = full
    raise RuntimeError(f"picard: residual {res}")


def solve_newton(K, tau, tol=1e-10, max_newton=200, warm_picard=30):
    """Newton on G(v) = v - K Phi(v) with GMRES; J = I - K diag(v/Phi)."""
    n = K.n
    w4 = 4.0 * weights(n, tau)
    v = np.zeros(n)
    for _ in range(warm_picard):
        v = K(np.sqrt(v * v + w4))
    for it in range(max_newton):
        phi = np.sqrt(v * v + w4)
        G = v - K(phi)
        res = float(np.linalg.norm(G))
        if res <= tol:
            return v, res, it
        slope = v / phi
        J = LinearOperator((n, n), matvec=lambda x: x - K(slope * x), dtype=np.float64)
        dv, _ = gmres(J, -G, rtol=1e-3, restart=60, maxiter=20)
        # damped step: accept the largest step that reduces the residual
        lam = 1.0
        while lam > 1e-4:
            trial = v + lam * dv
            if np.linalg.norm(trial - K(np.sqrt(trial * trial + w4))) < res:
                break
            lam /= 2
        v = v + lam * dv
    raise RuntimeError(f"newton: residual {res}")


def spectra(v, tau):
    w = weights(len(v), tau)
    big = (np.hypot(v, 2.0 * np.sqrt(w)) + np.abs(v)) / 2.0
    small = w / big
    return np.where(v >= 0, big, small), np.where(v >= 0, small, big)


def summary(K, v, tau):
    n = K.n
    W = 1.0 + tau * (n - 1) / n
    c = sqrt(W / n)
    Ap, Am = spectra(v, tau)
    return {
        "n": n, "tau": tau, "W": W,
        "norm_A_plus": float(np.linalg.norm(Ap)), "norm_A_minus": float(np.linalg.norm(Am)),
        "fhat_plus_0": float(Ap[0] / c), "fhat_minus_0": float(Am[0] / c), "v0": float(v[0]),
        "sector_err": max(float(np.max(np.abs(K(Ap) - Ap + c))), float(np.max(np.abs(K(Am) + Am - c)))),
        "product_err": float(np.max(np.abs(Ap * Am - weights(n, tau)) / weights(n, tau))),
    }


def averaged(K, tau, depths):
    """z_0 = 0, z_{t+1} = (z_t + K Phi(z_t))/2; Hbar_T = (1/T) sum_{t<T} H(z_t)."""
    n = K.n
    w = weights(n, tau)
    rt = np.sqrt(w)
    z = np.zeros(n)
    sm = sb = 0.0
    out = {}
    for T in range(1, max(depths) + 1):
        gam = np.arcsinh(z / (2.0 * rt))
        sm += float(gam[0])
        sb += float(np.dot(w[1:], gam[1:]))
        z = (z + K(np.sqrt(z * z + 4.0 * w))) / 2.0
        if T in depths:
            out[T] = {"z_T_0": float(z[0]), "Hbar_T": (sm + sb) / T, "Hbar_T_marked": sm / T,
                      "Hbar_T_bulk": sb / T}
    return out


def picard_marks(K, tau, steps):
    w4 = 4.0 * weights(K.n, tau)
    v = np.zeros(K.n)
    out = []
    for _ in range(steps):
        v = K(np.sqrt(v * v + w4))
        out.append(float(v[0]))
    return out


def theta_lp(sign, sigma):
    """max sum f over even f, f(0)=1, supp in {0} u {s = sigma}, fhat >= 0 (HiGHS, float)."""
    from scipy.optimize import linprog
    n = len(sign)
    half = n // 2
    pos = np.array([j for j in range(1, half + 1) if sign[j] == sigma])
    if len(pos) == 0:
        return 1.0
    mult = np.where(2 * pos == n, 1.0, 2.0)       # f(j) + f(-j)
    k = np.arange(0, half + 1)
    C = np.cos(2 * np.pi * np.outer(k, pos) / n) * mult
    res = linprog(-mult, A_ub=-C, b_ub=np.ones(len(k)), bounds=(None, None), method="highs")
    assert res.success, res.message
    return 1.0 + float(mult @ res.x)


if __name__ == "__main__":
    sys.path.insert(0, ".")
    from theta import paley_sign
    from square_control import square_field_sign

    # primes: identical array expected (same least primitive root)
    for p in (13, 101, 9413):
        assert np.array_equal(sign_prime(p), paley_sign(p)), p
    # squares / prime powers: equal up to a unit multiplier of Z/n (different generators)
    def same_up_to_unit(a, b):
        n = len(a)
        from math import gcd
        j = np.arange(n)
        return any(gcd(u, n) == 1 and np.array_equal(a[(u * j) % n], b) for u in range(1, n))
    for r in (5, 7, 13, 43):
        assert same_up_to_unit(sign_square(r), np.asarray(square_field_sign(r))), r
    assert same_up_to_unit(sign_prime_power(5, 2)[0], sign_square(5))
    assert same_up_to_unit(sign_prime_power(7, 2)[0], sign_square(7))
    assert same_up_to_unit(sign_prime_power(13, 2)[0], sign_square(13))
    s = sign_prime(9413)
    K = Kernel(s)
    v1, r1, n1 = solve_picard(K, 0.05)
    v2, r2, n2 = solve_newton(K, 0.05)
    print("picard", n1, r1, "newton", n2, r2, "diff", float(np.linalg.norm(v1 - v2)))
    print(summary(K, v1, 0.05))
    print("self-test ok")
