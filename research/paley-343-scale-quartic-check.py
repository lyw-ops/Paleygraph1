#!/usr/bin/env python3
"""R343 line S: the quartic-residue model (T_p, X_4).

For a prime p = 1 mod 8 let X_4 be the set of nonzero fourth powers of F_p
(|X_4| = (p-1)/4) and f = +1 on eighth powers, -1 on the other fourth powers.
The report claims (Section 4.3):

  (Q1) S_X f = c f exactly, with c an integer, c^2 + 2 e^2 = p   [S = chi(x-y)]
  (Q2) every row sum of S on X_4 equals rho = (a - 1)/2, a^2 + b^2 = p, a odd
  (Q3) at p = d^4 + 1: c = d^2 - 1 and a = -1 or +1, so rho in {0, -1}
  (Q4) the conclusions of R325 Theorems A, B, C, D hold for (T, X_4) at p = d^4 + 1

Modes
  jacobi PMAX        exact O(p) check of (Q1), (Q2) through cyclotomic sums for
                     every prime p = 1 mod 8 up to PMAX (integers only)
  full P [P ...]     exact matrix check of (Q1), (Q2) and of the trace values,
                     and binary64 spectra of T_X and of M = T_D
  big P              exact (Q1), (Q2) at a larger prime by chunked integer
                     products, Lanczos (binary32 matrix, binary64 vectors) for
                     the extreme eigenvalues of T_X and M
  fermat DMAX        list d <= DMAX with d^4 + 1 prime, with c, a from the
                     unique representations (integers only)

Exact quantities are Python or numpy int64 integers. Eigenvalues are floating
point diagnostics and are labelled as such in the output.
"""
import json
import math
import sys

import numpy as np


def is_prime(n):
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for q in small:
        if n % q == 0:
            return n == q
    d = n - 1
    s = 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:  # deterministic below 3.3e24
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def chi_table(p):
    t = np.full(p, -1, dtype=np.int8)
    t[0] = 0
    sq = (np.arange(1, p, dtype=np.int64) ** 2) % p
    t[sq] = 1
    return t


