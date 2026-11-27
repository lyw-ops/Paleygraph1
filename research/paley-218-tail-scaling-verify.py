"""Round 218: small-order verification of what the tail-scaling runs rely on.

Independent dense evaluation in the unscaled units of the mission statement
(z, phi, weights w_0 = 1, w_i = tau/n, explicit sqrt(n) factors), compared
with the scaled FFT implementation in paley-218-tail-scaling-run.py, plus the
identities and inequalities of the four coordinator drafts that the report
uses.  One CSV row per (order, side, check): the residual or the two sides of
an inequality.  Floating point only.
"""

import argparse
import csv
import importlib.util
from math import log, sqrt
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
spec = importlib.util.spec_from_file_location("tail_run", HERE / "paley-218-tail-scaling-run.py")
tail_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tail_run)


def dense_kernel(sign):
    """K from the cosine sum, with no FFT."""
    n = len(sign)
    k = np.arange(n)
    column = np.cos(2 * np.pi * np.outer(k, k) / n) @ sign.astype(float) / n
    return column[(k[:, None] - k[None, :]) % n]


def checks(kind, q, char, side, rows):
    def emit(name, value, bound="", ok=""):
        if ok == "" and isinstance(bound, (int, float)):
            ok = int(value <= bound)  # residual rows: tolerance check
        rows.append({"kind": kind, "q": q, "side": side, "check": name,
                     "value": value, "bound": bound, "ok": ok})

    if kind == "prime":
        from theta import paley_sign
        sign = tail_run.prime_sign(char)
        emit("sign_equals_repo_paley_sign", int(np.array_equal(sign, paley_sign(char))), 1,
             int(np.array_equal(sign, paley_sign(char))))
    else:
        from square_control import square_field_sign
        sign = tail_run.square_sign(char)
        same = int(np.array_equal(sign, square_field_sign(char)))
        emit("sign_equals_repo_square_field_sign", same, 1, same)
    n = len(sign)
    Kd = side * dense_kernel(sign)
    J = np.full((n, n), 1 / n)
    emit("dense_K_symmetric", float(np.max(np.abs(Kd - Kd.T))), 1e-12)
    emit("dense_K2_equals_I_minus_J", float(np.max(np.abs(Kd @ Kd - np.eye(n) + J))), 1e-12)
    entry = float(np.max(np.abs(Kd)))
    emit("entry_bound_max_abs_K_vs_sqrt_q_over_n", entry, sqrt(q) / n, int(entry <= sqrt(q) / n + 1e-12))
    kernel = tail_run.Kernel(side * sign.astype(float))
    rng = np.random.default_rng(q)
    probe = rng.standard_normal(n)
    # the dense cosine-sum kernel itself carries rounding of order 1e-13 at n ~ 5000
    emit("padded_fft_K_vs_dense", float(np.max(np.abs(kernel(probe) - Kd @ probe))), 1e-11)

    # ---- mission formulas in unscaled units
    T, a, b = tail_run.window(n)
    d, tau = b - a, 1 / T
    w = np.full(n, tau / n)
    w[0] = 1
    Wsum = w.sum()

    def orbit(weights, steps):
        zs, phis = [np.zeros(n)], []
        for _ in range(steps + 1):
            phi = np.sqrt(zs[-1] ** 2 + 4 * weights)
            phis.append(phi)
            zs.append((zs[-1] + Kd @ phi) / 2)
        return np.array(zs), np.array(phis)

    z, phi = orbit(w, b)
    A_plus = (phi + z[:-1]) / 2
    U = sqrt(n) / d * A_plus[a + 1: b + 1].sum(axis=0)
    E = sqrt(n) / (2 * d) * (Kd @ (z[b] - z[a]) + phi[b] - phi[a])
    P_plus = (np.eye(n) - J + Kd) / 2
    R = sqrt(n) * (J + P_plus) @ A_plus[a:b].mean(axis=0)
    emit("draft1_R_plus_equals_U_minus_E", float(np.max(np.abs(R - (U - E)) / np.maximum(1, np.abs(R)))), 1e-11)
    emit("draft1_U_nonnegative_min", float(U.min()), 0, int(U.min() >= 0))
    F = E - U
    g, mark = R.mean(), R[0] / sqrt(n)

    # pinned row and its negative part (negative-spectrum draft)
    ell = P_plus[:, 0]
    pad = 1 - ell / ell[0]
    emit("draft1_padding_range_min", float(pad.min()), 0, int(pad.min() >= -1e-12))
    emit("draft1_padding_range_max", float(pad.max()), 2, int(pad.max() <= 2 + 1e-12))
    Y = R / mark + (1 - g / mark) * pad
    neg_formula = np.maximum(F + (g - mark) * pad, 0) / mark
    emit("draft1_pinned_negative_part_formula", float(np.max(np.abs(np.maximum(-Y, 0) - neg_formula))), 1e-11)

    # compare with the scaled FFT implementation
    result = tail_run.analyse(kind, q, char, side, sign)
    emit("run_vs_dense_g", abs(result["g"] - g), 1e-10)
    emit("run_vs_dense_m", abs(result["m"] - mark), 1e-10)
    emit("run_vs_dense_max_deficit", abs(result["max_deficit"] - F[1:].max()), 1e-10)
    for eta in tail_run.ETAS:
        dense_tail = float(np.sum(np.maximum(F - eta, 0) ** 2) / sqrt(n))
        emit(f"run_vs_dense_tail_{eta}", abs(result[f"tail_{eta}"] - dense_tail), 1e-10)

    # ---- terminal-occupation draft: speed and remainder bounds
    delta_norms = np.linalg.norm(np.diff(z, axis=0), axis=1)
    emit("draft2_speed_monotone_max_increase", float(np.max(np.diff(delta_norms))), 0,
         int(np.max(np.diff(delta_norms)) <= 1e-12))
    worst = max(float(np.sum((z[k + h] - z[k]) ** 2)) / (2 * Wsum * h)
                for h in (1, 2, a + 1, d) for k in range(0, b + 1 - h))
    emit("draft2_increment_energy_over_2Wh_max", worst, 1, int(worst <= 1 + 1e-12))
    worst = 0.0
    for t in range(1, b + 1):
        h = int(sqrt(t))
        N = t - h + 1
        worst = max(worst, delta_norms[t] ** 2 / (4 * Wsum / h + 2 * Wsum * (h - 1) / N))
    emit("draft2_speed_bound_ratio_max", worst, 1, int(worst <= 1 + 1e-12))
    y, psi = sqrt(n) * z, sqrt(n) * phi
    r = [Kd @ y[t] - (psi[t] - psi[t].mean()) for t in (a, b)]
    terminal = ((psi[b] - y[b]) / 2 - psi[a] - sqrt(n) * A_plus[a + 1: b].sum(axis=0)
                - (psi[b].mean() - psi[a].mean()) / 2 + (r[1] - r[0]) / 2) / d
    emit("draft2_terminal_identity", float(np.max(np.abs(F - terminal) / np.maximum(1, np.abs(R)))), 1e-11)
    emit("draft2_remainder_r_b_norm_over_sqrt_nW_b^-1/4",
         float(np.linalg.norm(r[1]) / (sqrt(n * Wsum) * (b + 1) ** -0.25)), "O(1)")

    # ---- transport draft: cross-floor identity (lag 0) and endpoint bound (2)
    w0 = np.zeros(n)
    w0[0] = 1
    z0, phi0 = orbit(w0, b)
    worst = 0.0
    for t in range(b):
        D0, D1 = z[t] - z0[t], z[t + 1] - z0[t + 1]
        V = phi[t] - phi0[t]
        Q = float(np.sum(phi[t] * phi0[t] - z[t] * z0[t] - 4 * np.sqrt(w * w0)))
        lhs = D1 @ D1 + (D1 - D0) @ (D1 - D0) + Q + 0.5 * n * V.mean() ** 2
        worst = max(worst, abs(lhs - (D0 @ D0 + 2 * tau * (1 - 1 / n))))
        assert Q >= -1e-12
    emit("draft3_cross_floor_identity_1", worst, 1e-11)
    ratio = max(float(np.sum((z[t] - z0[t]) ** 2)) / (2 * t * tau) for t in range(1, b + 1))
    emit("draft3_cross_floor_distance_over_2_t_tau_max", ratio, 1, int(ratio <= 1 + 1e-12))

    # ---- obstruction draft: sector identity (1), bound (2), pairing (3), chain (5)
    yb, psib = sqrt(n) * z0[b], sqrt(n) * phi0[b]
    delta = sqrt(n) * (z0[b + 1] - z0[b])
    worst = 0.0
    for s in (-1, 1):
        A_s = (psib + s * yb) / 2
        worst = max(worst, float(np.max(np.abs(
            Kd @ A_s - s * A_s - (delta - s * (Kd @ delta) - s * psib.mean() / 2)))))
    emit("draft4_sector_identity_1", worst, 1e-10)
    L = log(2 + T)
    cap = sqrt(T) / L ** 2
    Wm = np.maximum(-yb - cap, 0)
    Wm[0] = 0
    S = np.flatnonzero(Wm)
    r_minus = Kd @ Wm + Wm
    emit("draft4_bound_2_r_minus_sq_times_L_over_d2_sqrt_n",
         float(r_minus @ r_minus * L / (d * d * sqrt(n))), "O(1)")
    for eta in (0.005,):
        v = np.maximum(F - eta, 0)
        v[0] = 0
        gap_pair = abs(-(v @ (Kd @ Wm)) - v @ Wm)
        emit("draft4_pairing_3_error", float(gap_pair), float(np.linalg.norm(v) * np.linalg.norm(r_minus)),
             int(gap_pair <= np.linalg.norm(v) * np.linalg.norm(r_minus) + 1e-12))
    if len(S):
        quad = float(Wm @ r_minus)
        emit("draft4_chain_quadratic_form_nonneg", quad, 0, int(quad >= -1e-10))
        emit("draft4_chain_quadratic_form_le_norm_sq", quad, float(r_minus @ r_minus),
             int(quad <= r_minus @ r_minus + 1e-10))
        emit("draft4_entry_bound_on_W", float(-(Wm @ (Kd @ Wm))), float(sqrt(q) / n * Wm.sum() ** 2),
             int(-(Wm @ (Kd @ Wm)) <= sqrt(q) / n * Wm.sum() ** 2 + 1e-10))
        lam_dense = float(np.linalg.eigvalsh(Kd[np.ix_(S, S)])[0])
        emit("lanczos_lam_min_vs_dense", abs(result["lam_min"] - lam_dense),
             result["lanczos_resid"] + 1e-12)
        emit("dense_lam_min", lam_dense, -1, int(lam_dense >= -1 - 1e-10))
        emit("S_size_run_vs_dense", abs(result["S_size"] - len(S)), 0, int(result["S_size"] == len(S)))
        emit("W_l2_ratio_run_vs_dense",
             abs(result["W_l2_ratio"] - np.linalg.norm(Wm) / (d * n ** 0.25)), 1e-10)


