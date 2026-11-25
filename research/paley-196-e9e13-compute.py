"""Round 196, call l-criteria-e9-e13: floating diagnostics for inventory rows E9 and E13.

E9  (research/averaged-mark-35.md, sections 1-5): the averaged projected rows
    z_{sigma,T} = X_{sigma,T}/M_T of eq. (4), built from the zero-start undamped
    Picard path v^{(t+1)} = K phi_t, phi_t = sqrt(v^{(t)2} + 4w), w_0 = 1,
    w_i = tau/n.  By eq. (1) a nonnegative mean-one even row p in 1+V_+ has
    p_0 <= theta_+, and such a row with any prescribed mark m in [1, theta_+]
    exists (mix an optimum with the uniform row).  So a mark-, mean- and
    sector-preserving nonnegative completion of z_{sigma,T} exists iff
    1 <= z_{sigma,T}(0) <= theta_sigma.  The (L)-side row is sigma = +
    (it lower-bounds theta_+, i.e. upper-bounds theta_- = n/theta_+);
    sigma = - is the (U)-side control of section 5.
    Also the single-time rows 1 + P_sigma A_{sigma,t}/mu_t (round 34, eq. (19)),
    used only to reproduce the archived square mark 267.604... at 389^2, t = 48.

E13 (research/critical-shell-44.md): the critical-slice score
    S_{sigma,T} = max { sigma <mu, Y_T> : mu >= 0, mu in R1 + V_sigma,
                        sum mu = 1, sqrt(n) mu_0 = a = sqrt(W) },
    Y_T = sqrt(n) v_T on the same Picard path, with B_T, F_T, C and bound (3).
    Solved as the even-row LP of the note's "Verifying the true slice LP"
    section (cosine coefficients on the sigma-frequencies), in float64 with
    HiGHS; no Arb enclosure.

Signs: primes theta.paley_sign; squares square_control.square_field_sign;
non-square prime powers research/paley-194-nsuniv-field.py construction A.
None of these files is modified.
"""

import argparse
import importlib.util
import json
import sys
import time
from math import sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from smoothing import kernel_action  # noqa: E402
from theta import paley_sign  # noqa: E402
from square_control import square_field_sign  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "nsuniv_field", ROOT / "research" / "paley-194-nsuniv-field.py")
field = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(field)


def parse_order(text):
    """'p' (prime), 'r^2' (square of prime r), 'p^k' (prime power)."""
    if "^" in text:
        p, k = map(int, text.split("^"))
    else:
        p, k = int(text), 1
    return p, k


def get_sign(p, k):
    if k == 1:
        return np.asarray(paley_sign(p), dtype=np.int64), "theta.paley_sign"
    if k == 2:
        return np.asarray(square_field_sign(p), dtype=np.int64), "square_control.square_field_sign"
    s, info = field.sign_a(p, k)
    return s.astype(np.int64), f"paley-194-nsuniv-field.sign_a {info}"


def projector(sign, sigma, x):
    return (x - x.mean() + sigma * kernel_action(sign, x)) / 2


# ----------------------------------------------------------------------------- E9

