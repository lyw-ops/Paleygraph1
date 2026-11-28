"""Round 195 (l-criteria-field-test): evaluate archived (L)-side criteria over F_q.

Floating-point diagnostics only (numpy FFT, float64). One JSON line per
(order, criterion, parameter) on stdout.

Quantities, with definitions as in the cited notes (see the report
research/native-claude-l-criteria-field-test-195.md for the quotations):

  E1  (research/signed-drift.md, first section and "Two signed comparison
       inequalities"): stationary spectra A_+ = A, A_- = B of the smoothing
       fixed point v = K Phi(v) at weights w_0 = 1, w_i = tau/n; reported
       ||A_-||_2 (and ||A_+||_2 as control).
  E1' (same note): signed drifts d_sigma(T) = sigma <z_T, A_sigma> / T of the
       averaged iteration z_{t+1} = (z_t + K Phi(z_t))/2 from z_0 = 0, computed
       by the archive's own signed_drift.drift_rows (unmodified), with the LP
       upper bounds d_sigma^LP(T) at small orders.
  E15 (research/projected-cap-completion-108.md): c_eps, ell_eps, d_eps on the
       real capped fixed point U = K Phi_t(C_M(U)) of research/real-amplitude-cap-102.md
       (t_0 = n, t_i = t), with bounds (2) and (3) of the 108 note.

Field signs s(j) = chi_q(1 - g^(2j)) come from research/paley-194-nsuniv-field.py
(construction A), loaded by path and not modified.  Square signs can
alternatively come from the archive's square_control.square_field_sign (option
--square-archive) for the pipeline check against data/signed-drift.csv.

Usage:
  .venv/bin/python -B research/paley-195-lcrit-compute.py ORDER [ORDER ...]
      [--tau 0.2 0.05 0.01] [--depths 32 128 512] [--cap 0.2:10 0.05:10 0.01:10]
      [--lp-max-order 2500] [--square-archive] [--skip-drift] [--skip-cap]
ORDER is p or p^k.
"""

import argparse
import importlib.util
import json
import sys
import time
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from smoothing import kernel_action, smoothing  # noqa: E402
import signed_drift  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "nsuniv_field", ROOT / "research" / "paley-194-nsuniv-field.py")
field = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(field)


def field_sign(p, k, archive_square=False):
    if archive_square and k == 2:
        from square_control import square_field_sign
        return square_field_sign(p).astype(np.int8), "square_control.square_field_sign"
    s, info = field.sign_a(p, k)
    return s.astype(np.int8), f"paley-194-nsuniv-field.sign_a {info}"


# ---------------------------------------------------------------- E1: stationary norms

def stationary_norms(sign, tau, tol=1e-10, max_steps=20000):
    """Same solve and same normalisation as signed_drift.drift_rows."""
    n = len(sign)
    weights = np.full(n, tau / n)
    weights[0] = 1
    roots = np.sqrt(weights)
    target, metrics = smoothing(sign, tau, tol, max_steps)
    gamma = np.arcsinh(target / (2 * roots))
    plus = roots * np.exp(gamma)
    minus = roots * np.exp(-gamma)
    W = weights.sum()
    # A_sigma positive with sum sqrt(n W) and K A = A - sqrt(W/n) 1 (signed-drift.md)
    sector_plus = np.linalg.norm(kernel_action(sign, plus) - (plus - sqrt(W / n)))
    sector_minus = np.linalg.norm(kernel_action(sign, minus) - (-minus + sqrt(W / n)))
    return {
        "norm_minus": float(np.linalg.norm(minus)),
        "norm_plus": float(np.linalg.norm(plus)),
        "norm_minus_bulk": float(np.linalg.norm(minus[1:])),
        "norm_plus_bulk": float(np.linalg.norm(plus[1:])),
        "minus_mark": float(minus[0]),
        "plus_mark": float(plus[0]),
        "max_minus_bulk_scaled": float(np.max(minus[1:]) * sqrt(n)),
        "max_plus_bulk_scaled": float(np.max(plus[1:]) * sqrt(n)),
        "sum_minus_over_sqrt_nW": float(minus.sum() / sqrt(n * W)),
        "sector_residual_plus": float(sector_plus),
        "sector_residual_minus": float(sector_minus),
        "gamma0": float(gamma[0]),
        "stationary_residual_l2": float(metrics[-2]),
        "stationary_steps": int(metrics[-1]),
    }


