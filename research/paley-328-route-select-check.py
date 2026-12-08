"""R328 route-selection check (binary64, finite evidence only).

Capped strip dispersion minimum.  For a field F_q, q = 1 mod 4, with Q the
nonzero squares, n = (q-1)/2, r = sqrt(q), s(x) = chi(1-x), D_- = {s = -1}:

    V_cap(q; e, L) = min  r^{-1} sum_{x in D_-} |g(x) - m|

over real m and conjugation-invariant probabilities mu on the nonzero
characters of Q with  B = r^{-1} sum_{D_-} g <= -1/2 + e  and the pointwise
cap  mu_j <= L/n  for every j, where g = sum_j mu_j Re j.  L = inf is the
uncapped R323 problem.  The cap forces N_eff = 1/||mu||^2 >= n/L, so it removes
the subfield packet on squares (atoms 2/(r-1), far above L/n).

Two further row kinds:
  l2_minimal_law   the strip law of least ||mu||^2 (closed form: mu_j
                   proportional to (k(j) - k0)_+), its n||mu||^2 and its raw
                   dispersion V, on primes and ordinary squares;
  r323_density     arithmetic on the saved R323 rows: n * max_j mu_j and
                   n ||mu||^2 of the returned uncapped minimizers.

Self-contained apart from reading the saved R323 JSONL: builds its own prime
and F_{r^2} tables, imports no repository module.  Primal LP in folded variables, solved with HiGHS; the reported V, B,
N_eff are re-evaluated from the returned law on every point of D_-.

Run from the repository root:
  OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
    .venv/bin/python -B research/paley-328-route-select-check.py \
    > research/paley-328-route-select-check.jsonl
"""

import json
import sys
from math import sqrt, pi, inf
from pathlib import Path

import numpy as np
from scipy.optimize import brentq, linprog

R323 = Path(__file__).resolve().parent / "paley-323-unrestricted-dispersion-check.jsonl"
CANON_PRIMES = (1009, 4001, 16001, 32009)
CANON_SQUARE_ROOTS = (31, 59, 61, 101)

PRIMES = (1009, 2017, 4001)
SQUARE_ROOTS = (19, 29, 31, 43, 59, 61)
PLANS = ((0.05, (5.0, 6.0, 8.0, 12.0, 20.0, 40.0, inf)),
         (0.01, (10.0, 12.0, 16.0, 24.0, 40.0, inf)))


def emit(row):
    print(json.dumps(row, sort_keys=True), flush=True)


def legendre_table(p):
    t = np.full(p, -1, dtype=np.int64)
    t[0] = 0
    for x in range(1, p):
        t[x * x % p] = 1
    return t