def e9_rows(sign, tau, depths, single_times=()):
    n = len(sign)
    w = np.full(n, tau / n)
    w[0] = 1.0
    c = tau / n
    W = 1 + (n - 1) * c
    Tmax = max(list(depths) + list(single_times) + [1])
    v = np.zeros(n)
    vs = [v]          # v^{(0)}
    phis, mus = [], []
    # we need v^{(t)} for t <= Tmax+1 and phi_t, mu_t for t <= Tmax
    acc = {1: np.zeros(n), -1: np.zeros(n)}
    sum_mu = 0.0
    sum_mu2 = 0.0
    sum_v0sq = 0.0
    out = []
    E1 = None
    for t in range(0, Tmax + 1):
        phi = np.sqrt(v * v + 4 * w)
        mu = phi.sum() / (2 * n)
        v_next = kernel_action(sign, phi)
        if t == 0:
            E1 = float(v_next @ v_next)
            mu0 = mu
            phi0_0 = phi[0]
        if t >= 1:
            sum_mu += mu
            sum_mu2 += mu * mu
            for sigma in (1, -1):
                acc[sigma] += (phi + sigma * v) / 2
        sum_v0sq += v[0] ** 2
        if t >= 1 and t in single_times:
            for sigma in (1, -1):
                A = (phi + sigma * v) / 2
                z = 1 + projector(sign, sigma, A) / mu
                out.append(dict(kind="e9_single_time", t=t, sigma=sigma,
                                mark=float(z[0]), mean_raw=float(A.mean()), mu=float(mu),
                                row_min=float(z.min())))
        if t >= 1 and t in depths:
            T = t
            M = sum_mu / T
            B = W + (1 - sqrt(c)) ** 2 * (1 - 1 / n) / T
            rec = dict(kind="e9_averaged", T=T, M_T=M, sqrtn_M_T=sqrt(n) * M,
                       n_M_T_sq=n * M * M, B_nT=B, n_mean_mu_sq=n * sum_mu2 / T,
                       v0_t=float(v[0]), v0_next=float(v_next[0]),
                       eq8_avg_v0sq=(sum_v0sq + v_next[0] ** 2) / T,
                       E1=E1, E1_formula=4 * (1 - sqrt(c)) ** 2 * (1 - 1 / n))
            X = {}
            for sigma in (1, -1):
                Xs = M + projector(sign, sigma, acc[sigma] / T)
                X[sigma] = Xs
                z = Xs / M
                key = "plus" if sigma == 1 else "minus"
                rec[f"X_{key}_0"] = float(Xs[0])
                rec[f"z_{key}_0"] = float(z[0])
                rec[f"z_{key}_0_over_sqrtn"] = float(z[0]) / sqrt(n)
                rec[f"z_{key}_min"] = float(z.min())
                rec[f"z_{key}_negmass"] = float(np.clip(-z, 0, None).sum() / n)
                rec[f"z_{key}_mean"] = float(z.mean())
                # sector check: centred part of z lies in V_sigma: K(z-1) = sigma (z-1)
                zc = z - z.mean()
                rec[f"z_{key}_sector_resid"] = float(
                    np.abs(kernel_action(sign, zc) - sigma * zc).max())
            # identity (6) checks (uses the stored v0 history implicitly via X)
            rec["X_diff_0"] = rec["X_plus_0"] - rec["X_minus_0"]
            rec["X_sum_0"] = rec["X_plus_0"] + rec["X_minus_0"]
            rec["eq9_theta_plus_lower_over_sqrtn"] = rec["X_plus_0"] / sqrt(B)
            rec["eq9_theta_plus_upper_over_sqrtn"] = (sqrt(B) / rec["X_minus_0"]
                                                      if rec["X_minus_0"] > 0 else None)
            rec["eq10_limit_factor"] = sqrt(1 + tau + 1 / T)
            out.append(rec)
        vs.append(v_next)
        v = v_next
    # identity (6) at the recorded depths, recomputed from the v_0 history
    v0 = np.array([x[0] for x in vs])
    for rec in out:
        if rec["kind"] != "e9_averaged":
            continue
        T = rec["T"]
        diff = sum(v0[t] + v0[t + 1] for t in range(1, T + 1)) / (2 * T)
        rec["eq6_diff_resid"] = abs(rec["X_diff_0"] - diff)
    return dict(W=W, mu0=mu0), out


# ---------------------------------------------------------------------------- E13

class Slice:
    def __init__(self, sign):
        self.sign = sign
        self.n = n = len(sign)
        half = n // 2
        self.rows_i = np.arange(0, half + 1)            # even rows: i and n-i coincide
        self.positions = {}
        self.cos = {}
        for sigma in (1, -1):
            pos = np.array([j for j in range(1, half + 1) if sign[j] == sigma])
            self.positions[sigma] = pos
            self.cos[sigma] = np.cos(2 * np.pi * np.outer(self.rows_i, pos) / n)
        self.fullcos = None

    def score(self, sigma, y, a):
        n = self.n
        pos = self.positions[sigma]
        # objective coefficient of c_j: sum_i sigma*y_i cos(2 pi i j / n) / n (full sum)
        i = np.arange(n)
        cost = (np.cos(2 * np.pi * np.outer(pos, i) / n) @ (sigma * y)) / n
        A_ub = -self.cos[sigma]
        b_ub = np.ones(len(self.rows_i))
        A_eq = np.ones((1, len(pos)))
        b_eq = [sqrt(n) * a - 1]
        res = linprog(-cost, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq,
                      bounds=(None, None), method="highs")
        if res.status == 2:
            return None, "infeasible", None
        if not res.success:
            return None, f"status{res.status}", None
        coeffs = res.x
        row = 1 + self.cos[sigma] @ coeffs
        return float(cost @ coeffs + (sigma * y).mean()), "optimal", float(row.min())

    def max_mark(self, sigma):
        """theta_sigma / sqrt(n) by the same even-row LP without the mark constraint
        (used only to check emptiness of the slice; NOT a benchmark)."""
        pos = self.positions[sigma]
        if len(pos) == 0:          # only the uniform row (degenerate tiny orders)
            return 1 / sqrt(self.n)
        res = linprog(-np.ones(len(pos)), A_ub=-self.cos[sigma],
                      b_ub=np.ones(len(self.rows_i)), bounds=(None, None), method="highs")
        assert res.success
        return (1 + res.x.sum()) / sqrt(self.n)