# ---------------------------------------------------------------- E15: capped completion

def capped_fixed_point(sign, t, M, tol=1e-11, max_steps=400000):
    """U = K Phi_t(C_M(U)), t_0 = n, t_i = t (real-amplitude-cap-102.md)."""
    n = len(sign)
    four_t = np.full(n, 4.0 * t)
    four_t[0] = 4.0 * n
    U = np.zeros(n)
    lip = M / sqrt(4 * t + M * M)
    step_norm = np.inf
    for step in range(1, max_steps + 1):
        C = np.clip(U, -M, M)
        new = kernel_action(sign, np.sqrt(four_t + C * C))
        step_norm = np.linalg.norm(new - U) / sqrt(n)  # ||.||_{2,n}
        U = new
        if step >= 3 and step_norm <= tol:
            break
    return U, step, step_norm, lip


def cap_quantities(sign, q, t, M, theta_ratio):
    n = len(sign)
    t0 = time.time()
    U, steps, step_norm, lip = capped_fixed_point(sign, t, M)
    four_t = np.full(n, 4.0 * t)
    four_t[0] = 4.0 * n
    C = np.clip(U, -M, M)
    a = np.sqrt(four_t + C * C)
    resid = np.linalg.norm(kernel_action(sign, a) - U) / sqrt(n)
    mu = a.mean()
    nu = 2 * sqrt(1 + t - t / n)
    A = sqrt(M * M + 4 * t)
    alpha = nu * nu - mu * mu
    alpha_direct = float(np.mean(np.maximum(U * U - M * M, 0.0)))
    out = {
        "t": t, "M": M, "A": A, "mu": float(mu), "nu": nu, "alpha": float(alpha),
        "alpha_direct": alpha_direct, "U0_over_sqrt_n": float(U[0] / sqrt(n)),
        "cap_steps": steps, "cap_last_step_2n": float(step_norm),
        "cap_fixed_residual_2n": float(resid), "cap_lipschitz": lip,
        "cap_error_bound_2n": float(lip * step_norm / (1 - lip)),
        "max_abs_U_bulk": float(np.max(np.abs(U[1:]))),
        "max_U_bulk": float(np.max(U[1:])), "min_U_bulk": float(np.min(U[1:])),
        "sd_U_bulk": float(np.std(U[1:])),
    }
    sqrt_qn = sqrt(q / n)
    cond3 = A >= nu + (nu * nu / 2) * sqrt_qn
    for eps, name in ((-1, "minus"), (1, "plus")):
        z = a - eps * U
        T = np.maximum(eps * U - A, 0.0)
        T[0] = 0.0
        KT = kernel_action(sign, T)
        slack = np.maximum(z, 0.0)
        excess = eps * KT - slack
        c = float(max(np.max(excess), 0.0))
        argmax = int(np.argmax(excess))
        ell = max(eps * KT[0], 0.0) / sqrt(n)
        d = z[0] / sqrt(n)
        b2 = (nu + c) / (d - ell) if d - ell > 0 else float("inf")
        b3 = (nu / 2 + (c + (nu / 2) * (2 - d)) / (d - ell)) if (cond3 and d - ell > 0) else None
        # independent sanity: completed row (1) is nonnegative and its centred part in -eps sector
        B = z + T - eps * KT + c
        sector = np.linalg.norm(kernel_action(sign, B) - (-eps) * (B - B.mean())) / sqrt(n)
        out[name] = {
            "c": c, "ell": float(ell), "d": float(d),
            "mean_T": float(T.mean()), "support_T": int((T > 0).sum()),
            "max_eps_KT": float(np.max(eps * KT)), "argmax_c": argmax,
            "slack_at_argmax": float(slack[argmax]),
            "bound2": float(b2), "bound3": b3,
            "theta_over_sqrt_n": theta_ratio.get(name),
            "row_min": float(B.min()), "row_sector_residual_2n": float(sector),
        }
    out["cond3_holds"] = bool(cond3)
    out["seconds"] = round(time.time() - t0, 2)
    return out


