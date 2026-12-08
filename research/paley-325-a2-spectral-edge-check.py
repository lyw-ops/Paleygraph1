"""R325 a = 2 spectral edge: binary64 and exact-integer checks for the report
research/claude-a2-spectral-edge-325.md.

Run from the repository root:

    OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
        .venv/bin/python -B research/paley-325-a2-spectral-edge-check.py \
        > research/paley-325-a2-spectral-edge-check.jsonl

Self-contained: builds its own prime and F_{r^2} tables, imports no repository
module. Eigenvalues are binary64 Lanczos or dense diagnostics rounded to six
decimals; they are not interval certificates. The character-sum rows ("sums")
are exact integers (FFT correlations of small integers, rounded and then summed
in int64).

Notation (q = 1 mod 4 a prime or the square of an odd prime, r = sqrt(q)):
  T        = [chi(x-y)/r] on F_q, D_+ = {chi(x) = chi(1-x) = +1},
             D_- = {chi(x) = +1, chi(1-x) = -1}.
  N        = sigma * T restricted to the set (sigma = +1 on D_+, -1 on D_-), so
             that the edge statistic is lambda_max(N) in both orientations.
  u        = normalized all-ones vector on the set.
  lam1     = lambda_max(N);  lam0 = lambda_max(N - J/r)  (J = all-ones matrix);
  mu       = max of <w, N w> over unit w orthogonal to u.
  e        = <u, N u>,  Mu2 = ||N u||^2,  m2 = Mu2 - e^2.
  alpha2   = <f, u>^2 for the computed top eigenvector f of N.
Row kinds:
  "edge"   the quantities above and the checks of Theorems A, B and C;
  "sums"   exact W, twisted second moments of the Legendre-family sums a_x, and
           the elementary identities used in section 5 of the report;
  "subfield" the exact T-eigenvector on squares;
  "trace"  the minimal trace degree of Proposition E.
"""

import json
import os
from math import isqrt, log, sqrt