def e13_rows(sign, tau, depths, signs=(-1, 1), force_lp=False):
    n = len(sign)
    sl = Slice(sign)
    a = sqrt(1 + (1 - 1 / n) * tau)
    a0 = 1 / sqrt(n)
    C = a - a0
    w = np.full(n, tau / n)
    w[0] = 1.0
    v = np.zeros(n)
    F = B = 0.0
    out = []
    lp_mark = {s: sl.max_mark(s) for s in signs}
    for t in range(1, max(depths) + 1):
        phi = np.sqrt(v * v + 4 * w)
        g = phi.sum() / (2 * sqrt(n))
        F += 2 * (a - g)
        B += 2 - phi[0] + sqrt(v[0] ** 2 + 4 * tau / n)
        v = kernel_action(sign, phi)
        if t not in depths:
            continue
        y = sqrt(n) * v
        for sigma in signs:
            t0 = time.time()
            empty_by_mark = lp_mark[sigma] < a * (1 - 1e-9)
            if empty_by_mark and not force_lp:
                S, status, rowmin = None, "empty_by_mark_lp", None
            else:
                S, status, rowmin = sl.score(sigma, y, a)
            rec = dict(kind="e13", T=t, sigma=sigma, a=a, C=C, F_T=F, B_T=B, aB_T=a * B,
                       status=status, lp_seconds=time.time() - t0,
                       lp_max_mark_over_sqrtn=lp_mark[sigma],
                       empty_by_mark=bool(empty_by_mark),
                       Y_mean=float(y.mean()))
            if S is not None:
                D = S + a * B
                rec.update(S=S, S_over_T=S / t, D=D, twoCT=2 * C * t, D_minus_F=D - F,
                           row_min=rowmin)
                rec["bound3"] = a + C * (D - F) / (2 * C * t - D) if D < 2 * C * t else None
            out.append(rec)
    return dict(a=a, C=C), out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("order", help="p, r^2 or p^k")
    ap.add_argument("--tau", type=float, nargs="+", required=True)
    ap.add_argument("--tau-label", nargs="*", default=None)
    ap.add_argument("--e9-depths", type=int, nargs="*", default=[])
    ap.add_argument("--single-times", type=int, nargs="*", default=[])
    ap.add_argument("--e13-depths", type=int, nargs="*", default=[])
    ap.add_argument("--e13-signs", type=int, nargs="*", default=[-1, 1])
    ap.add_argument("--cls", default="")
    ap.add_argument("--force-lp", action="store_true", help="solve the slice LP even if the mark LP says empty")
    args = ap.parse_args()
    p, k = parse_order(args.order)
    t0 = time.time()
    sign, info = get_sign(p, k)
    q = p ** k
    n = len(sign)
    assert n == (q - 1) // 2 and sign[0] == 0 and np.all(np.abs(sign[1:]) == 1)
    assert np.all(sign[1:] == sign[1:][::-1])           # evenness of the sign
    sign_seconds = time.time() - t0
    labels = args.tau_label or [repr(x) for x in args.tau]
    for tau, lab in zip(args.tau, labels):
        base = dict(order=args.order, q=q, p=p, k=k, n=n, cls=args.cls, tau=tau,
                    tau_label=lab, sign_source=info, sign_seconds=sign_seconds)
        if args.e9_depths or args.single_times:
            meta, rows = e9_rows(sign, tau, set(args.e9_depths), set(args.single_times))
            for r in rows:
                print(json.dumps({**base, **meta, **r}), flush=True)
        if args.e13_depths:
            meta, rows = e13_rows(sign, tau, set(args.e13_depths), tuple(args.e13_signs), args.force_lp)
            for r in rows:
                print(json.dumps({**base, **meta, **r}), flush=True)


if __name__ == "__main__":
    main()