# ---------------------------------------------------------------- driver

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orders", nargs="+")
    ap.add_argument("--tau", nargs="+", type=float, default=[0.2, 0.05, 0.01])
    ap.add_argument("--depths", nargs="+", type=int, default=[32, 128, 512])
    ap.add_argument("--cap", nargs="+", default=["0.2:10", "0.05:10", "0.01:10", "0.05:3", "0.05:4", "0.05:6"])
    ap.add_argument("--lp-max-order", type=int, default=2500)
    ap.add_argument("--square-archive", action="store_true")
    ap.add_argument("--skip-drift", action="store_true")
    ap.add_argument("--skip-cap", action="store_true")
    ap.add_argument("--theta", nargs="*", default=[],
                    help="ORDER=theta_plus,theta_minus benchmarks (read from archive tables)")
    args = ap.parse_args()
    bench = {}
    for item in args.theta:
        key, val = item.split("=")
        tp, tm = (float(x) for x in val.split(","))
        bench[key] = (tp, tm)

    for text in args.orders:
        p, k = field.parse_order(text)
        q = p ** k
        t_sign = time.time()
        sign, src = field_sign(p, k, args.square_archive)
        n = len(sign)
        assert n == (q - 1) // 2
        base = {"order": text, "q": q, "p": p, "k": k, "n": n,
                "class": ("square r=1 mod 4" if k % 2 == 0 and (p ** (k // 2)) % 4 == 1 else
                          "square r=3 mod 4" if k % 2 == 0 else
                          "prime" if k == 1 else "non-square prime power"),
                "sign_source": src, "sign_seconds": round(time.time() - t_sign, 2)}
        theta_ratio = {}
        if k % 2 == 0:
            r = p ** (k // 2)
            theta_ratio = {"plus": (r - 1) / sqrt(n), "minus": (r + 1) / 2 / sqrt(n)}
            base["theta_source"] = "exact square values r-1, (r+1)/2"
        elif text in bench:
            theta_ratio = {"plus": bench[text][0] / sqrt(n), "minus": bench[text][1] / sqrt(n)}
            base["theta_source"] = "archive table (passed with --theta)"
        for tau in args.tau:
            t1 = time.time()
            rec = dict(base, criterion="E1_norm", tau=tau, **stationary_norms(sign, tau))
            rec["seconds"] = round(time.time() - t1, 2)
            print(json.dumps(rec), flush=True)
            if args.skip_drift:
                continue
            t1 = time.time()
            for row in signed_drift.drift_rows(sign, tau, args.depths, q <= args.lp_max_order):
                (depth, stationary_log, mean_log, baseline, plus_drift, minus_drift, plus_lp,
                 minus_lp, plus_err, minus_err, normsq, resid) = row
                rec = dict(base, criterion="E1_drift", tau=tau, T=depth,
                           stationary_log=float(stationary_log), mean_iterate_log=float(mean_log),
                           M_T=float(baseline), d_plus=float(plus_drift), d_minus=float(minus_drift),
                           d_plus_lp=(float(plus_lp) if plus_lp != "" else None),
                           d_minus_lp=(float(minus_lp) if minus_lp != "" else None),
                           plus_identity_error=float(plus_err), minus_identity_error=float(minus_err),
                           iterate_norm_sq_over_depth=float(normsq), stationary_residual_l2=float(resid))
                W = 1 + tau * (n - 1) / n
                E = 0.5 * ((1 + tau) * np.log(1 + tau) - tau * np.log(tau))
                # one-sided estimate, sigma = -1: -log(theta_+/sqrt n) <= E - Hbar_T + d_-(T)
                rec["E_tau"] = float(E)
                rec["minus_side_rhs"] = float(E - mean_log + minus_drift)
                print(json.dumps(rec), flush=True)
            sys.stdout.flush()
        if not args.skip_cap:
            for spec in args.cap:
                t, M = (float(x) for x in spec.split(":"))
                rec = dict(base, criterion="E15_cap", **cap_quantities(sign, q, t, M, theta_ratio))
                print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