def prime_signs(p):
    """s(a) = chi(1 - g^(2a)) for a = 0..n-1, g a primitive root."""
    leg = legendre_table(p)
    n = (p - 1) // 2
    fac, m, f = [], p - 1, 2
    while f * f <= m:
        if m % f == 0:
            fac.append(f)
            while m % f == 0:
                m //= f
        f += 1
    if m > 1:
        fac.append(m)
    g = next(c for c in range(2, p) if all(pow(c, (p - 1) // f, p) != 1 for f in fac))
    h = g * g % p
    s = np.empty(n, dtype=np.int64)
    x = 1
    for a in range(n):
        s[a] = leg[(1 - x) % p]
        x = x * h % p
    assert x == 1
    return s, None


def square_signs(r):
    """Same for F_{r^2} = F_r[t]/(t^2 - nu); chi = Legendre symbol of the norm."""
    leg = legendre_table(r)
    nu = next(c for c in range(2, r) if leg[c] == -1)
    q = r * r
    n = (q - 1) // 2

    def mul(a, b):
        return ((a[0] * b[0] + nu * a[1] * b[1]) % r, (a[0] * b[1] + a[1] * b[0]) % r)

    def order_is_full(z):
        m, f, fac = q - 1, 2, []
        while f * f <= m:
            if m % f == 0:
                fac.append(f)
                while m % f == 0:
                    m //= f
            f += 1
        if m > 1:
            fac.append(m)
        for f in fac:
            e, acc, base = (q - 1) // f, (1, 0), z
            while e:
                if e & 1:
                    acc = mul(acc, base)
                base = mul(base, base)
                e >>= 1
            if acc == (1, 0):
                return False
        return True

    g = next((c0, c1) for c1 in range(1, r) for c0 in range(r) if order_is_full((c0, c1)))
    h = mul(g, g)
    s = np.empty(n, dtype=np.int64)
    sub = np.zeros(n, dtype=bool)
    x = (1, 0)
    for a in range(n):
        y = ((1 - x[0]) % r, (-x[1]) % r)
        s[a] = leg[(y[0] * y[0] - nu * y[1] * y[1]) % r]
        sub[a] = x[1] == 0
        x = mul(x, h)
    assert x == (1, 0)
    return s, sub


def solve(q, s, sub, e, L):
    n = (q - 1) // 2
    r = sqrt(q)
    half = n // 2
    assert n % 2 == 0 and s[0] == 0 and int(s.sum()) == -1
    assert all(s[a] == s[n - a] for a in range(1, n))
    rows = np.array([a for a in range(1, half + 1) if s[a] == -1])
    w = np.where(rows == half, 1.0, 2.0) / r
    assert abs(w.sum() * r - n / 2) < 1e-9
    ks = np.arange(1, half + 1)
    A = np.cos(2 * pi * np.outer(rows, ks) / n)
    b = w @ A
    I, K = A.shape
    capv = np.full(K, inf)
    if L != inf:
        capv = np.where(ks == half, L / n, 2 * L / n)
    c = np.r_[np.zeros(K), 0.0, w]
    A_ub = np.block([[A, -np.ones((I, 1)), -np.eye(I)],
                     [-A, np.ones((I, 1)), -np.eye(I)],
                     [b[None, :], np.zeros((1, 1)), np.zeros((1, I))]])
    b_ub = np.r_[np.zeros(2 * I), -0.5 + e]
    A_eq = np.r_[np.ones(K), 0.0, np.zeros(I)][None, :]
    bounds = ([(0.0, None if cv == inf else float(cv)) for cv in capv]
              + [(None, None)] + [(0.0, None)] * I)
    fit = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0], bounds=bounds,
                  method="highs")
    base = dict(q=q, n=n, e=e, cap_L=("inf" if L == inf else L),
                strip_Lmin_arcsine=pi / sqrt(12 * e))
    if fit.status == 2:
        return dict(base, status="infeasible")
    assert fit.success, fit.message
    nu = np.clip(fit.x[:K], 0.0, None)
    nu /= nu.sum()
    # unfold and re-evaluate on every point of D_-
    mu = np.zeros(n)
    for k, v in zip(ks, nu):
        if k == half:
            mu[k] += v
        else:
            mu[k] += v / 2
            mu[n - k] += v / 2
    g = np.fft.fft(mu).real
    dm = s == -1
    vals = g[dm]
    V = float(np.abs(vals - np.median(vals)).sum() / r)
    B = float(vals.sum() / r)
    neff = float(1.0 / (mu @ mu))
    out = dict(base, status="ok", V=V, lp_objective=float(fit.fun), B=B,
               strip_residual=float(B - (-0.5 + e)),
               neff_over_n=neff / n, neff_over_r=neff / r,
               max_mu_times_n=float(mu.max() * n),
               sum_Dminus_g2=float((vals ** 2).sum()),
               mean_centred_L2=float(((vals - vals.mean()) ** 2).sum()))
    if sub is not None:
        rr = int(round(r))
        ann = (np.arange(n) % (rr - 1) == 0)
        ann[0] = False
        out["subfield_annihilator_mass"] = float(mu[ann].sum())
    return out


def l2_minimal(q, s, e):
    """Least ||mu||^2 in the strip: mu_j proportional to (k(j) - k0)_+ off j = 0."""
    n = (q - 1) // 2
    r = sqrt(q)
    k = np.fft.fft(s.astype(float)).real / r

    def law(k0):
        mu = np.clip(k - k0, 0.0, None)
        mu[0] = 0.0
        return mu / mu.sum()

    def strip(k0):
        mu = law(k0)
        return float(-(mu * (1 + r * k)).sum() / (2 * r)) - (-0.5 + e)

    k0 = brentq(strip, -0.5, float(k[1:].max()) - 1e-9, xtol=1e-14)
    mu = law(k0)
    vals = np.fft.fft(mu).real[s == -1]
    return dict(kind="l2_minimal_law", q=q, n=n, e=e, k0=float(k0),
                n_norm2=float(n * (mu @ mu)), B=float(vals.sum() / r),
                V=float(np.abs(vals - np.median(vals)).sum() / r),
                mean_centred_L2=float(((vals - vals.mean()) ** 2).sum()),
                sup_abs_g_times_r=float(np.abs(np.fft.fft(mu).real[1:]).max() * r))


def find_structure(obj):
    if isinstance(obj, dict):
        if "max_mass" in obj and "effective_support" in obj:
            return obj
        for v in obj.values():
            hit = find_structure(v)
            if hit:
                return hit
    return None


def r323_density():
    for line in R323.read_text().splitlines():
        d = json.loads(line)
        st = find_structure(d)
        if not st or "q" not in d or d.get("side") != -1:
            continue
        q = d["q"]
        n = (q - 1) // 2
        emit(dict(kind="r323_density", q=q, e=d.get("e"), V=d.get("V"),
                  n_max_mu=st["max_mass"] * n, n_norm2=n / st["effective_support"]))


def main():
    fields = [("ordinary_prime", p, prime_signs(p)) for p in PRIMES]
    fields += [("ordinary_square", r * r, square_signs(r)) for r in SQUARE_ROOTS]
    for kind, q, (s, sub) in fields:
        for e, caps in PLANS:
            for L in caps:
                row = solve(q, s, sub, e, L)
                row["field"] = kind
                row["kind"] = "capped_lp"
                emit(row)
    for p in CANON_PRIMES:
        for e, _ in PLANS:
            emit(dict(l2_minimal(p, prime_signs(p)[0], e), field="ordinary_prime"))
    for r in CANON_SQUARE_ROOTS:
        for e, _ in PLANS:
            emit(dict(l2_minimal(r * r, square_signs(r)[0], e), field="ordinary_square"))
    r323_density()


if __name__ == "__main__":
    sys.exit(main())
