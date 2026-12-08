"""R324 route review: binary64 checks for the L2 reformulation of the dispersion target.

Run from the repository root:

    OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
        .venv/bin/python -B research/paley-324-dispersion-proof-route-check.py

Self-contained: builds its own field tables and imports no repository module.
All numbers are binary64 diagnostics, rounded to six decimals; nothing here is an
interval certificate.

Part A ("edge" rows). For a set S of field elements, T_S is the matrix
chi(x-y)/sqrt(q) on S x S. D_+ = {x in Q : chi(1-x) = +1} is the common
neighbourhood of 0 and 1 in the Paley graph; D_- = {x in Q : chi(1-x) = -1}.
Rows report the three largest eigenvalues of T_{D_+} (ordinary orientation) and
the three smallest of T_{D_-} (reversed orientation). The free-compression
prediction for both edges is sqrt(3)/2 in absolute value.

Part B ("minimizer" rows). The R323 raw strip LP (minimize V subject to
B <= -1/2+e) is re-solved at small primes by a primal LP, and the returned law is
described by the L2 quantities used in the report.

Part C ("subfield" rows). Exact-formula checks of the square-order obstruction.
"""

import json
import os
from math import isqrt, sqrt

for _v in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from scipy.sparse.linalg import LinearOperator, eigsh

PRIMES_EDGE = (101, 401, 1009, 4001, 9001, 16001, 32009, 64013, 128021,
               256021, 512009)
SQUARE_ROOTS = (11, 19, 29, 31, 59, 61, 101, 103, 199, 211, 307, 313)
PRIMES_LP = (1009, 2017, 4001)
WIDTHS = (0.01, 0.05)
DENSE_MAX = 2500


def emit(row):
    print(json.dumps(row, sort_keys=True, allow_nan=False), flush=True)


def rnd(x):
    return round(float(x), 6)


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            return False
    return True


def legendre_table(p):
    chi = -np.ones(p)
    chi[0] = 0.
    t = np.arange(1, p, dtype=np.int64)
    chi[(t * t) % p] = 1.
    return chi


def extreme_eigs(apply, dense_matrix, m, which, count=3, dense_max=DENSE_MAX):
    """Largest (which='LA') or smallest ('SA') eigenvalues, sorted outward."""
    if m <= dense_max:
        w = np.linalg.eigvalsh(dense_matrix())
        vals = w[::-1][:count] if which == "LA" else w[:count]
        return [float(v) for v in vals], "dense"
    op = LinearOperator((m, m), matvec=apply, dtype=float)
    v0 = np.cos(0.7 * np.arange(m) + 0.3) + 1.5
    w = eigsh(op, k=count, which=which, v0=v0, tol=1e-8, ncv=90,
              maxiter=200000, return_eigenvectors=False)
    w = np.sort(w)
    vals = w[::-1] if which == "LA" else w
    return [float(v) for v in vals], "lanczos"


def prime_edges(p, force_lanczos=False):
    chi = legendre_table(p)
    kf = np.fft.rfft(chi)
    x = np.arange(p)
    om = chi[(1 - x) % p]
    Q = chi == 1
    rows = []
    for name, mask, which in (("D_plus", Q & (om == 1), "LA"),
                              ("D_minus", Q & (om == -1), "SA")):
        idx = np.flatnonzero(mask)
        m = len(idx)

        def apply(v, idx=idx):
            f = np.zeros(p)
            f[idx] = v.ravel()
            return np.fft.irfft(kf * np.fft.rfft(f), n=p)[idx] / sqrt(p)

        def dense(idx=idx):
            return chi[(idx[:, None] - idx[None, :]) % p] / sqrt(p)

        vals, method = extreme_eigs(apply, dense, m, which,
                                    dense_max=0 if force_lanczos else DENSE_MAX)
        rows.append(dict(kind="edge", field="prime", q=p, q_mod_8=p % 8, set=name,
                         size=m, side="top" if which == "LA" else "bottom",
                         eigs=[rnd(v) for v in vals], method=method,
                         sqrt_q_times_gap=rnd(sqrt(p) * (1 - abs(vals[0])))))
    return rows


def square_tables(r):
    leg = np.zeros(r, dtype=np.int64) - 1
    leg[0] = 0
    t = np.arange(1, r)
    leg[(t * t) % r] = 1
    nu = next(a for a in range(2, r) if leg[a] == -1)
    a = np.arange(r)[:, None]
    b = np.arange(r)[None, :]
    # Element a + b*t with t^2 = nu; chi is the Legendre symbol of the norm.
    chi = leg[(a * a - nu * b * b) % r].astype(float)
    om = chi[(1 - a) % r, (-b) % r]
    return chi, om


