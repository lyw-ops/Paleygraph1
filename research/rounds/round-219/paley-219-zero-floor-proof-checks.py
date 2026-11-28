"""Round 219 proof lane: floating-point checks for the zero-floor negative part.

Companion of research/native-claude-zero-floor-negative-part-219.md.  Every
number produced here is a double-precision diagnostic.  Nothing here is a proof
or an interval computation.

Subcommands
  d2     recheck of proposition D2 of research/native-claude-audit-218.md
  cone   drift identity on cone elements and the lower bound of Theorem A
  fixed  long zero-floor orbits: fixed point, budgets of Theorem C, mean field

Self-contained: the Paley sign, the square-order sign, the Walsh reflection
and the linear programme are implemented here and import nothing from the
repository.  Run from the repository root with
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py ...
"""

import argparse
import csv
import sys
import time
from math import ceil, log2, pi, sqrt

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
    """s[j] = chi(1 - g^(2j)) on the squares of F_p, g the least primitive root."""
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
    """Same sign on the squares of F_(r^2), r an odd prime, cyclic order."""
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
        s[j] = chi[((1 - e[0]) ** 2 - nu * e[1] ** 2) % r]
        e = mul(e, g2)
    return s


def multiplier(s):
    """K u = F[s F^-1 u] for real u; s is real and even, so K is real symmetric."""
    n = len(s)
    half = s[:n // 2 + 1].copy()
    return lambda u: np.fft.irfft(half * np.fft.rfft(u), n)


def walsh_reflection(m):
    """Dense five-cell Walsh reflection of the signed-sector draft; root index 0."""
    k = int(round(log2(m)))
    if 2 ** k != m or m < 4:
        raise ValueError("m must be a power of two, at least 4")
    n = 2 * m * m
    idx = np.arange(n)
    jj, uu, vv = idx // (m * m), (idx // m) % m, idx % m
    par = np.array([bin(i).count("1") & 1 for i in range(m)])
    dot = par[np.bitwise_and.outer(np.arange(m), np.arange(m))]
    expo = dot[uu[:, None], vv[None, :]] + dot[vv[:, None], uu[None, :]] + jj[:, None] * jj[None, :]
    H = (1.0 - 2.0 * (expo & 1)) / sqrt(n)
    c = 1.0 - 2.0 * dot[uu, vv]
    ext = vv != 0
    cells = []
    for j in (0, 1):
        sheet = jj == j
        cells += [sheet & (uu == 0) & (vv == 0), sheet & (uu != 0) & (vv == 0),
                  sheet & ext & (c > 0), sheet & ext & (c < 0)]
    PD = sum(np.outer(q, q) / q.sum() for q in (cell.astype(float) for cell in cells))
    one = np.ones(n)
    alpha = m / n
    A0 = ((jj == 0) & (vv == 0)).astype(float)
    A1 = ((jj == 1) & (vv == 0)).astype(float)
    V = (A0 - alpha * one) / sqrt(m * (1 - alpha))
    U = []
    for j, A in ((0, A0), (1, A1)):
        e = np.zeros(n)
        e[j * m * m] = 1.0
        U.append((e - A / m) / sqrt(1 - 1 / m))
    W0 = c * ext / sqrt(ext.sum())
    W = [W0, (1.0 - 2.0 * jj) * W0]
    jst = one / sqrt(n)
    K = H @ (np.eye(n) - PD) + PD - np.outer(jst, jst) - 2 * np.outer(V, V)
    for a, b in zip(U, W):
        K += np.outer(a, b) + np.outer(b, a) - np.outer(a, a) - np.outer(b, b)
    defects = (np.abs(K - K.T).max(), np.abs(K @ one).max(),
               np.abs(K @ K - np.eye(n) + np.outer(jst, jst)).max())
    return K, A0, defects


def window(n):
    T = ceil(n ** (1 / 3) - 1e-12)
    a = int(sqrt(T) + 1e-12)
    b = 4 * T
    return T, a, b, b - a


def orbit(K, n, steps, tau=0.0):
    """Yield (t, z_t, phi_t) for t = 0..steps; root weight 1, bulk weight tau/n."""
    fw = np.full(n, 4.0 * tau / n)
    fw[0] = 4.0
    z = np.zeros(n)
    for t in range(steps + 1):
        phi = np.sqrt(z * z + fw)
        yield t, z, phi
        z = (z + K(phi)) / 2


def theta_lp(s, side):
    """max sum F, F(1)=1, F even, supported on {1} and {s=side}, spectrum >= 0."""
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


def emit(writer_box, out, row):
    if writer_box[0] is None:
        writer_box[0] = csv.DictWriter(out, fieldnames=list(row), lineterminator="\n")
        writer_box[0].writeheader()
    writer_box[0].writerow(row)
    out.flush()
    print(" ".join(f"{k}={v}" for k, v in row.items()), flush=True)


def fmt(x):
    return f"{x:.10g}"


# ---------------------------------------------------------------- d2

def run_d2(args, out):
    box = [None]
    for p in args.primes:
        t0 = time.time()
        s = sign_prime(p)
        n = len(s)
        K = multiplier(s)
        T, a, b, d = window(n)
        tau = 1.0 / T
        W = 1.0 + tau * (1 - 1 / n)
        rn = sqrt(n)
        sumA = np.zeros(n)        # sum of A_+ over a+1..b
        sumAin = np.zeros(n)      # sum over a<t<b
        avgA = np.zeros(n)        # sum over a..b-1
        keep = {}
        r8 = 0.0
        rmax = 0.0
        z0orb = orbit(K, n, b, 0.0)
        cross = 0.0
        for (t, z, phi), (_, zz, _) in zip(orbit(K, n, b, tau), z0orb):
            Ap = (phi + z) / 2
            g = phi.sum() / (2 * rn)
            if t >= 1:
                r8 = max(r8, g / (sqrt(W) * (sqrt(2) + ceil(log2(t)) / 2)))
            cross = max(cross, float(np.sum((z - zz) ** 2)) / (2 * t * tau * (1 - 1 / n)) if t else 0.0)
            if a + 1 <= t <= b:
                sumA += Ap
            if a < t < b:
                sumAin += Ap
            if a <= t <= b - 1:
                avgA += Ap
            if t in (a, b):
                Kz = K(z)
                r = rn * (Kz - (phi - phi.mean()))
                rmax = max(rmax, float(np.linalg.norm(r)) / (2 * sqrt(n * W)))
                keep[t] = (z.copy(), phi.copy(), g, r, zz.copy())
        za, pa, ga, ra, z0a = keep[a]
        zb, pb, gb, rb, z0b = keep[b]
        U = rn / d * sumA
        E = rn / (2 * d) * (K(zb - za) + pb - pa)
        abar = avgA / d
        Rplus = rn * (abar + abar.mean() + K(abar)) / 2
        res_R = float(np.abs(Rplus - (U - E)).max())
        x = np.maximum(-rn * z0b, 0.0)
        C = np.abs(rn * z0a) + rn * sumAin
        F = E - U
        rho = F - (x - C) / d
        rho_alt = (rn * (pb - zb) / 2 - x) / d - (rn * pa - np.abs(rn * z0a)) / d - (gb - ga) / d + (rb - ra) / (2 * d)
        res_rho = float(np.abs(rho - rho_alt)[1:].max())
        rho2 = float(np.linalg.norm(rho[1:]))
        bound_meas = (3 * sqrt(n * tau) + sqrt(8 * n) + sqrt(2 * n * a / T) + rn * abs(gb - ga) + 2 * sqrt(n * W)) / d
        bound_r8 = (3 * sqrt(n * tau) + sqrt(8 * n) + sqrt(2 * n * a / T)
                    + rn * sqrt(W) * (sqrt(2) + ceil(log2(b)) / 2) + 2 * sqrt(n * W)) / d
        row = {
            "p": p, "n": n, "T": T, "a": a, "b": b, "d": d,
            "res_Rplus_eq_U_minus_E": fmt(res_R),
            "res_rho_decomposition": fmt(res_rho),
            "rho_l2": fmt(rho2),
            "bound_with_measured_masses": fmt(bound_meas),
            "bound_with_R8": fmt(bound_r8),
            "rho_l2_over_n16": fmt(rho2 / n ** (1 / 6)),
            "bound_R8_over_n16_logT": fmt(bound_r8 / (n ** (1 / 6) * np.log(2 + T))),
            "min_C_offroot": fmt(float(C[1:].min())),
            "F_root": fmt(float(F[0])),
            "mark_m": fmt(float(Rplus[0]) / rn),
            "g_a": fmt(ga), "g_b": fmt(gb),
            "max_R8_ratio": fmt(r8),
            "max_crossfloor_ratio": fmt(cross),
            "max_r_ratio": fmt(rmax),
        }
        worst = np.inf
        for eta in args.eta:
            lhs = sqrt(float(np.sum(np.maximum(F - eta, 0.0) ** 2)))
            model = sqrt(float(np.sum(np.maximum(x[1:] / d - eta, 0.0) ** 2)))
            row[f"tail_norm_eta{eta}"] = fmt(lhs)
            row[f"model_norm_eta{eta}"] = fmt(model)
            worst = min(worst, model + rho2 - lhs)
        row["min_slack_model_plus_rho_minus_tail"] = fmt(worst)
        row["seconds"] = f"{time.time() - t0:.1f}"
        emit(box, out, row)


# ---------------------------------------------------------------- cone

def cone_instances(args):
    for p in args.primes:
        s = sign_prime(p)
        n = len(s)
        K = multiplier(s)
        rn = sqrt(n)
        vecs = {}
        F = (s == -1) * (2 / (sqrt(p) + 1))
        F[0] = 1.0
        vecs["basic_minus"] = np.fft.fft(F).real / rn
        best = 0
        for mm in range(2, min(n, 400)):
            if n % mm == 0 and np.all(s[np.arange(1, mm) * (n // mm)] == -1):
                best = mm
        if best:
            v = np.zeros(n)
            v[::best] = best / rn
            vecs[f"subgroup_order_{best}"] = v
        if p <= args.lp_max:
            Fm = theta_lp(s, -1)
            vecs["lp_optimal_minus"] = np.fft.fft(Fm).real / rn
        yield f"prime_{p}", n, K, vecs
    for r in args.squares:
        s0 = sign_square(r)
        n = len(s0)
        rn = sqrt(n)
        for side, name in ((1, "forward"), (-1, "reverse")):
            K = multiplier(side * s0)
            vecs = {}
            if side == 1:
                F = (s0 == -1) * (2 / (r + 1))
                F[0] = 1.0
                vecs["basic_minus"] = np.fft.fft(F).real / rn
            else:
                v = np.zeros(n)
                v[::r - 1] = rn / ((r + 1) // 2)
                vecs["subfield_annihilator"] = v
            yield f"square_{r}_{name}", n, K, vecs
    for m in args.walsh:
        Kmat, A0, defects = walsh_reflection(m)
        n = 2 * m * m
        print(f"walsh m={m}: |K-K^T|={defects[0]:.2e} |K1|={defects[1]:.2e} |K^2-I+J|={defects[2]:.2e}", flush=True)
        yield f"walsh_{m}", n, (lambda u, M=Kmat: M @ u), {"planted_block": A0 * sqrt(n) / m}


def run_cone(args, out):
    box = [None]
    for name, n, K, vecs in cone_instances(args):
        t0 = time.time()
        T, a, b, d = window(n)
        rn = sqrt(n)
        sg = 0.0
        sroot = 0.0
        acc = {k: 0.0 for k in vecs}
        zb = None
        for t, z, phi in orbit(K, n, b, 0.0):
            if t == b:
                zb = z.copy()
                break
            Ap = (phi + z) / 2
            sg += phi.sum() / (2 * rn)
            sroot += Ap[0]
            for k, v in vecs.items():
                acc[k] += float(Ap @ v)
        y = rn * zb
        x = np.maximum(-y[1:], 0.0)
        for k, v in vecs.items():
            Pv = (v - v.mean() + K(v)) / 2
            pairing = -float(zb @ v)
            rhs = acc[k] - sg * rn * v.mean()
            v2 = float(np.sum(v[1:] ** 2))
            row = {
                "instance": name, "n": n, "T": T, "b": b, "d": d, "vector": k,
                "sum_v_over_sqrt_n": fmt(v.sum() / rn), "min_v": fmt(float(v.min())),
                "cone_defect_l2": fmt(float(np.linalg.norm(Pv))),
                "kappa_v": fmt(float(v[0])), "rho_b": fmt(sroot / b), "g_bar": fmt(sg / b),
                "z_b_root": fmt(float(zb[0])),
                "minus_pairing": fmt(pairing), "identity_rhs": fmt(rhs),
                "identity_residual": fmt(abs(pairing - rhs)),
                "v_offroot_l2sq": fmt(v2), "entry_cap_1_plus_sqrt_2n1": fmt(1 + sqrt(2 * n + 1)),
            }
            for eta in args.eta:
                bracket = v[0] * sroot - sg - eta * d - v[0] * max(-zb[0], 0.0)
                lower = n * max(bracket, 0.0) ** 2 / v2
                actual = float(np.sum(np.maximum(x - eta * d, 0.0) ** 2))
                row[f"lower_eta{eta}_over_n76"] = fmt(lower / n ** (7 / 6))
                row[f"actual_eta{eta}_over_n76"] = fmt(actual / n ** (7 / 6))
            row["seconds"] = f"{time.time() - t0:.1f}"
            emit(box, out, row)


# ---------------------------------------------------------------- fixed

def ansatz_energy():
    """E y^2 = 4 + sigma^2 for y = 2*sqrt(2)*cos(theta) + sigma*G with E|y| = 2."""
    from scipy import integrate, optimize, special
    a = 2 * sqrt(2)

    def mean_abs(sig):
        def f(th):
            mu = a * np.cos(th)
            return sig * sqrt(2 / pi) * np.exp(-mu * mu / (2 * sig * sig)) + mu * special.erf(mu / (sig * sqrt(2)))
        return integrate.quad(f, 0, pi)[0] / pi

    sig = optimize.brentq(lambda q: mean_abs(q) - 2, 0.1, 5)
    return sig * sig


def run_fixed(args, out):
    box = [None]
    sig2 = ansatz_energy()
    print(f"mean-field ansatz: sigma^2={sig2:.8f}, E y^2={4 + sig2:.8f}", flush=True)
    jobs = [("prime", p, 1) for p in args.primes]
    jobs += [("square", r, side) for r in args.squares for side in (1, -1)]
    for kind, q, side in jobs:
        t0 = time.time()
        s = side * (sign_prime(q) if kind == "prime" else sign_square(q))
        n = len(s)
        K = multiplier(s)
        rn = sqrt(n)
        T, a, b, d = window(n)
        steps = args.steps
        for cap, lim in zip(args.size_caps, args.step_caps):
            if n > cap:
                steps = min(steps, lim)
        # pass 1: reach the (approximate) fixed point
        zb = None
        maxnorm = 0.0
        deficit_b = 0.0
        for t, z, phi in orbit(K, n, steps, 0.0):
            maxnorm = max(maxnorm, float(z @ z))
            if t < b:
                deficit_b += 1 - (phi.sum() / (2 * rn)) ** 2
            if t == b:
                zb = z.copy()
        zs = z.copy()
        phis = phi.copy()
        resid = float(np.linalg.norm((zs + K(phis)) / 2 - zs))
        D2 = float(zs @ zs)
        gam_s = float(np.arcsinh(zs[0] / 2))
        kappa = float(np.exp(-gam_s))
        us, vs = np.maximum(zs, 0.0), np.maximum(-zs, 0.0)
        us[0] = vs[0] = 0.0
        # pass 2: budgets of Theorem C against that point
        sum_g = sum_delta = sum_gam = sum_occ = 0.0
        prev = None
        for t, z, phi in orbit(K, n, steps, 0.0):
            if prev is not None:
                sum_delta += float(np.sum((z - prev) ** 2))
            if t == steps:
                break
            prev = z.copy()
            sum_g += (phi.sum() / (2 * rn) - 1) ** 2
            sum_gam += (float(np.arcsinh(z[0] / 2)) - gam_s) ** 2
            sum_occ += float(us @ np.maximum(-z, 0.0) + vs @ np.maximum(z, 0.0))
        y = rn * zs[1:]
        y1 = rn * K(np.eye(1, n, 0).ravel())[1:]
        G = y - (kappa + 1 / kappa) * y1
        Gc = G - G.mean()
        var = float(np.mean(Gc ** 2))
        yb = rn * zb
        row = {
            "kind": kind, "q": q, "side": side, "n": n, "T": T, "b": b, "steps": steps,
            "residual_at_end": fmt(resid),
            "norm_sq_end": fmt(D2), "max_norm_sq_along_orbit": fmt(maxnorm),
            "norm_sq_at_b": fmt(float(zb @ zb)),
            "neg_part_sq_at_b": fmt(float(np.sum(np.minimum(zb[1:], 0.0) ** 2))),
            "pos_part_sq_at_b": fmt(float(np.sum(np.maximum(zb[1:], 0.0) ** 2))),
            "dist_sq_b_to_end": fmt(float(np.sum((zb - zs) ** 2))),
            "max_neg_y_at_b_over_d": fmt(float(np.max(-yb[1:])) / d),
            "sum_mass_deficit_before_b": fmt(deficit_b),
            "root_end": fmt(float(zs[0])), "kappa_from_root": fmt(kappa),
            "neg_part_sq_end": fmt(float(np.sum(vs ** 2))), "pos_part_sq_end": fmt(float(np.sum(us ** 2))),
            "sqrt_2n": fmt(sqrt(2 * n)),
            "budget_delta_over_Dsq": fmt(sum_delta / D2),
            "budget_mass_over_half_Dsq": fmt(sum_g / (D2 / 2)),
            "budget_root_over_half_Dsq": fmt(sum_gam / (D2 / 2)),
            "budget_occupation_over_half_Dsq": fmt(sum_occ / (D2 / 2)),
            "mean_abs_y_end": fmt(float(np.mean(np.abs(y)))),
            "mean_y_sq_end_offroot": fmt(float(np.mean(y ** 2))),
            "G_var": fmt(var),
            "G_skew": fmt(float(np.mean(Gc ** 3)) / var ** 1.5),
            "G_excess_kurtosis": fmt(float(np.mean(Gc ** 4)) / var ** 2 - 3),
            "corr_G_y1": fmt(float(np.corrcoef(G, y1)[0, 1])),
            "corr_Gsq_y1sq": fmt(float(np.corrcoef(G ** 2, y1 ** 2)[0, 1])),
            "ansatz_G_var": fmt(sig2), "ansatz_energy": fmt(4 + sig2),
        }
        if kind == "prime" and q <= args.lp_max:
            Fp, Fm = theta_lp(s, 1), theta_lp(s, -1)
            tp, tm = Fp.sum(), Fm.sum()
            up = np.fft.fft(Fp).real / rn
            vm = np.fft.fft(Fm).real / rn
            row.update({
                "lp_theta_plus_over_sqrt_n": fmt(tp / rn), "lp_theta_minus_over_sqrt_n": fmt(tm / rn),
                "lp_product_over_n_minus_1": fmt(tp * tm / n - 1),
                "lp_pair_norm_sq": fmt(float(np.sum(Fp[1:] ** 2) + np.sum(Fm[1:] ** 2))),
                "lp_pair_dist_to_end": fmt(float(np.linalg.norm(up - vm - zs))),
            })
        else:
            row.update({"lp_theta_plus_over_sqrt_n": "", "lp_theta_minus_over_sqrt_n": "",
                        "lp_product_over_n_minus_1": "", "lp_pair_norm_sq": "", "lp_pair_dist_to_end": ""})
        row["seconds"] = f"{time.time() - t0:.1f}"
        emit(box, out, row)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    q = sub.add_parser("d2")
    q.add_argument("--primes", type=int, nargs="+", required=True)
    q.add_argument("--eta", type=float, nargs="+", default=[0.005, 0.02, 0.1])
    q.add_argument("--out", required=True)
    q = sub.add_parser("cone")
    q.add_argument("--primes", type=int, nargs="*", default=[])
    q.add_argument("--squares", type=int, nargs="*", default=[])
    q.add_argument("--walsh", type=int, nargs="*", default=[])
    q.add_argument("--lp-max", type=int, default=0)
    q.add_argument("--eta", type=float, nargs="+", default=[0.0, 0.005, 0.1])
    q.add_argument("--out", required=True)
    q = sub.add_parser("fixed")
    q.add_argument("--primes", type=int, nargs="*", default=[])
    q.add_argument("--squares", type=int, nargs="*", default=[])
    q.add_argument("--steps", type=int, default=200000)
    q.add_argument("--size-caps", type=int, nargs="*", default=[20000, 200000])
    q.add_argument("--step-caps", type=int, nargs="*", default=[40000, 4000])
    q.add_argument("--lp-max", type=int, default=0)
    q.add_argument("--out", required=True)
    args = parser.parse_args()
    with open(args.out, "w", newline="") as out:
        {"d2": run_d2, "cone": run_cone, "fixed": run_fixed}[args.cmd](args, out)


if __name__ == "__main__":
    main()