def repository_cross_check(p, rows):
    """Tails from the repository's own orbit code (unscaled, direct FFT) against the run."""
    from iterate_majorants import averaged_targets
    from smoothing import kernel_action
    from theta import paley_sign

    sign = paley_sign(p)
    n = len(sign)
    T, a, b = tail_run.window(n)
    # The generator updates its accumulators in place, so take each sum as it is yielded.
    first, last = [(activation + state) / 2
                   for _, _, activation, state in averaged_targets(sign, 1 / T, (a, b))]
    raw = (last - first) / (b - a)
    projected = sqrt(n) * (raw + kernel_action(sign, raw) + raw.mean()) / 2
    result = tail_run.analyse("prime", p, p, 1, tail_run.prime_sign(p))
    rows.append({"kind": "prime", "q": p, "side": 1, "check": "repo_orbit_max_deficit_vs_run",
                 "value": abs(float((-projected[1:]).max()) - result["max_deficit"]), "bound": 1e-9,
                 "ok": int(abs(float((-projected[1:]).max()) - result["max_deficit"]) <= 1e-9)})
    for eta in tail_run.ETAS:
        tail = float(np.sum(np.maximum(-projected - eta, 0) ** 2) / sqrt(n))
        rows.append({"kind": "prime", "q": p, "side": 1, "check": f"repo_orbit_tail_{eta}_vs_run",
                     "value": abs(tail - result[f"tail_{eta}"]), "bound": 1e-9,
                     "ok": int(abs(tail - result[f"tail_{eta}"]) <= 1e-9)})
    rows.append({"kind": "prime", "q": p, "side": 1, "check": "repo_orbit_tail_0_vs_run",
                 "value": abs(float(np.sum(np.maximum(-projected, 0) ** 2) / sqrt(n)) - result["tail_0"]),
                 "bound": 1e-9,
                 "ok": int(abs(float(np.sum(np.maximum(-projected, 0) ** 2) / sqrt(n)) - result["tail_0"]) <= 1e-9)})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--repo-cross-check", nargs="*", type=int, default=[10009, 100049, 1000033])
    parser.add_argument("--primes", nargs="*", type=int, default=[13, 101, 1009, 1013, 4993, 5021])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[31, 59, 97])
    args = parser.parse_args()
    rows = []
    for p in args.primes:
        for side in (1, -1):
            checks("prime", p, p, side, rows)
            print(f"checked prime {p} side {side}", file=sys.stderr, flush=True)
    for r in args.square_roots:
        for side in (1, -1):
            checks("square", r * r, r, side, rows)
            print(f"checked square {r * r} side {side}", file=sys.stderr, flush=True)
    for p in args.repo_cross_check:
        repository_cross_check(p, rows)
        print(f"cross-checked prime {p} against the repository orbit code", file=sys.stderr, flush=True)
    with open(args.out, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["kind", "q", "side", "check", "value", "bound", "ok"],
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    failed = [row for row in rows if row["ok"] == 0]
    for row in failed:
        print("FAILED", row, file=sys.stderr)
    print(f"{len(rows)} checks, {len(failed)} flagged", file=sys.stderr)


if __name__ == "__main__":
    main()