def primitive_root(p):
    fs = []
    m = p - 1
    q = 2
    while q * q <= m:
        if m % q == 0:
            fs.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fs.append(m)
    g = 2
    while True:
        if all(pow(g, (p - 1) // f, p) != 1 for f in fs):
            return g
        g += 1


def index_table(p, g):
    """ind[x] = discrete logarithm of x to base g, for x = 1..p-1."""
    ind = np.zeros(p, dtype=np.int64)
    x = 1
    for k in range(p - 1):
        ind[x] = k
        x = x * g % p
    return ind


def two_squares(p):
    """(a, b) with a odd, b even, a^2 + b^2 = p, a, b > 0."""
    a = 1
    while a * a < p:
        b2 = p - a * a
        b = math.isqrt(b2)
        if b * b == b2 and b % 2 == 0:
            return a, b
        a += 2
    return None


def c2_2e2(p):
    """(c, e) with c odd, c^2 + 2 e^2 = p, c, e > 0."""
    e = 0
    while 2 * e * e < p:
        c2 = p - 2 * e * e
        c = math.isqrt(c2)
        if c * c == c2:
            return c, e
        e += 1
    return None


def sets(p):
    chi = chi_table(p)
    g = primitive_root(p)
    g4 = pow(g, 4, p)
    X = np.empty((p - 1) // 4, dtype=np.int64)
    f = np.empty((p - 1) // 4, dtype=np.int64)
    x = 1
    for j in range((p - 1) // 4):
        X[j] = x
        f[j] = 1 if j % 2 == 0 else -1
        x = x * g4 % p
    D = np.array([x for x in range(2, p) if chi[x] == 1 and chi[(1 - x) % p] == 1],
                 dtype=np.int64)
    return chi, g, X, f, D


def jacobi_mode(pmax):
    """c = sum_{u in X_4} chi(1-u) f(u) and rho = sum_{u in X_4} chi(1-u).

    By the substitution y = x u these are the eigenvalue and the row sum of
    S on X_4 (Lemma Q of the report), so this is an O(p) exact check of (Q1),
    (Q2) at the level of the scalars; the matrix identity itself is checked in
    mode full.
    """
    rows = 0
    bad = 0
    best = []
    for p in range(17, pmax + 1, 8):
        if not is_prime(p):
            continue
        chi = chi_table(p).astype(np.int64)
        g = primitive_root(p)
        ind = index_table(p, g)
        u = np.arange(2, p, dtype=np.int64)          # u = 1 contributes chi(0) = 0
        iu = ind[u]
        in4 = (iu % 4 == 0)
        sgn = np.where(iu % 8 == 0, 1, -1)
        ch = chi[(1 - u) % p]
        c = int((ch * sgn)[in4].sum())
        rho = int(ch[in4].sum())
        a, b = two_squares(p)
        cc, e = c2_2e2(p)
        ok = (abs(c) == cc) and (c * c + 2 * e * e == p) and (2 * rho + 1 in (a, -a)) \
            and (c % 4 == 3) and (e % 2 == 0)
        rows += 1
        bad += (not ok)
        best.append((abs(c) / math.sqrt(p), p, c, e, rho))
    best.sort(reverse=True)
    print(json.dumps({"mode": "jacobi", "pmax": pmax, "primes_1_mod_8": rows,
                      "failures_of_Q1_Q2_scalars": bad,
                      "checked": "c^2+2e^2=p, |c| from the unique representation, "
                                 "c = 3 mod 4, e even, 2 rho + 1 = +-a with a^2+b^2=p",
                      "largest_abs_c_over_sqrt_p": [
                          {"p": q, "c": c, "e": e, "rho": rho, "ratio": round(r, 6)}
                          for r, q, c, e, rho in best[:15]]}))


def full_mode(p):
    chi, g, X, f, D = sets(p)
    chi64 = chi.astype(np.int64)
    r = math.sqrt(p)
    n = len(X)
    S = chi64[(X[:, None] - X[None, :]) % p]
    Sf = S @ f
    c = int(Sf[0] * f[0])
    q1 = bool(np.all(Sf == c * f))
    rows = S.sum(axis=1)
    rho = int(rows[0])
    q2 = bool(np.all(rows == rho))
    cc, e = c2_2e2(p)
    a, b = two_squares(p)
    S2 = S @ S
    tr2, tr3, tr4 = int((S * S).sum()), int((S2 * S).sum()), int((S2 * S2).sum())
    SD = chi64[(D[:, None] - D[None, :]) % p]
    nD = len(D)
    SD2 = SD @ SD
    trD2, trD3, trD4 = int((SD * SD).sum()), int((SD2 * SD).sum()), int((SD2 * SD2).sum())
    rowsD = SD.sum(axis=1)
    # floating point part
    T = S.astype(np.float64) / r
    w = np.linalg.eigvalsh(T)
    wD = np.linalg.eigvalsh(SD.astype(np.float64) / r)
    u = np.ones(n) / math.sqrt(n)
    Pc = np.eye(n) - np.outer(u, u)
    mu = float(np.linalg.eigvalsh(Pc @ T @ Pc)[-1])
    # Theorem A conclusion on X: I - T - (3/2) J/p >= 0 on functions on X
    amin = float(np.linalg.eigvalsh(np.eye(n) - T - 1.5 * np.ones((n, n)) / p)[0])
    amin_rev = float(np.linalg.eigvalsh(np.eye(n) + T - 1.5 * np.ones((n, n)) / p)[0])
    lam1 = float(w[-1])
    aB = (2.0 / 3.0) * p / n
    e_u = rho / r
    Mu2 = rho * rho / p
    out = {
        "mode": "full", "p": p, "size_X4": n, "size_D": nD, "primitive_root": g,
        "exact": {
            "Q1_eigen_equation_S_f_eq_c_f": q1, "c": c, "e_in_c2_plus_2e2": e,
            "c2_plus_2e2_eq_p": c * c + 2 * e * e == p,
            "Q2_row_sums_constant": q2, "rho": rho, "a_b_two_squares": [a, b],
            "tr_S2_eq_n_n_minus_1": tr2 == n * (n - 1),
            "tr_S3_X": tr3, "tr_S4_X": tr4,
            "tr_SD2_eq_nD_nD_minus_1": trD2 == nD * (nD - 1),
            "tr_S3_D": trD3, "tr_S4_D": trD4,
            "D_row_sum_min_max": [int(rowsD.min()), int(rowsD.max())],
        },
        "binary64": {
            "eigenvalue_of_f_c_over_sqrt_p": c / r,
            "lambda_max_T_X": lam1, "lambda_min_T_X": float(w[0]),
            "centred_mu_X": mu,
            "count_eigs_above_0.95_X": int((w > 0.95).sum()),
            "lambda_max_M_D": float(wD[-1]), "lambda_min_M_D": float(wD[0]),
            "thmA_min_eig_I_minus_T_minus_1.5J_over_p_on_X": amin,
            "thmA_reversed_min_eig_I_plus_T_minus_1.5J_over_p_on_X": amin_rev,
            "thmB_ii_holds": bool(1 - lam1 >= (1 - mu) / (1 + 4 * aB) - 1e-12),
            "thmC_e": e_u, "thmC_abs_e_le_4_over_r": bool(abs(e_u) <= 4 / r),
            "thmC_norm_Mu_sq": Mu2,
            "thmC_norm_Mu_sq_le_1_16_plus_2_over_r": bool(Mu2 <= 1 / 16 + 2 / r),
            "m2_X_per_point": tr2 / p / n, "m3_X_per_point": tr3 / p ** 1.5 / n,
            "m4_X_per_point": tr4 / p ** 2 / n,
            "m2_D_per_point": trD2 / p / nD, "m3_D_per_point": trD3 / p ** 1.5 / nD,
            "m4_D_per_point": trD4 / p ** 2 / nD,
            "tr_M3_D": trD3 / p ** 1.5,
            "reference_7_64": 7 / 64, "reference_9_64": 9 / 64,
        },
    }
    print(json.dumps(out))


def big_mode(p):
    from scipy.sparse.linalg import LinearOperator, eigsh
    chi, g, X, f, D = sets(p)
    r = math.sqrt(p)
    n = len(X)
    c = None
    q1 = True
    q2 = True
    rho = None
    step = 1024
    A = np.empty((n, n), dtype=np.float32)
    for i in range(0, n, step):
        blk = chi[(X[i:i + step, None] - X[None, :]) % p]
        A[i:i + step] = blk
        b64 = blk.astype(np.int64)
        Sf = b64 @ f
        if c is None:
            c = int(Sf[0] * f[0])
            rho = int(b64[0].sum())
        q1 &= bool(np.all(Sf == c * f[i:i + step]))
        q2 &= bool(np.all(b64.sum(axis=1) == rho))
    cc, e = c2_2e2(p)
    a, b = two_squares(p)

    def top(Mat, which):
        m = Mat.shape[0]
        op = LinearOperator((m, m), matvec=lambda v: (Mat @ v.astype(np.float32)).astype(np.float64),
                            dtype=np.float64)
        v0 = np.cos(np.arange(m) * 0.7) + 0.3
        val = eigsh(op, k=1, which=which, v0=v0, tol=1e-7, maxiter=5000,
                    return_eigenvectors=False)
        return float(val[0]) / r

    lmaxX, lminX = top(A, "LA"), top(A, "SA")
    del A
    nD = len(D)
    B = np.empty((nD, nD), dtype=np.float32)
    for i in range(0, nD, step):
        B[i:i + step] = chi[(D[i:i + step, None] - D[None, :]) % p]
    lmaxD, lminD = top(B, "LA"), top(B, "SA")
    print(json.dumps({
        "mode": "big", "p": p, "size_X4": n, "size_D": nD,
        "exact": {"Q1_eigen_equation_S_f_eq_c_f": q1, "c": c, "e_in_c2_plus_2e2": e,
                  "c2_plus_2e2_eq_p": c * c + 2 * e * e == p,
                  "Q2_row_sums_constant": q2, "rho": rho, "a_b_two_squares": [a, b]},
        "lanczos_binary32_matrix": {
            "eigenvalue_of_f_c_over_sqrt_p": c / r,
            "lambda_max_T_X": lmaxX, "lambda_min_T_X": lminX,
            "lambda_max_M_D": lmaxD, "lambda_min_M_D": lminD,
            "thmC_e": rho / r, "thmC_abs_e_le_4_over_r": bool(abs(rho / r) <= 4 / r),
            "thmC_norm_Mu_sq": rho * rho / p}}))


def fermat_mode(dmax):
    rows = []
    for d in range(2, dmax + 1, 2):
        p = d ** 4 + 1
        if not is_prime(p):
            continue
        c = d * d - 1
        assert c * c + 2 * d * d == p and 1 + (d * d) ** 2 == p
        rows.append({"d": d, "p": p, "c": c, "rayleigh": c / math.sqrt(p),
                     "one_minus_rayleigh_times_sqrt_p": (1 - c / math.sqrt(p)) * math.sqrt(p)})
    print(json.dumps({"mode": "fermat", "dmax": dmax, "count": len(rows),
                      "d_values": [x["d"] for x in rows],
                      "first": rows[:6], "last": rows[-1]}))


def main():
    mode = sys.argv[1]
    if mode == "jacobi":
        jacobi_mode(int(sys.argv[2]))
    elif mode == "full":
        for a in sys.argv[2:]:
            full_mode(int(a))
    elif mode == "big":
        big_mode(int(sys.argv[2]))
    elif mode == "fermat":
        fermat_mode(int(sys.argv[2]))
    else:
        raise SystemExit("unknown mode")


if __name__ == "__main__":
    main()
