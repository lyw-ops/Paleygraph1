#!/usr/bin/env python3
"""R335 finite checks for research/claude-conjecture-26-reduction-335.md.

Binary64 diagnostics only.  Nothing here proves an asymptotic statement.

Replay:
  .venv/bin/python -B research/paley-335-conjecture-26-check.py \
      | cmp - research/paley-335-conjecture-26-check.jsonl

Objects.  q = p or q = r^2 (p, r odd primes, q = 1 mod 4), Q the nonzero
squares of F_q, n = (q-1)/2, s(a) = chi(1-a) on Q, K = F diag(s) F^{-1} on
vectors indexed by Z_n (the characters of the cyclic group Q).  Orientation
sigma = +1 uses K, sigma = -1 uses -K.

Cold orbit (zero floor, root weight one):
  z_0 = 0, phi(z)(0) = sqrt(z(0)^2 + 4), phi(z)(k) = |z(k)| for k != 0,
  z_{t+1} = (z_t + sigma K phi(z_t)) / 2,
  a_t = z_t(0), exp(gamma_t) = (phi_t(0) + a_t)/2, g_t = sum(phi_t)/(2 sqrt n),
  rho_N = mean_{t<N} exp(gamma_t), rhobar_N = mean_{t<N} exp(-gamma_t).

Record kinds written to stdout (one JSON object per line):
  fixed_depth  : max_t |a_t|, rho_N, the model pairing mu_t and the stability
                 inequality Delta_t <= (1/2) sum_{s<t} |a_s| of the report.
  drift        : the summed cone drift identity and the one-sided inequalities
                 (square-root form and the linear form of Proposition B1)
                 for an explicit cone row (basic row; subfield row at squares).
  square_track : at squares, exact kappa and the lower bounds on the least
                 row norms that the one-sided inequalities force.
"""
import json
import math
import sys

import numpy as np

DEPTH = 32
PREFIXES = (1, 2, 4, 8, 16, 32)

PRIMES = (1009, 4001, 16001, 64013, 256057, 1000033, 4000037)
SQUARE_ROOTS = (31, 61, 127, 251, 499, 1009, 1999)
DRIFT_PRIMES = (1009, 16001)
DRIFT_SQUARE_ROOTS = (31, 61, 127)
TRACK_SQUARE_ROOTS = (31, 61, 127)


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    i = 3
    while i * i <= m:
        if m % i == 0:
            return False
        i += 2
    return True


