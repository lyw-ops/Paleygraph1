"""Round 220 proof lane: floating-point checks for the optimal-pair spread report.

Companion of research/native-claude-optimal-pair-spread-220.md.  Every number
produced here is a double-precision diagnostic.  Nothing here is a proof or an
interval computation.

Subcommands
  sectionE  the inequality of Section E of research/gpt-isolated-audit-219.md
            and the comparison m = rho_b + O(T^(-1/2)) with an explicit bound
  pairs     the distance identity of Theorem A against several cone pairs
  squares   square orders: the frequencies with lambda_k = r
  peaks     long zero-floor orbits: sup norm and peak vectors of the limit
  planted   Haar reflection with one planted sparse cone direction

Self-contained; imports nothing from the repository.  Run from the repository
root with
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-checks.py ...
"""

import argparse
import csv
import sys
import time
from math import ceil, log, pi, sqrt

import numpy as np


# ---------------------------------------------------------------- fields

def prime_factors(m):
    out, d = set(), 2
    while d * d <= m:
        while m % d == 0:
            out.add(d)
            m //= d
        d += 1
    if m > 1:
        out.add(m)
    return out


def is_prime(m):
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


def sign_prime(p):
    """s[j] = chi(1 - g^(2j)) on the nonzero squares of F_p, g a primitive root."""
    if not is_prime(p) or p % 4 != 1:
        raise ValueError("need a prime congruent to 1 mod 4")
    fs = prime_factors(p - 1)
    g = 2
    while any(pow(g, (p - 1) // f, p) == 1 for f in fs):
        g += 1
    n = (p - 1) // 2
    chi = np.full(p, -1.0)
    chi[0] = 0.0
    x = np.arange(1, p // 2 + 1, dtype=np.int64)
    chi[(x * x) % p] = 1.0
    a = np.empty(n, dtype=np.int64)
    v, g2 = 1, g * g % p
    for j in range(n):
        a[j] = v
        v = v * g2 % p
    return chi[(1 - a) % p]


def sign_square(r):
    """The same sign on the nonzero squares of F_(r^2), r an odd prime."""
    if not is_prime(r) or r == 2:
        raise ValueError("need an odd prime")
    chi = [0] * r
    for v in range(1, r):
        chi[v] = 1 if pow(v, (r - 1) // 2, r) == 1 else -1
    nu = next(v for v in range(2, r) if chi[v] == -1)

    def mul(x, y):
        return ((x[0] * y[0] + nu * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)

    def power(x, e):
        out = (1, 0)
        while e:
            if e & 1:
                out = mul(out, x)
            x = mul(x, x)
            e >>= 1
        return out

    order = r * r - 1
    fs = prime_factors(order)
    gen = next((a, b) for b in range(1, r) for a in range(r)
               if all(power((a, b), order // f) != (1, 0) for f in fs))
    g2 = mul(gen, gen)
    n = order // 2
    s = np.empty(n)
    e = (1, 0)
    for j in range(n):
        # chi_q(1 - e) = chi_r(Norm(1 - e))
        s[j] = chi[((1 - e[0]) ** 2 - nu * e[1] ** 2) % r]
        e = mul(e, g2)
    return s


def multiplier(s):
    """K u = F[s F^-1 u]; s real and even, so K is real symmetric on real vectors."""
    n = len(s)
    half = s[:n // 2 + 1].copy()
    return lambda u: np.fft.irfft(half * np.fft.rfft(u), n)


def window(n):
    T = ceil(n ** (1 / 3) - 1e-12)
    a = int(sqrt(T) + 1e-12)
    b = 4 * T
    return T, a, b, b - a


def orbit(K, n, steps, tau=0.0):
    """Yield (t, z_t, phi_t), t = 0..steps; root weight 1, bulk weight tau/n."""
    fw = np.full(n, 4.0 * tau / n)
    fw[0] = 4.0
    z = np.zeros(n)
    for t in range(steps + 1):
        phi = np.sqrt(z * z + fw)
        yield t, z, phi
        z = (z + K(phi)) / 2


def theta_lp(s, side):
    """max sum F: F(1)=1, F even, support in {1} and {s=side}, spectrum >= 0."""
    from scipy.optimize import linprog
    n = len(s)
    js = np.array([j for j in range(1, n // 2 + 1) if s[j] == side])
    mult = np.where(2 * js == n, 1.0, 2.0)
    ks = np.arange(1, n // 2 + 1)
    cosm = np.cos((2 * pi / n) * (np.multiply.outer(ks, js) % n)) * mult[None, :]
    res = linprog(-mult, A_ub=-cosm, b_ub=np.ones(len(ks)), bounds=(None, None), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    F = np.zeros(n)
    F[0] = 1.0
    F[js] = res.x
    F[(-js) % n] = res.x
    return F


def basic_row(s, side, bound):
    """Spectrum over sqrt(n) of delta_1 + 2/(bound+1) on {s=side}; mean 1/sqrt(n)."""
    n = len(s)
    F = (s == side) * (2.0 / (bound + 1.0))
    F[0] = 1.0
    return np.fft.fft(F).real / sqrt(n)


def emit(box, out, row):
    if box[0] is None:
        box[0] = csv.DictWriter(out, fieldnames=list(row), lineterminator="\n")
        box[0].writeheader()
    box[0].writerow(row)
    out.flush()
    print(" ".join(f"{k}={v}" for k, v in row.items()), flush=True)


def fmt(x):
    return f"{x:.10g}"


# ---------------------------------------------------------------- sectionE

def run_section_e(args, out):
    """Audit 219, Section E.  For v in the minus cone with sum sqrt(n):
         <R_+, v> = g sqrt(n)                               (step 1, identity)
         m v(0) <= g + eta + ||v_bulk|| H_eta / sqrt(n)      (step 1, inequality)
       and |m - rho_b| <= explicit O(T^(-1/2)) bound          (step 2)."""
    box = [None]
    for p in args.primes:
        t0 = time.time()
        s = sign_prime(p)
        n = len(s)
        K = multiplier(s)
        rn = sqrt(n)
        T, a, b, d = window(n)
        tau = 1.0 / T
        W = 1.0 + tau * (1 - 1 / n)
        avgA = np.zeros(n)
        gsum = 0.0
        rho_b = 0.0
        root_tau_win = 0.0
        root_zero_win = 0.0
        dgam2 = 0.0
        S_tau = 0.0
        S_zero = 0.0
        za = zb = None
        for (t, z, phi), (_, z0, phi0) in zip(orbit(K, n, b, tau), orbit(K, n, b, 0.0)):
            if t == a:
                za = z.copy()
            if t == b:
                zb = z.copy()
                break
            Ap = (phi + z) / 2
            Ap0 = (phi0[0] + z0[0]) / 2
            rho_b += Ap0 / b
            dgam2 += (np.arcsinh(z[0] / 2) - np.arcsinh(z0[0] / 2)) ** 2
            S_tau += Ap[0] ** 2
            S_zero += Ap0 ** 2
            if t >= a:
                avgA += Ap / d
                gsum += phi.sum() / (2 * rn) / d
                root_tau_win += Ap[0] / d
                root_zero_win += Ap0 / d
        Rplus = rn * (avgA + avgA.mean() + K(avgA)) / 2
        g = float(Rplus.mean())
        m = float(Rplus[0]) / rn
        eps = float(np.linalg.norm(zb - za)) / d
        pn = p / n
        bound_proj = sqrt(2 * W / d)
        bound_floor = (2.0 / d) * sqrt(b * (4 + 8 * (W + 1) * pn))
        bound_win = sqrt(2 + 8 * pn) * (a / b) * (1 + sqrt(b / d))
        vecs = {"basic_minus": basic_row(s, -1, sqrt(p))}
        if p <= args.lp_max:
            vecs["lp_optimal_minus"] = np.fft.fft(theta_lp(s, -1)).real / rn
        for name, v in vecs.items():
            row = {
                "p": p, "n": n, "T": T, "a": a, "b": b, "vector": name,
                "v_root": fmt(float(v[0])),
                "v_min": fmt(float(v.min())),
                "v_cone_defect": fmt(float(np.linalg.norm(v - v.mean() + K(v)) / 2)),
                "v_bulk_norm_sq": fmt(float(np.sum(v[1:] ** 2))),
                "entry_cap_1_plus_sqrt_p": fmt(1 + sqrt(p)),
                "g_window": fmt(g), "g_from_masses": fmt(gsum),
                "m": fmt(m), "rho_b": fmt(rho_b),
                "pairing_residual": fmt(float(Rplus @ v) / rn - g),
                "abs_m_minus_tau_root_avg": fmt(abs(m - root_tau_win)),
                "bound_projection": fmt(bound_proj),
                "abs_tau_minus_zero_root_avg": fmt(abs(root_tau_win - root_zero_win)),
                "bound_floor": fmt(bound_floor),
                "abs_window_change": fmt(abs(root_zero_win - rho_b)),
                "bound_window": fmt(bound_win),
                "abs_m_minus_rho_b": fmt(abs(m - rho_b)),
                "bound_total": fmt(bound_proj + bound_floor + bound_win),
                "sum_dgamma_sq": fmt(dgam2),
                "sum_root_sq_tau_over_cap": fmt(S_tau / (b * (2 + 8 * W * pn))),
                "sum_root_sq_zero_over_cap": fmt(S_zero / (b * (2 + 8 * pn))),
                "eps_p": fmt(eps),
            }
            worst = np.inf
            for eta in args.eta:
                H = sqrt(float(np.sum(np.maximum(-Rplus - eta, 0.0) ** 2)))
                rhs = g + eta + sqrt(float(np.sum(v[1:] ** 2))) * H / rn
                row[f"H_eta{eta}"] = fmt(H)
                row[f"slack_eta{eta}"] = fmt(rhs - m * float(v[0]))
                worst = min(worst, rhs - m * float(v[0]))
            row["min_slack"] = fmt(worst)
            row["seconds"] = f"{time.time() - t0:.1f}"
            emit(box, out, row)


# ---------------------------------------------------------------- pairs

def pair_tracks(K, n, steps, tau, pairs):
    """For each (u, v): max one-step residual of
         |z_{t+1}-z'|^2 = |z_t-z'|^2 - |d_t|^2 - 2(g_t-1)^2 + 2(W-1)
                          - 2(<A_+,v> + <A_-,u> - 2),
       and the two sides of |z_N - z'|^2 <= |z'|^2 + N(2(W-1) + 4(1-sqrt(pi)))."""
    rn = sqrt(n)
    W = 1.0 + tau * (1 - 1 / n)
    zp = {k: u - v for k, (u, v) in pairs.items()}
    res = {k: 0.0 for k in pairs}
    prev = None
    slack = {k: np.inf for k in pairs}
    last = {}
    for t, z, phi in orbit(K, n, steps, tau):
        dist = {k: float(np.sum((z - zp[k]) ** 2)) for k in pairs}
        if prev is not None:
            zq, phq, dq = prev
            g = phq.sum() / (2 * rn)
            Ap, Am = (phq + zq) / 2, (phq - zq) / 2
            step2 = float(np.sum((z - zq) ** 2))
            for k, (u, v) in pairs.items():
                pred = dq[k] - step2 - 2 * (g - 1) ** 2 + 2 * (W - 1) - 2 * (float(Ap @ v) + float(Am @ u) - 2)
                res[k] = max(res[k], abs(pred - dist[k]))
        for k, (u, v) in pairs.items():
            pi_ = float(u[0] * v[0])
            cap = float(np.sum(zp[k] ** 2)) + t * (2 * (W - 1) + 4 * (1 - sqrt(max(pi_, 0.0))))
            if t >= 1:
                slack[k] = min(slack[k], cap - dist[k])
            last[k] = (dist[k], cap, float(np.sum(z * z)))
        prev = (z.copy(), phi.copy(), dist)
    return res, slack, last


def long_fixed(K, n, steps, tau):
    z = phi = None
    for _, z, phi in orbit(K, n, steps, tau):
        pass
    return z, phi


def run_pairs(args, out):
    box = [None]

    def report(inst, n, K, pairs, b):
        rn = sqrt(n)
        for tau in (0.0, 1.0 / (b // 4)):
            res, slack, last = pair_tracks(K, n, args.mult * b, tau, pairs)
            for k, (u, v) in pairs.items():
                pi_ = float(u[0] * v[0])
                emit(box, out, {
                    "instance": inst, "n": n, "steps": args.mult * b, "floor": fmt(tau), "pair": k,
                    "u_min": fmt(float(u.min())), "v_min": fmt(float(v.min())),
                    "u_cone_defect": fmt(float(np.linalg.norm(u - u.mean() - K(u)) / 2)),
                    "v_cone_defect": fmt(float(np.linalg.norm(v - v.mean() + K(v)) / 2)),
                    "mean_u_sqrt_n": fmt(float(u.mean()) * rn), "mean_v_sqrt_n": fmt(float(v.mean()) * rn),
                    "pi": fmt(pi_), "one_minus_sqrt_pi": fmt(1 - sqrt(max(pi_, 0.0))),
                    "bulk_overlap": fmt(float(u[1:] @ v[1:])),
                    "pair_norm_sq": fmt(float(np.sum((u - v) ** 2))),
                    "max_identity_residual": fmt(res[k]),
                    "min_slack_of_bound_t_ge_1": fmt(slack[k]),
                    "dist_sq_end": fmt(last[k][0]), "cap_end": fmt(last[k][1]),
                    "orbit_energy_end": fmt(last[k][2]),
                })

    for p in args.primes:
        s = sign_prime(p)
        n = len(s)
        K = multiplier(s)
        rn = sqrt(n)
        T, a, b, d = window(n)
        uj, vj = basic_row(s, 1, sqrt(p)), basic_row(s, -1, sqrt(p))
        pairs = {"basic_rows": (uj, vj), "constants": (np.full(n, 1 / rn), np.full(n, 1 / rn))}
        if p <= args.lp_max:
            ul = np.fft.fft(theta_lp(s, 1)).real / rn
            vl = np.fft.fft(theta_lp(s, -1)).real / rn
            pairs["lp_optimal"] = (ul, vl)
            pairs["half_lp_half_basic"] = ((ul + uj) / 2, (vl + vj) / 2)
            pairs["lp_plus_with_basic_minus"] = (ul, vj)
        tf = n ** (-0.25)
        zf, phf = long_fixed(K, n, args.fixed_steps, tf)
        Wf = 1 + tf * (1 - 1 / n)
        pairs["positive_floor_n^-1/4"] = ((phf + zf) / (2 * sqrt(Wf)), (phf - zf) / (2 * sqrt(Wf)))
        report(f"prime_{p}", n, K, pairs, b)
    for r in args.squares:
        s0 = sign_square(r)
        n = len(s0)
        rn = sqrt(n)
        T, a, b, d = window(n)
        K = multiplier(-s0)                      # reverse side
        u = basic_row(-s0, 1, r)                 # delta_1 + 2/(r+1) on {s0 = -1}
        v = np.zeros(n)
        v[::r - 1] = rn / ((r + 1) // 2)         # subfield annihilator, root sqrt(n)/|A|
        uj, vj = basic_row(-s0, 1, r), basic_row(-s0, -1, r)
        pairs = {"subfield_exact": (u, v), "basic_rows": (uj, vj),
                 "half_subfield_half_basic": (u, (v + vj) / 2)}
        report(f"square_{r}_reverse", n, K, pairs, b)


# ---------------------------------------------------------------- squares

def run_squares(args, out):
    """Clique side of q = r^2 (support {1} and {s=+1}, value r-1).  B = F_r^* is
    the subgroup {j : (r+1)/2 | j}; A = {k : (r-1) | k} its annihilator.
    Reports the frequencies with lambda_k = r (the zero set of the basic dual
    row off the root) and, by two linear programmes, the least value of
    sum_{b in B, b != 1} F(b) over the optimal face."""
    from scipy.optimize import linprog
    box = [None]
    for r in args.squares:
        t0 = time.time()
        s = sign_square(r)
        n = len(s)
        lam = np.fft.fft(s).real
        top = np.nonzero(lam[1:] > r - 1e-7)[0] + 1
        row = {
            "r": r, "n": n, "lambda_0": fmt(lam[0]),
            "max_lambda_offroot": fmt(float(lam[1:].max())), "min_lambda": fmt(float(lam.min())),
            "count_lambda_eq_r": len(top), "size_of_A_minus_root": (r - 1) // 2,
            "all_in_A": bool(np.all(top % (r - 1) == 0)),
            "s_on_B_all_plus": bool(np.all(s[np.arange(1, r - 1) * ((r + 1) // 2)] == 1)),
        }
        if n <= args.lp_max_n:
            js = np.array([j for j in range(1, n // 2 + 1) if s[j] == 1])
            mult = np.where(2 * js == n, 1.0, 2.0)
            ks = np.arange(1, n // 2 + 1)
            cosm = np.cos((2 * pi / n) * (np.multiply.outer(ks, js) % n)) * mult[None, :]
            res = linprog(-mult, A_ub=-cosm, b_ub=np.ones(len(ks)), bounds=(None, None), method="highs")
            if not res.success:
                raise RuntimeError(res.message)
            val = 1 - res.fun
            in_b = (js % ((r + 1) // 2) == 0)
            A2 = np.vstack([-cosm, -mult[None, :]])
            b2 = np.concatenate([np.ones(len(ks)), [-(val - 1) + 1e-9]])
            lo = linprog(mult * in_b, A_ub=A2, b_ub=b2, bounds=(None, None), method="highs")
            if not lo.success:
                raise RuntimeError(lo.message)
            row["theta_clique_side"] = fmt(val)
            row["min_sum_F_on_B_minus_1_over_face"] = fmt(lo.fun)
            row["r_minus_2"] = r - 2
            row["lp_solution_norm_sq_minus_1"] = fmt(float(np.sum(mult * res.x ** 2)))
        else:
            row["theta_clique_side"] = ""
            row["min_sum_F_on_B_minus_1_over_face"] = ""
            row["r_minus_2"] = r - 2
            row["lp_solution_norm_sq_minus_1"] = ""
        row["D_sq_if_F_plus_is_subfield_row"] = fmt(r - 2 + (r - 1) / (r + 1))
        row["seconds"] = f"{time.time() - t0:.1f}"
        emit(box, out, row)


# ---------------------------------------------------------------- peaks

def peak_rows(inst, n, K, z, phi, levels, steps, extra):
    rn = sqrt(n)
    y = rn * z
    resid = float(np.linalg.norm((z + K(phi)) / 2 - z))
    row = {"instance": inst, "n": n, "steps": steps, "residual": fmt(resid),
           "norm_sq": fmt(float(np.sum(z * z))),
           "kappa_root": fmt(float(np.exp(-np.arcsinh(z[0] / 2)))),
           "max_pos_y": fmt(float(y[1:].max())), "max_neg_y": fmt(float(-y[1:].min())),
           "sqrt_2_log_n": fmt(sqrt(2 * log(n))),
           "entry_cap": fmt(float(extra))}
    for side, name in ((1, "u"), (-1, "v")):
        x = np.maximum(side * z, 0.0)
        x[0] = (phi[0] + side * z[0]) / 2
        for L in levels:
            c = L / rn
            w = np.maximum(x - c, 0.0)
            w[0] = 0.0
            nw = float(np.sum(w * w))
            cnt = int(np.count_nonzero(w))
            if nw > 0:
                q = float(w @ (side * K(w))) / nw
                lhs = nw - float(w @ (side * K(w)))
                row[f"{name}_L{L}_count"] = cnt
                row[f"{name}_L{L}_peak_norm_sq"] = fmt(nw)
                row[f"{name}_L{L}_rayleigh"] = fmt(q)
                row[f"{name}_L{L}_gap_lhs_over_sqrtL_norm"] = fmt(lhs / (sqrt(L) * sqrt(nw)))
            else:
                row[f"{name}_L{L}_count"] = 0
                row[f"{name}_L{L}_peak_norm_sq"] = "0"
                row[f"{name}_L{L}_rayleigh"] = ""
                row[f"{name}_L{L}_gap_lhs_over_sqrtL_norm"] = ""
    return row


def run_peaks(args, out):
    box = [None]
    for p in args.primes:
        t0 = time.time()
        s = sign_prime(p)
        n = len(s)
        K = multiplier(s)
        steps = args.steps if n <= 20000 else (args.steps // 8 if n <= 200000 else args.steps // 80)
        z, phi = long_fixed(K, n, steps, 0.0)
        row = peak_rows(f"prime_{p}", n, K, z, phi, args.levels, steps, (1 + sqrt(p)))
        row["seconds"] = f"{time.time() - t0:.1f}"
        emit(box, out, row)
    for r in args.squares:
        t0 = time.time()
        s0 = sign_square(r)
        n = len(s0)
        K = multiplier(-s0)
        steps = args.steps if n <= 20000 else args.steps // 8
        z, phi = long_fixed(K, n, steps, 0.0)
        row = peak_rows(f"square_{r}_reverse", n, K, z, phi, args.levels, steps, r + 1)
        row["seconds"] = f"{time.time() - t0:.1f}"
        emit(box, out, row)


# ---------------------------------------------------------------- planted

def planted_reflection(n, N, rng):
    """Symmetric K with K1 = 0, K^2 = I - J, and K V = -V for the centred indicator V
    of a block A of N coordinates containing the root 0 (N = 0: nothing planted).
    The +1 space is Haar in the orthogonal complement of {1, V}, of dimension
    n/2 - 1; the -1 space has dimension n/2."""
    cols = [np.ones(n) / sqrt(n)]
    if N:
        V = np.full(n, -N / n)
        V[:N] += 1.0
        cols.append(V / np.linalg.norm(V))
    k = n // 2 - 1
    G = rng.standard_normal((n, k))
    for c in cols:
        G -= np.outer(c, c @ G)
    Q, _ = np.linalg.qr(G)
    for c in cols:
        Q -= np.outer(c, c @ Q)
    Q, _ = np.linalg.qr(Q)

    def K(x):
        return 2.0 * (Q @ (Q.T @ x)) - x + x.mean()
    return K


def run_planted(args, out):
    box = [None]
    for n in args.sizes:
        rn = sqrt(n)
        T, a, b, d = window(n)
        for alpha in args.alphas:
            for seed in args.seeds:
                t0 = time.time()
                rng = np.random.default_rng(seed)
                N = 0 if alpha == 0 else int(round(rn / alpha))
                K = planted_reflection(n, N, rng)
                one = np.ones(n)
                probe = rng.standard_normal(n)
                defect = max(float(np.abs(K(one)).max()),
                             float(np.linalg.norm(K(K(probe)) - probe + probe.mean())))
                zb = None
                rho_b = 0.0
                for t, z, phi in orbit(K, n, args.steps, 0.0):
                    if t < b:
                        rho_b += (phi[0] + z[0]) / (2 * b)
                    if t == b:
                        zb = z.copy()
                resid = float(np.linalg.norm((z + K(phi)) / 2 - z))
                y = rn * z
                row = {
                    "n": n, "alpha_target": alpha, "block": N,
                    "alpha_actual": fmt(rn / N) if N else "0", "seed": seed,
                    "reflection_defect": fmt(defect),
                    "b": b, "steps": args.steps, "residual": fmt(resid),
                    "energy_at_b": fmt(float(np.sum(zb * zb))),
                    "neg_energy_at_b": fmt(float(np.sum(np.minimum(zb[1:], 0.0) ** 2))),
                    "rho_b": fmt(rho_b),
                    "energy_end": fmt(float(np.sum(z * z))),
                    "kappa_root_end": fmt(float(np.exp(-np.arcsinh(z[0] / 2)))),
                    "max_pos_y": fmt(float(y[1:].max())), "max_neg_y": fmt(float(-y[1:].min())),
                    "sqrt_n": fmt(rn),
                }
                if N:
                    blk = y[1:N]
                    row["block_mean_y"] = fmt(float(blk.mean()))
                    row["block_energy"] = fmt(float(np.sum(z[1:N] ** 2)))
                    row["block_pos_mass"] = fmt(float(np.maximum(z[1:N], 0.0).sum()))
                    row["block_pos_mass_identity"] = fmt(1 / (rn / N) - (phi[0] + z[0]) / 2)
                else:
                    row["block_mean_y"] = ""
                    row["block_energy"] = ""
                    row["block_pos_mass"] = ""
                    row["block_pos_mass_identity"] = ""
                row["seconds"] = f"{time.time() - t0:.1f}"
                emit(box, out, row)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("sectionE")
    q.add_argument("--primes", type=int, nargs="+", required=True)
    q.add_argument("--eta", type=float, nargs="+", default=[0.005, 0.02, 0.1])
    q.add_argument("--lp-max", type=int, default=10100)
    q.add_argument("--out", required=True)
    q = sub.add_parser("pairs")
    q.add_argument("--primes", type=int, nargs="*", default=[])
    q.add_argument("--squares", type=int, nargs="*", default=[])
    q.add_argument("--lp-max", type=int, default=10100)
    q.add_argument("--mult", type=int, default=4, help="orbit length in units of b = 4T")
    q.add_argument("--fixed-steps", type=int, default=20000)
    q.add_argument("--out", required=True)
    q = sub.add_parser("squares")
    q.add_argument("--squares", type=int, nargs="+", required=True)
    q.add_argument("--lp-max-n", type=int, default=1500)
    q.add_argument("--out", required=True)
    q = sub.add_parser("peaks")
    q.add_argument("--primes", type=int, nargs="*", default=[])
    q.add_argument("--squares", type=int, nargs="*", default=[])
    q.add_argument("--levels", type=int, nargs="+", default=[4, 6, 8])
    q.add_argument("--steps", type=int, default=300000)
    q.add_argument("--out", required=True)
    q = sub.add_parser("planted")
    q.add_argument("--sizes", type=int, nargs="+", required=True)
    q.add_argument("--alphas", type=float, nargs="+", required=True)
    q.add_argument("--seeds", type=int, nargs="+", default=[220])
    q.add_argument("--steps", type=int, default=20000)
    q.add_argument("--out", required=True)
    args = ap.parse_args()
    with open(args.out, "w", newline="") as out:
        {"sectionE": run_section_e, "pairs": run_pairs, "squares": run_squares,
         "peaks": run_peaks, "planted": run_planted}[args.cmd](args, out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