for _v in ("OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy.sparse.linalg import LinearOperator, eigsh

PRIMES = (1009, 4001, 9001, 16001, 32009, 64013, 128021, 256021)
SQUARE_ROOTS = (11, 19, 31, 59, 61, 101, 103, 199, 307)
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


class Field:
    """Tables for F_q as an additive grid: chi, chi(1-x), and FFT convolution."""

    def __init__(self, q):
        self.q = q
        if is_prime(q):
            p = q
            self.kind = "prime"
            self.shape = (p,)
            chi = -np.ones(p)
            chi[0] = 0.
            t = np.arange(1, p, dtype=np.int64)
            chi[(t * t) % p] = 1.
            x = np.arange(p)
            self.chi = chi
            self.om = chi[(1 - x) % p]
            self.zero = 0
            self.one = 1
        else:
            r = isqrt(q)
            assert r * r == q and is_prime(r) and r % 2 == 1
            self.kind = "square"
            self.r = r
            self.shape = (r, r)
            leg = np.zeros(r, dtype=np.int64) - 1
            leg[0] = 0
            t = np.arange(1, r)
            leg[(t * t) % r] = 1
            nu = next(a for a in range(2, r) if leg[a] == -1)
            a = np.arange(r)[:, None]
            b = np.arange(r)[None, :]
            # Element a + b*t with t^2 = nu; chi is the Legendre symbol of the norm.
            chi = leg[(a * a - nu * b * b) % r].astype(float)
            self.chi = chi
            self.om = chi[(1 - a) % r, (-b) % r]
            self.zero = 0
            self.one = r  # flat index of the element 1 = (a, b) = (1, 0)
        self.rt = sqrt(q)
        self.kf = self._fft(self.chi)

    def _fft(self, f):
        return np.fft.rfft(f) if len(self.shape) == 1 else np.fft.rfft2(f)

    def _ifft(self, F):
        if len(self.shape) == 1:
            return np.fft.irfft(F, n=self.shape[0])
        return np.fft.irfft2(F, s=self.shape)

    def conv_chi(self, f):
        """x -> sum_y chi(x-y) f(y), f given on the full grid."""
        return self._ifft(self.kf * self._fft(f))


def top_eig(apply, m, count=1, vectors=False):
    op = LinearOperator((m, m), matvec=apply, dtype=float)
    v0 = np.cos(0.7 * np.arange(m) + 0.3) + 1.5
    if m <= DENSE_MAX:
        A = np.empty((m, m))
        eye = np.eye(m)
        for j in range(m):
            A[:, j] = apply(eye[:, j])
        A = (A + A.T) / 2
        w, V = np.linalg.eigh(A)
        w = w[::-1][:count]
        V = V[:, ::-1][:, :count]
        return (w, V, "dense") if vectors else (w, None, "dense")
    out = eigsh(op, k=count, which="LA", v0=v0, tol=1e-9, ncv=max(90, 2 * count + 2),
                maxiter=200000, return_eigenvectors=vectors)
    if vectors:
        w, V = out
        order = np.argsort(w)[::-1]
        return w[order], V[:, order], "lanczos"
    return np.sort(out)[::-1], None, "lanczos"


def edge_rows(F):
    q, rt = F.q, F.rt
    chi_flat = F.chi.ravel()
    om_flat = F.om.ravel()
    rows = []
    for name, sigma in (("D_plus", 1.0), ("D_minus", -1.0)):
        mask = (chi_flat == 1) & (om_flat == sigma)
        idx = np.flatnonzero(mask)
        m = len(idx)
        size = int(np.prod(F.shape))

        def apply_T(v, idx=idx):
            f = np.zeros(size)
            f[idx] = np.asarray(v).ravel()
            return F.conv_chi(f.reshape(F.shape)).ravel() / rt

        def apply_N(v, idx=idx, sigma=sigma):
            return sigma * apply_T(v)[idx]

        def apply_N0(v):
            v = np.asarray(v).ravel()
            return apply_N(v) - v.sum() / rt

        def apply_PNP(v):
            v = np.asarray(v).ravel()
            w = v - v.mean()
            y = apply_N(w)
            return y - y.mean()

        u = np.ones(m) / sqrt(m)
        Nu = apply_N(u)
        e = float(u @ Nu)
        Mu2 = float(Nu @ Nu)
        m2 = Mu2 - e * e

        w1, V1, method = top_eig(apply_N, m, count=3, vectors=True)
        lam1 = float(w1[0])
        f = V1[:, 0]
        f = f / np.linalg.norm(f)
        s = float(f.sum())
        alpha2 = s * s / m
        w0, _, _ = top_eig(apply_N0, m)
        lam0 = float(w0[0])
        wm, _, _ = top_eig(apply_PNP, m)
        mu = float(wm[0])

        # Theorem A: lam <= 1 - (3/2) s^2/q for unit f on the set; the values of
        # T f at the points 0 and 1 are s/r and sigma*s/r.
        Tf = apply_T(f)
        tf0, tf1 = float(Tf[F.zero]), float(Tf[F.one])
        thmA_gap = 1 - 1.5 * s * s / q - lam1
        # Theorem A for u itself.
        thmA_u_gap = 1 - 1.5 * m / q - e
        # Theorem B (i): mu <= lam0 <= lam1.
        # Theorem B (ii), exact eigenvector relation:
        #   mu*(1-alpha2) >= lam1*(1-2*alpha2) + alpha2*e.
        b1_gap = mu * (1 - alpha2) - (lam1 * (1 - 2 * alpha2) + alpha2 * e)
        a_const = (8.0 / 3.0) * q / (q - 5)
        b_bound = 1 - (1 - mu) / (1 + 4 * a_const)
        # Theorem C: (lam1 - e)(lam1 - mu) <= m2.
        c_gap = m2 - (lam1 - e) * (lam1 - mu)
        c_bound = ((e + mu) + sqrt((mu - e) ** 2 + 4 * m2)) / 2
        row = dict(kind="edge", field=F.kind, q=q, set=name, size=m, method=method,
                   lam1=rnd(lam1), lam2=rnd(w1[1]), lam3=rnd(w1[2]),
                   lam0=rnd(lam0), mu=rnd(mu), e=rnd(e), Mu2=rnd(Mu2), m2=rnd(m2),
                   sixteen_Mu2=rnd(16 * Mu2), r_times_e=rnd(rt * e),
                   alpha2=rnd(alpha2), r_times_one_minus_lam1=rnd(rt * (1 - lam1)),
                   Tf0_times_r_over_s=rnd(tf0 * rt / s) if abs(s) > 1e-6 else None,
                   Tf1_times_r_over_s=rnd(tf1 * rt / s) if abs(s) > 1e-6 else None,
                   thmA_gap=rnd(thmA_gap), thmA_ok=bool(thmA_gap >= -1e-7),
                   thmA_u_ok=bool(thmA_u_gap >= -1e-9),
                   thmB_order_ok=bool(mu <= lam0 + 1e-7 and lam0 <= lam1 + 1e-7),
                   thmB_relation_gap=rnd(b1_gap), thmB_relation_ok=bool(b1_gap >= -1e-6),
                   thmB_bound=rnd(b_bound), thmB_bound_ok=bool(lam1 <= b_bound + 1e-7),
                   thmC_gap=rnd(c_gap), thmC_ok=bool(c_gap >= -1e-6),
                   thmC_bound=rnd(c_bound), thmC_bound_ok=bool(lam1 <= c_bound + 1e-6),
                   kunisky_8_over_r_lambda_min_A=rnd(-4 * lam0 - 4 / rt)
                   if name == "D_plus" else None)
        rows.append(row)
    return rows


def sums_row(F):
    """Exact integer character sums of section 5 (field-general formulas)."""
    q, rt = F.q, F.rt
    chi = F.chi
    om = F.om
    g = chi * om  # chi(y(1-y))
    a = np.rint(F.conv_chi(g)).astype(np.int64)  # a_x = sum_y chi(y(1-y)(x-y))
    chi_i = chi.astype(np.int64)
    om_i = om.astype(np.int64)
    g_i = chi_i * om_i
    a0 = int(a.ravel()[F.zero])
    a1 = int(a.ravel()[F.one])
    S2 = int((a * a).sum())
    W = int((g_i * a).sum())
    A1 = int((chi_i * a).sum())
    A2 = int((om_i * a).sum())
    R1 = int((chi_i * a * a).sum())
    R2 = int((om_i * a * a).sum())
    R3 = int((g_i * a * a).sum())
    Dp = (chi_i == 1) & (om_i == 1)
    nD = int(Dp.sum())
    # h(x) = sum_{y in D_+} chi(x-y) must equal (a_x - 6)/4 on D_+.
    h = np.rint(F.conv_chi(Dp.astype(float))).astype(np.int64)
    h_ok = bool(np.all(4 * h[Dp] == a[Dp] - 6))
    sumD_a = int(a[Dp].sum())
    sumD_a2 = int((a[Dp] * a[Dp]).sum())
    e_formula = (W + 6) / (16 * rt * nD) - 3 / (2 * rt)
    Mu2_formula = float(((a[Dp] - 6) ** 2).sum()) / (16 * q * nD)
    return dict(kind="sums", field=F.kind, q=q, size_D_plus=nD,
                size_ok=bool(4 * nD == q - 5), a0=a0, a1=a1,
                hasse_ok=bool(np.all(a.astype(float) ** 2 <= 4 * q)),
                max_abs_a_over_2r=rnd(np.abs(a).max() / (2 * rt)),
                sum_a=int(a.sum()), sum_a_chi=A1, sum_a_om=A2,
                S2=S2, S2_ok=bool(S2 == q * (q - 2) - 1),
                W=W, W_over_q=rnd(W / q), E1_ok=bool(abs(W) <= 2 * q + 2),
                R1=R1, R2=R2, R3=R3,
                R_over_q32=[rnd(R1 / q ** 1.5), rnd(R2 / q ** 1.5), rnd(R3 / q ** 1.5)],
                E2_ok=bool(max(abs(R1), abs(R2), abs(R3)) <= 3 * q ** 1.5 + q + 2),
                h_formula_ok=h_ok,
                sumD_a_ok=bool(4 * sumD_a == W + 6),
                sumD_a2_ok=bool(4 * sumD_a2 == S2 + R1 + R2 + R3 - 4),
                e_formula=rnd(e_formula), Mu2_formula=rnd(Mu2_formula))


def subfield_row(F):
    """On q = r^2: v = 1_H - 1/r (H = F_r) satisfies T v = v exactly."""
    r = F.r
    f = np.zeros(F.shape)
    f[:, 0] = 1.0
    Tf = F.conv_chi(f) / r
    v = f - 1.0 / r
    resid = float(np.abs(Tf - v).max())
    sub = np.zeros(F.shape)
    sub[2:, 0] = 1.0
    in_D = bool(np.all((F.chi == 1)[sub == 1]) and np.all((F.om == 1)[sub == 1]))
    rq = float((sub * F.conv_chi(sub)).sum() / r / sub.sum())
    return dict(kind="subfield", q=F.q, r=r, T_fixes_1H_minus_1_over_r=bool(resid < 1e-9),
                residual=rnd(resid), subfield_minus_01_in_D_plus=in_D,
                rayleigh=rnd(rq), exact=rnd((r - 3) / r),
                thmA_bound_for_subfield=rnd(1 - 1.5 * (r - 2) / F.q))


def trace_row(q, lam_edge):
    nD = (q - 5) // 4
    second = (nD - 1) / q  # tr(M^2)/|D|
    out = dict(kind="trace", q=q, tr_M2_over_size=rnd(second))
    for c in (0.0, 0.05, 0.10):
        # Least k with |D| * second^k <= (1-c)^(2k); necessary for the trace bound.
        k = log(nD) / (2 * log(1 - c) - log(second))
        out["k_min_c_%.2f" % c] = int(np.ceil(k))
    # Same with the conjectured bulk edge sqrt(3)/2 in place of the power mean.
    out["k_heuristic_c_0.05"] = int(np.ceil(log(nD) / (2 * log(0.95 / lam_edge))))
    return out


def main():
    for p in PRIMES:
        assert is_prime(p) and p % 4 == 1
    for r in SQUARE_ROOTS:
        assert is_prime(r) and r % 2 == 1
    emit(dict(kind="prediction", bulk_edge=rnd(sqrt(3) / 2),
              thmC_limit_bound=rnd((sqrt(3) / 2 + 1) / 2),
              note="thmC bound with mu = sqrt(3)/2, e = 0, m2 = 1/16"))
    for q in PRIMES + tuple(r * r for r in SQUARE_ROOTS):
        F = Field(q)
        emit(sums_row(F))
        for row in edge_rows(F):
            emit(row)
        if F.kind == "square":
            emit(subfield_row(F))
        emit(trace_row(q, sqrt(3) / 2))


if __name__ == "__main__":
    main()