def prime_factors(m):
    out = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def sign_array_prime(p):
    """s_j = chi(1 - h^j), h = g^2, j in Z_n, for the prime field F_p."""
    assert is_prime(p) and p % 4 == 1
    fac = prime_factors(p - 1)
    g = next(c for c in range(2, p)
             if all(pow(c, (p - 1) // f, p) != 1 for f in fac))
    powers = np.ones(1, dtype=np.int64)
    step = g
    while len(powers) < p - 1:
        powers = np.concatenate([powers, powers * step % p])
        step = step * step % p
    powers = powers[:p - 1]
    assert powers[-1] * g % p == 1
    log = np.zeros(p, dtype=np.int64)
    log[powers] = np.arange(p - 1)
    n = (p - 1) // 2
    hj = powers[0:p - 1:2]
    y = (1 - hj) % p
    s = np.where(log[y] % 2 == 0, 1.0, -1.0)
    s[0] = 0.0
    assert len(s) == n
    return s, None


def sign_array_square(r):
    """Same for F_{r^2} = F_r[i]/(i^2 - c), c a nonresidue mod r.

    Also returns the indicator on Q (index j <-> h^j) of the subfield F_r^*.
    Elements are coded as x + r*y for x + y*i.
    """
    assert is_prime(r) and r % 2 == 1
    c = next(c for c in range(2, r) if pow(c, (r - 1) // 2, r) == r - 1)
    q = r * r

    def mul(x1, y1, x2, y2):
        return ((x1 * x2 + c * (y1 * y2 % r)) % r, (x1 * y2 + y1 * x2) % r)

    def power(x, y, e):
        rx, ry = 1, 0
        while e:
            if e & 1:
                rx, ry = mul(rx, ry, x, y)
            x, y = mul(x, y, x, y)
            e >>= 1
        return rx, ry

    fac = prime_factors(q - 1)
    gen = None
    for code in range(r, q):
        gx, gy = code % r, code // r
        if all(power(gx, gy, (q - 1) // f) != (1, 0) for f in fac):
            gen = (gx, gy)
            break
    px = np.ones(1, dtype=np.int64)
    py = np.zeros(1, dtype=np.int64)
    sx, sy = gen
    while len(px) < q - 1:
        nx = (px * sx + c * (py * sy % r)) % r
        ny = (px * sy + py * sx) % r
        px = np.concatenate([px, nx])
        py = np.concatenate([py, ny])
        sx, sy = mul(sx, sy, sx, sy)
    px = px[:q - 1]
    py = py[:q - 1]
    assert mul(int(px[-1]), int(py[-1]), gen[0], gen[1]) == (1, 0)
    log = np.zeros(q, dtype=np.int64)
    log[px + r * py] = np.arange(q - 1)
    hx = px[0:q - 1:2]
    hy = py[0:q - 1:2]
    yx = (1 - hx) % r
    yy = (-hy) % r
    s = np.where(log[yx + r * yy] % 2 == 0, 1.0, -1.0)
    s[0] = 0.0
    sub = (hy == 0).astype(float)
    assert int(sub.sum()) == r - 1
    return s, sub


class Field:
    def __init__(self, kind, base):
        self.kind = kind
        self.base = base
        if kind == "prime":
            self.q = base
            self.s, self.sub = sign_array_prime(base)
        else:
            self.q = base * base
            self.s, self.sub = sign_array_square(base)
        self.n = (self.q - 1) // 2
        n = self.n
        s = self.s
        # s is even under j -> -j, so K is real symmetric.
        assert np.array_equal(s[1:], s[1:][::-1])
        self.lam = np.fft.fft(s).real
        self.x = self.lam / math.sqrt(n)

    def K(self, v):
        return np.fft.fft(self.s * np.fft.ifft(v)).real


def phi_cold(z):
    out = np.abs(z)
    out[0] = math.sqrt(z[0] * z[0] + 4.0)
    return out


def fmt(v):
    return float("%.9e" % v)


def emit(rec):
    sys.stdout.write(json.dumps(rec, sort_keys=True) + "\n")


def fixed_depth(fld, sigma):
    n = fld.n
    rn = math.sqrt(n)
    z = np.zeros(n)
    w = np.zeros(n)          # model orbit W_t (normalized scale)
    a_hist = []
    eg = []
    mu = []
    worst_stab = -1.0
    cum_abs_a = 0.0
    for t in range(DEPTH):
        a = z[0]
        ph = phi_cold(z)
        a_hist.append(a)
        eg.append((ph[0] + a) / 2.0)
        delta = float(np.linalg.norm(rn * z - w) / rn)
        worst_stab = max(worst_stab, delta - 0.5 * cum_abs_a)
        cum_abs_a += abs(a)
        mu.append(float(np.dot(fld.x, np.abs(w)) / n))
        z = 0.5 * (z + sigma * fld.K(ph))
        w = 0.5 * (w + 2.0 * sigma * fld.x + sigma * fld.K(np.abs(w)))
    a_arr = np.array(a_hist)
    eg = np.array(eg)
    rec = {
        "kind": "fixed_depth", "field": fld.kind, "base": fld.base,
        "q": fld.q, "n": n, "sigma": sigma, "depth": DEPTH,
        "max_abs_a": fmt(np.max(np.abs(a_arr))),
        "max_abs_a_times_sqrt_q": fmt(np.max(np.abs(a_arr)) * math.sqrt(fld.q)),
        "max_abs_mu": fmt(max(abs(m) for m in mu)),
        "max_abs_mu_times_sqrt_q": fmt(max(abs(m) for m in mu) * math.sqrt(fld.q)),
        "stability_slack_max": fmt(worst_stab),
        "stability_ok": bool(worst_stab <= 1e-12),
        "rho_minus_1": {str(N): fmt(float(np.mean(eg[:N])) - 1.0) for N in PREFIXES},
        "rhobar_minus_1": {str(N): fmt(float(np.mean(1.0 / eg[:N])) - 1.0) for N in PREFIXES},
    }
    emit(rec)


def cone_row(fld, sigma, tau, which):
    """Spectrum w (sum sqrt n) of a row supported on {1} u {sigma*s = tau}."""
    n = fld.n
    s_or = sigma * fld.s
    if which == "basic":
        F = np.where(s_or == tau, 2.0 / (1.0 + math.sqrt(fld.q)), 0.0)
        F[0] = 1.0
    else:
        F = fld.sub.copy()
    assert np.all(F[(s_or == -tau)] == 0.0)
    w = np.fft.fft(F).real / math.sqrt(n)
    return w


def drift(fld, sigma, tau, which, N):
    n = fld.n
    rn = math.sqrt(n)
    w = cone_row(fld, sigma, tau, which)
    min_w = float(np.min(w))
    proj = 0.5 * (w - np.mean(w) - tau * sigma * fld.K(w))   # P_{-tau} w
    z = np.zeros(n)
    lhs = 0.0
    sum_g = 0.0
    sum_root = 0.0
    for t in range(N):
        ph = phi_cold(z)
        act = 0.5 * (ph - tau * z)          # A_{-tau,t}
        lhs += float(np.dot(act, w))
        sum_g += float(np.sum(ph)) / (2.0 * rn)
        sum_root += float(act[0])
        z = 0.5 * (z + sigma * fld.K(ph))
    rhs = sum_g + tau * float(np.dot(z, w))
    bulk = math.sqrt(max(float(np.dot(w, w)) - 1.0, 0.0))   # ||w - Jw||
    one_sided_lhs = w[0] * sum_root / N
    rec = {
        "kind": "drift", "field": fld.kind, "base": fld.base, "q": fld.q,
        "sigma": sigma, "cone": tau, "row": which, "N": N,
        "row_min_spectrum": fmt(min_w),
        "row_opposite_projection_norm": fmt(float(np.linalg.norm(proj))),
        "row_root": fmt(w[0]), "row_bulk_norm_sq": fmt(bulk * bulk),
        "identity_residual": fmt(abs(lhs - rhs)),
        "mean_g": fmt(sum_g / N),
        "end_norm_sq_over_2N": fmt(float(np.dot(z, z)) / (2.0 * N)),
        "one_sided_lhs": fmt(one_sided_lhs),
        "one_sided_rhs": fmt(1.0 + bulk * math.sqrt(2.0 / N)),
        "one_sided_ok": bool(one_sided_lhs <= 1.0 + bulk * math.sqrt(2.0 / N) + 1e-12),
        "linear_rhs": fmt(1.0 + bulk * bulk / N),
        "linear_ok": bool(one_sided_lhs <= 1.0 + bulk * bulk / N + 1e-12),
    }
    emit(rec)


def square_track(fld, sigma):
    """Exact theta values at prime squares: theta_+ = r-1, theta_- = (r+1)/2
    for sigma = +1, exchanged for sigma = -1.  kappa = theta_-/sqrt n in the
    orientation in use."""
    r = fld.base
    n = fld.n
    rn = math.sqrt(n)
    kappa = ((r + 1) / 2.0 if sigma == 1 else (r - 1.0)) / rn
    N_max = 64 * r
    z = np.zeros(n)
    s_plus = 0.0
    s_minus = 0.0
    need_minus = 0.0     # lower bound forced on D_-^2 by kappa*rho_N <= 1 + D_- sqrt(2/N)
    need_plus = 0.0      # lower bound forced on D_+^2 by rhobar_N/kappa <= 1 + D_+ sqrt(2/N)
    lin_minus = 0.0      # max_N N (kappa*rho_N - 1) <= D_-^2      (Proposition B1)
    lin_plus = 0.0       # max_N N (rhobar_N/kappa - 1) <= D_+^2   (Proposition B1)
    marks = {}
    checkpoints = {r // 4, r, 4 * r, 16 * r, 64 * r}
    for t in range(N_max):
        ph = phi_cold(z)
        s_plus += (ph[0] + z[0]) / 2.0
        s_minus += (ph[0] - z[0]) / 2.0
        z = 0.5 * (z + sigma * fld.K(ph))
        N = t + 1
        up = kappa * s_plus / N - 1.0
        dn = s_minus / (N * kappa) - 1.0
        if up > 0:
            need_minus = max(need_minus, up * up * N / 2.0)
        if dn > 0:
            need_plus = max(need_plus, dn * dn * N / 2.0)
        lin_minus = max(lin_minus, up * N)
        lin_plus = max(lin_plus, dn * N)
        if N in checkpoints:
            marks[str(N)] = {
                "rho": fmt(s_plus / N),
                "kappa_rho": fmt(kappa * s_plus / N),
                "norm_sq": fmt(float(np.dot(z, z))),
            }
    rec = {
        "kind": "square_track", "base": r, "q": fld.q, "sigma": sigma,
        "kappa_exact": fmt(kappa), "N_max": N_max,
        "forced_lower_bound_D_minus_sq": fmt(need_minus),
        "forced_lower_bound_D_plus_sq": fmt(need_plus),
        "linear_forced_lower_bound_D_minus_sq": fmt(lin_minus),
        "linear_forced_lower_bound_D_plus_sq": fmt(lin_plus),
        "subfield_row_bulk_norm_sq": r - 2,
        "prefix": marks,
    }
    emit(rec)


def main():
    cache = {}

    def get(kind, base):
        if (kind, base) not in cache:
            cache[(kind, base)] = Field(kind, base)
        return cache[(kind, base)]

    for p in PRIMES:
        for sigma in (1, -1):
            fixed_depth(get("prime", p), sigma)
        if p not in DRIFT_PRIMES:
            cache.pop(("prime", p), None)
    for r in SQUARE_ROOTS:
        for sigma in (1, -1):
            fixed_depth(get("square", r), sigma)
        if r not in DRIFT_SQUARE_ROOTS:
            cache.pop(("square", r), None)
    for p in DRIFT_PRIMES:
        fld = get("prime", p)
        for sigma in (1, -1):
            for tau in (1, -1):
                for N in (8, 64, 512):
                    drift(fld, sigma, tau, "basic", N)
    for r in DRIFT_SQUARE_ROOTS:
        fld = get("square", r)
        for sigma in (1, -1):
            for tau in (1, -1):
                drift(fld, sigma, tau, "basic", 64)
            # The subfield row lies in the plus cone of K, i.e. cone sigma of sigma*K.
            for N in (8, 64, 512, 16 * r):
                drift(fld, sigma, sigma, "subfield", N)
    for r in TRACK_SQUARE_ROOTS:
        fld = get("square", r)
        for sigma in (1, -1):
            square_track(fld, sigma)


if __name__ == "__main__":
    main()