def square_edges(r):
    q = r * r
    chi, om = square_tables(r)
    kf = np.fft.rfft2(chi)
    Q = chi == 1
    rows = []
    for name, mask, which in (("D_plus", Q & (om == 1), "LA"),
                              ("D_minus", Q & (om == -1), "SA")):
        idx = np.flatnonzero(mask.ravel())
        m = len(idx)
        ia, ib = idx // r, idx % r

        def apply(v, idx=idx):
            f = np.zeros(q)
            f[idx] = v.ravel()
            out = np.fft.irfft2(kf * np.fft.rfft2(f.reshape(r, r)), s=(r, r))
            return out.ravel()[idx] / r

        def dense(ia=ia, ib=ib):
            return chi[(ia[:, None] - ia[None, :]) % r,
                       (ib[:, None] - ib[None, :]) % r] / r

        vals, method = extreme_eigs(apply, dense, m, which)
        rows.append(dict(kind="edge", field="square", q=q, r=r, r_mod_4=r % 4,
                         set=name, size=m, side="top" if which == "LA" else "bottom",
                         eigs=[rnd(v) for v in vals], method=method,
                         sqrt_q_times_gap=rnd(r * (1 - abs(vals[0])))))
    # Subfield indicator on D_plus: F_r minus {0,1}, Rayleigh quotient (r-3)/r.
    sub = np.zeros((r, r), dtype=bool)
    sub[2:, 0] = True
    assert np.all(Q[sub]) and np.all(om[sub] == 1)
    f = sub.astype(float)
    tf = np.fft.irfft2(kf * np.fft.rfft2(f), s=(r, r)) / r
    rq = float((f * tf).sum() / f.sum())
    rows.append(dict(kind="subfield", q=q, r=r, rayleigh_subfield_on_D_plus=rnd(rq),
                     exact=rnd((r - 3) / r),
                     packet_sum_D_minus_g2=rnd((r + 1) / (r - 1)),
                     packet_neff=(r - 1) // 2))
    return rows


def primitive_root(p):
    m, d, fac = p - 1, 2, []
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in fac))


def lp_minimizer(p, e):
    n = (p - 1) // 2
    r = sqrt(p)
    g = primitive_root(p)
    xs = np.array([pow(g, 2 * a, p) for a in range(n)], dtype=np.int64)
    chi = legendre_table(p)
    s = chi[(1 - xs) % p]
    a = np.arange(n)
    dm = np.flatnonzero(s == -1)
    rows_ = dm[dm <= n // 2]
    w = np.where(rows_ == n // 2, 1.0, 2.0) / r
    assert abs(w.sum() * r - len(dm)) < 1e-9
    K = np.arange(1, n // 2 + 1)
    A = np.cos(2 * np.pi * np.outer(rows_, K) / n)
    b = w @ A
    c = -0.5 + e
    R, C = A.shape
    obj = np.r_[np.zeros(C), 0., w]
    eye = np.eye(R)
    aub = np.block([[A, -np.ones((R, 1)), -eye],
                    [-A, np.ones((R, 1)), -eye],
                    [b[None, :], np.zeros((1, 1)), np.zeros((1, R))]])
    bub = np.r_[np.zeros(2 * R), c]
    aeq = np.r_[np.ones(C), 0., np.zeros(R)][None, :]
    bounds = [(0, None)] * C + [(None, None)] + [(0, None)] * R
    fit = linprog(obj, A_ub=sparse.csr_matrix(aub), b_ub=bub, A_eq=aeq, b_eq=[1.],
                  bounds=bounds, method="highs-ds")
    if not fit.success:
        raise RuntimeError(fit.message)
    nu = np.maximum(fit.x[:C], 0.)
    nu /= nu.sum()
    gq = np.cos(2 * np.pi * np.outer(a, K) / n) @ nu
    mu = np.zeros(n)
    for k, v in zip(K, nu):
        if k == n // 2:
            mu[k] += v
        else:
            mu[k] += v / 2
            mu[n - k] += v / 2
    gd = gq[dm]
    d = len(dm)
    med = float(np.median(gd))
    V = float(np.abs(gd - med).sum() / r)
    B = float(gd.sum() / r)
    l2q = float((gq ** 2).sum())
    l2d = float((gd ** 2).sum())
    l2c = float(((gd - gd.mean()) ** 2).sum())
    l2m = float(((gd - med) ** 2).sum())
    kappa = float(np.abs(gd - med).sum() / sqrt(d * l2m))
    # Atom bound of the report: mu_max <= 2(rV + r + 1)/n.
    atom_bound = 2 * (r * V + r + 1) / n
    return dict(kind="minimizer", q=p, e=e, V=rnd(V), lp_value=rnd(fit.fun), B=rnd(B),
                neff_over_n=rnd(1 / (mu @ mu) / n), neff_over_r=rnd(1 / (mu @ mu) / r),
                sum_Q_g2=rnd(l2q), sum_Dminus_g2=rnd(l2d),
                fraction_Dminus=rnd(l2d / l2q), mean_part=rnd((r * B) ** 2 / d),
                centered_L2=rnd(l2c), median_L2=rnd(l2m), flatness_kappa=rnd(kappa),
                lemma1_check=bool(2 * r * V >= l2c - 1e-9),
                atom_ok=bool(mu.max() <= atom_bound + 1e-12),
                r_times_mu_max=rnd(r * mu.max()))


def main():
    for p in PRIMES_EDGE:
        assert is_prime(p) and p % 4 == 1
    for r in SQUARE_ROOTS:
        assert is_prime(r) and r % 2 == 1
    emit(dict(kind="prediction", free_compression_edge=rnd(sqrt(3) / 2),
              note="free compression of a symmetric +-1 operator by a projection of trace 1/4"))
    for p in PRIMES_EDGE:
        for row in prime_edges(p):
            emit(row)
    # Lanczos against dense at one size, as a method check.
    for row in prime_edges(1009, force_lanczos=True):
        row["kind"] = "edge_method_check"
        emit(row)
    for r in SQUARE_ROOTS:
        for row in square_edges(r):
            emit(row)
    for p in PRIMES_LP:
        for e in WIDTHS:
            emit(lp_minimizer(p, e))


if __name__ == "__main__":
    main()
