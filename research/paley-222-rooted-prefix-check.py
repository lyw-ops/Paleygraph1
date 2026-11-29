"""Floating-point check of the R222 rooted-prefix audit identities.

Independent of the existing signed-defect solvers.  For a prime p = 1 mod 4
and a sign sigma it

* solves the theta LP for the endpoint r_sigma (HiGHS),
* solves the pinned opposite problem F(d) = sqrt(n) min ||(v_bulk)_-||^2 by a
  smooth unconstrained descent followed by an exact active-set least-squares
  polish,
* forms the contact u_d and checks F = sqrt(n) (x-a)^2 / E, the sector,
  positivity and the two-sided bound
      (1-theta)^2 sqrt(n) d^2 / (T E_{theta d}) <= F(d) <= sqrt(n) d^2 / (T E_d),
* checks monotonicity of E_d and x_d and the rooted inverse bound R <= E/x^2.

All outputs are floating-point diagnostics of exact identities at one prime;
they carry no asymptotic information.
"""

import argparse
import json
from math import ceil, sqrt

import numpy as np
from scipy.optimize import linprog, minimize


def primitive_root(p):
    phi = p - 1
    factors, m, q = [], phi, 2
    while q * q <= m:
        if m % q == 0:
            factors.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        factors.append(m)
    for g in range(2, p):
        if all(pow(g, phi // f, p) != 1 for f in factors):
            return g
    raise ValueError(p)


def setup(p):
    n = (p - 1) // 2
    g = primitive_root(p)
    chi = lambda x: 0 if x % p == 0 else (1 if pow(x, (p - 1) // 2, p) == 1 else -1)
    sign = np.array([chi(1 - pow(g, 2 * j, p)) for j in range(n)])  # s on Q, s(1)=0
    # even orbit representatives j ~ -j
    reps = [j for j in range(n) if j <= (n - j) % n]
    # cosine matrix: spectrum of the even function with orbit values c is C @ c
    k = np.arange(n)
    C = np.zeros((n, len(reps)))
    for col, j in enumerate(reps):
        C[:, col] = np.cos(2 * np.pi * j * k / n)
        if j != 0 and j != (n - j) % n:
            C[:, col] *= 2
    return n, sign, reps, C


def projector(n, mask):
    """Spectral matrix of physical multiplication by mask (real symmetric)."""
    k = np.arange(n)
    W = np.exp(2j * np.pi * np.outer(k, k) / n)
    return (W @ np.diag(mask.astype(float)) @ W.conj().T).real / n


def endpoint(n, sign, reps, C, sigma):
    allowed = [i for i, j in enumerate(reps) if j == 0 or sign[j] == sigma]
    A = C[:, allowed]
    root_col = allowed.index(0)
    weights = A[0]  # u_0 = sum_x f(x) = first row of spectrum
    A_eq = np.zeros((1, len(allowed)))
    A_eq[0, root_col] = 1.0
    res = linprog(-weights, A_ub=-A, b_ub=np.zeros(n), A_eq=A_eq,
                  b_eq=[1 / sqrt(n)], bounds=[(None, None)] * len(allowed),
                  method="highs")
    assert res.status == 0, res.message
    return -res.fun


def pinned(n, sign, reps, C, sigma, a):
    """min ||(v_bulk)_-||^2 over v in U_{-sigma}, v_0 = 1, <v,j> = a."""
    allowed = [i for i, j in enumerate(reps) if j != 0 and sign[j] == -sigma]
    A = C[:, allowed]                       # spectrum of opposite-side part
    root = np.ones(n) * (a / sqrt(n))       # spectrum of g(1)=a/sqrt(n) delta
    # constraint v_0 = 1: A[0] @ c = 1 - a/sqrt(n); parametrize c = c0 + N z
    row = A[0]
    c0 = row * (1 - a / sqrt(n)) / (row @ row)
    _, _, vt = np.linalg.svd(row[None, :])
    N = vt[1:].T
    base = root + A @ c0
    M = A @ N

    def value(z):
        v = base + M @ z
        neg = np.minimum(v[1:], 0.0)
        return float(neg @ neg), 2 * M[1:].T @ neg

    z = np.zeros(N.shape[1])
    res = minimize(value, z, jac=True, method="L-BFGS-B",
                   options={"maxiter": 20000, "ftol": 1e-16, "gtol": 1e-13})
    z = res.x
    # active-set polish: minimize ||v_S||^2 exactly with S = current negative set
    for _ in range(50):
        v = base + M @ z
        S = np.where(v[1:] < 0)[0] + 1
        zs, *_ = np.linalg.lstsq(M[S], -base[S], rcond=None)
        # move to the exact minimizer only if it does not leave the active set badly
        v_new = base + M @ zs
        if np.allclose(np.where(v_new[1:] < 0)[0] + 1, S) if len(np.where(v_new[1:] < 0)[0]) == len(S) else False:
            z = zs
            break
        # line search between z and zs on the true objective
        best, bt = value(z)[0], 0.0
        for t in np.linspace(0, 1, 101)[1:]:
            val = value(z + t * (zs - z))[0]
            if val < best:
                best, bt = val, t
        if bt == 0.0:
            break
        z = z + bt * (zs - z)
    v = base + M @ z
    return v


def contact(n, sigma, P_opp, v, a):
    b = np.maximum(-v, 0.0)
    b[0] = 0.0
    tau = -(P_opp[0] @ b) / P_opp[0, 0]
    y = b.copy()
    y[0] = tau
    m = y.sum() / sqrt(n)
    u = y / m
    return b, tau, m, u


def rooted_inverse(n, P_opp, support):
    """R = min ||z_bulk||^2, z in U_sigma supported on {0} u S, z_0 = 1."""
    # U_sigma = ker P_opp; z = (I - P_opp) w restricted ... solve directly:
    # minimize ||z_S||^2 s.t. P_opp[:, cols] z_cols = 0, z_0 = 1
    cols = np.concatenate(([0], support))
    A = P_opp[:, cols]
    # z_cols = e + N t with A z = 0: parametrize null space of A
    u_, s_, vt = np.linalg.svd(A)
    rank = int(np.sum(s_ > 1e-10 * s_[0]))
    N = vt[rank:].T                         # null space of A (columns)
    # need z_0 = 1: minimize ||z_bulk||^2 over z = N t, (N t)_0 = 1
    if N.shape[1] == 0 or np.max(np.abs(N[0])) < 1e-12:
        return float("inf"), 0.0
    # min ||N_bulk t||^2 s.t. N_0 t = 1
    Nb = N[1:]
    G = Nb.T @ Nb
    n0 = N[0]
    # z orthogonal parametrization: N has orthonormal columns, so ||N t||=||t||
    t = n0 / (n0 @ n0)
    # the minimum of ||N t||^2 - 1 subject to n0 t = 1 is attained at t above
    R = float(t @ t) - 1.0
    hdim = N.shape[1] - 1
    return R, hdim


def run(p, sigma, offsets, thetas):
    n, sign, reps, C = setup(p)
    T = ceil(n ** (1 / 3) - 1e-12)
    while T ** 3 < n:
        T += 1
    r = endpoint(n, sign, reps, C, sigma)
    opp_mask = np.zeros(n, dtype=bool)
    opp_mask[1:] = sign[1:] == -sigma
    P_opp = projector(n, opp_mask)
    rows = {}
    for d in sorted(set(offsets) | {t * d for d in offsets for t in thetas}):
        a = r - d / sqrt(T)
        v = pinned(n, sign, reps, C, sigma, a)
        b, tau, m, u = contact(n, sigma, P_opp, v, a)
        x, E = u[0], float(u[1:] @ u[1:])
        F = sqrt(n) * float(b @ b)
        support = np.where(b > 1e-9)[0]
        R, hdim = rooted_inverse(n, P_opp, support)
        rows[d] = dict(d=d, a=a, F=F, F_ratio=sqrt(n) * (x - a) ** 2 / E,
                       x=x, E=E, m=m, tau=tau, R=R, homogeneous_dim=hdim,
                       support=len(support),
                       sector=float(np.abs(P_opp @ u).max()),
                       min_u=float(u.min()),
                       pin_mean=float(v.sum() / sqrt(n) - a), pin_root=float(v[0] - 1),
                       R_le_E_over_x2=bool(R <= E / x ** 2 * (1 + 1e-7)))
    checks = []
    for d in offsets:
        upper = sqrt(n) * d ** 2 / (T * rows[d]["E"])
        for t in thetas:
            lower = (1 - t) ** 2 * sqrt(n) * d ** 2 / (T * rows[t * d]["E"])
            checks.append(dict(d=d, theta=t, lower=lower, F=rows[d]["F"], upper=upper,
                               ok=bool(lower <= rows[d]["F"] * (1 + 1e-7)
                                       and rows[d]["F"] <= upper * (1 + 1e-7))))
    ds = sorted(rows)
    mono = all(rows[ds[i]]["E"] >= rows[ds[i + 1]]["E"] * (1 - 1e-6)
               and rows[ds[i]]["x"] >= rows[ds[i + 1]]["x"] - 1e-9
               for i in range(len(ds) - 1))
    return dict(p=p, sigma=sigma, n=n, T=T, r=r, rows=[rows[d] for d in ds],
                sandwich=checks, E_and_x_nonincreasing=mono)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--primes", type=int, nargs="+", default=[101, 197])
    ap.add_argument("--offsets", type=float, nargs="+", default=[0.25, 0.5, 1.0])
    ap.add_argument("--thetas", type=float, nargs="+", default=[0.25, 0.5])
    args = ap.parse_args()
    for p in args.primes:
        for sigma in (1, -1):
            out = run(p, sigma, args.offsets, args.thetas)
            print(json.dumps(out, default=float))


if __name__ == "__main__":
    main()
