"""Round 218: the Walsh five-cell comparison as a control for the tail scaling.

The comparison reflection K of the signed-sector obstruction draft lives on
n = 2 m^2 coordinates (u, v, j), m = 2^k.  The orbit from the marked root is
constant on five cells, so it is run on the 5x5 reduced operator.  For m up
to `--full-max` the full K is also applied matrix-free (fast Walsh-Hadamard
transform plus an 8-cell correction) to check K^2 = I - J, the reduced
operator, the reduced orbit, and to run Lanczos on K_{S,S}.

Same window and same reported quantities as paley-218-tail-scaling-run.py;
"q" is replaced by 2n+1 in the support ratio.  Floating point only.
"""

import argparse
import csv
import importlib.util
from math import log, sqrt
from pathlib import Path
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("tail_run", HERE / "paley-218-tail-scaling-run.py")
tail_run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tail_run)
ETAS, window, lanczos_min = tail_run.ETAS, tail_run.window, tail_run.lanczos_min

FIELDS = [
    "kind", "m_side", "n", "q_equiv", "T", "a", "b", "d", "g", "m",
    "row_small_block", "max_deficit", "tail_0",
    *[f"tail_{e}" for e in ETAS], *[f"count_{e}" for e in ETAS],
    "ytau_l2", "B", "S_cells", "S_size", "S_frac", "support_ratio",
    "W_l2_ratio", "W_l1_ratio", "y0_l2", "y0_mean_abs",
    "y0_neg_max_over_d", "y0_pos_max_over_d",
    "rq_W", "rminus_ratio", "eq2_ratio",
    "lam_min_cells", "gap_cells", "gap_cells_logT",
    "lam_min_full", "gap_full", "lanczos_iters", "lanczos_resid",
    "xc_max", *[f"xc_tail_{e}" for e in ETAS], "rho_l2_ratio", "rho_linf",
    "res_UE", "res_terminal", "res_sector", "res_K2_reduced",
    "res_K2_full", "res_reduced_vs_full", "res_orbit_vs_full", "max_entry_sqrt_n", "seconds",
]


def reduced_model(m):
    """Counts and the 5x5 reflection in the normalized cell basis.

    Cells: root r_0, A_0 minus root, A_1, exterior c=+1, exterior c=-1
    (exterior cells merged over the two sheets).
    """
    n = 2 * m * m
    counts = np.array([1, m - 1, m, (n - 2 * m) // 2, (n - 2 * m) // 2], dtype=float)
    cells = np.sqrt(counts)
    in_a0 = np.array([1, 1, 0, 0, 0.0])
    in_a1 = np.array([0, 0, 1, 0, 0.0])
    root = np.array([1, 0, 0, 0, 0.0])
    alpha = m / n
    const = cells / sqrt(n)
    v = (in_a0 - alpha) * cells / sqrt(m * (1 - alpha))
    u = (root - in_a0 / m) * cells / sqrt(1 - 1 / m)
    w = np.array([0, 0, 0, 1, -1.0]) * cells / sqrt(n - 2 * m)
    v1 = (in_a1 - m / (n - m) * (1 - in_a0)) * cells
    v1 /= np.linalg.norm(v1)
    basis = np.column_stack((const, v, u, w, v1))
    assert np.max(np.abs(basis.T @ basis - np.eye(5))) < 1e-12
    kernel = -np.outer(v, v) + np.outer(u, w) + np.outer(w, u) + np.outer(v1, v1)
    return counts, kernel, np.outer(const, const)


class FullWalsh:
    """Matrix-free comparison reflection on all n = 2 m^2 coordinates."""

    MERGE = np.array([0, 1, 3, 4, 2, 2, 3, 4])  # 8 sheet cells -> 5 orbit cells

    def __init__(self, m):
        self.m, self.n = m, 2 * m * m
        n = self.n
        index = np.arange(n)
        x, y, sheet = index % m, (index // m) % m, index // (m * m)
        sign_c = 1 - 2 * (np.bitwise_count(x & y).astype(np.int64) & 1)
        axis = y == 0
        cell = np.where(axis & (x == 0), 0, np.where(axis, 1, np.where(sign_c > 0, 2, 3)))
        self.label = (cell + 4 * sheet).astype(np.int64)
        self.count8 = np.bincount(self.label, minlength=8).astype(float)
        self.label5 = self.MERGE[self.label]
        root8 = np.sqrt(self.count8)
        in_axis = np.array([1, 1, 0, 0, 1, 1, 0, 0.0])
        in_sheet = [np.array([1, 1, 1, 1, 0, 0, 0, 0.0]), np.array([0, 0, 0, 0, 1, 1, 1, 1.0])]
        is_root = np.array([1, 0, 0, 0, 1, 0, 0, 0.0])
        ext_sign = np.array([0, 0, 1, -1, 0, 0, 1, -1.0])
        alpha = m / n
        const = root8 / sqrt(n)
        v = (in_axis * in_sheet[0] - alpha) * root8 / sqrt(m * (1 - alpha))
        us = [(is_root - in_axis / m) * in_sheet[j] * root8 / sqrt(1 - 1 / m) for j in (0, 1)]
        ws = [ext_sign * root8 / sqrt(n - 2 * m), ext_sign * (in_sheet[0] - in_sheet[1]) * root8 / sqrt(n - 2 * m)]
        used = np.column_stack((const, v, *us, *ws))
        assert np.max(np.abs(used.T @ used - np.eye(6))) < 1e-12
        hc = np.column_stack([self.project(self.walsh(self.lift(e))) for e in np.eye(8)])
        correction = -hc + np.eye(8) - used @ used.T - np.outer(v, v)
        for u, w in zip(us, ws):
            correction += np.outer(u, w) + np.outer(w, u)
        self.correction = correction

    def walsh(self, f):
        m, n = self.m, self.n
        work = np.array(f, dtype=float)
        h = 1
        while h < n:
            block = work.reshape(-1, 2, h)
            low, high = block[:, 0, :].copy(), block[:, 1, :]
            block[:, 0, :] += high
            np.subtract(low, high, out=block[:, 1, :])
            h *= 2
        # exponent u.v' + v.u' + j j': swap the two m-axes of the transform
        return work.reshape(2, m, m).transpose(0, 2, 1).reshape(n) / sqrt(n)

    def project(self, f):
        return np.bincount(self.label, weights=f, minlength=8) / np.sqrt(self.count8)

    def lift(self, c):
        return (c / np.sqrt(self.count8))[self.label]

    def __call__(self, f):
        return self.walsh(f) + self.lift(self.correction @ self.project(f))


def analyse(m, full_max, orbit_full_max, lanczos_kmax):
    start = time.time()
    n = 2 * m * m
    T, a, b = window(n)
    d, tau, root = b - a, 1 / T, sqrt(n)
    counts, kernel, projection = reduced_model(m)
    cells = np.sqrt(counts)
    out = {"kind": "walsh", "m_side": m, "n": n, "q_equiv": 2 * n + 1,
           "T": T, "a": a, "b": b, "d": d}
    out["res_K2_reduced"] = float(np.max(np.abs(kernel @ kernel - np.eye(5) + projection)))

    # Coefficients in the normalized cell basis, scaled by sqrt(n).  The
    # per-coordinate value on cell k is coefficient / sqrt(count_k).
    bulk = np.arange(5) != 0

    def activation(y, floor):
        psi = np.sqrt(y * y + 4 * floor * counts)
        psi[0] = sqrt(y[0] ** 2 + 4 * n)
        return psi

    def mean_coeff(c):  # coefficients of J c
        return projection @ c

    def orbit(floor):
        y = np.zeros(5)
        occupation = np.zeros(5)
        saved = {}
        for t in range(b):
            psi = activation(y, floor)
            if t == a:
                saved = {"y_a": y.copy(), "psi_a": psi.copy()}
            if t >= a:
                occupation += (psi + y) / 2
            y = (y + kernel @ psi) / 2
        return y, occupation, saved

    y, occupation, saved = orbit(tau)
    y_a, psi_a = saved["y_a"], saved["psi_a"]
    psi_b = activation(y, tau)
    out["ytau_l2"] = float(np.linalg.norm(y[bulk]) / root)
    raw = occupation / d
    R = (raw + kernel @ raw + mean_coeff(raw)) / 2
    A_a = (psi_a + y_a) / 2
    U = (occupation - A_a + (psi_b + y) / 2) / d
    E = (kernel @ (y - y_a) + psi_b - psi_a) / (2 * d)
    F_coeff = E - U
    out["res_UE"] = float(np.max(np.abs(R + F_coeff) / np.maximum(1, np.abs(R))))
    inner = occupation - A_a
    r_b = kernel @ y - psi_b + mean_coeff(psi_b)
    r_a = kernel @ y_a - psi_a + mean_coeff(psi_a)
    terminal = ((psi_b - y) / 2 - psi_a - inner
                - (mean_coeff(psi_b) - mean_coeff(psi_a)) / 2 + (r_b - r_a) / 2) / d
    out["res_terminal"] = float(np.max(np.abs(F_coeff - terminal) / np.maximum(1, np.abs(R))))
    F = F_coeff / cells  # per-coordinate values
    out["g"] = float(np.dot(cells, R) / n)
    out["m"] = float(R[0] / root)
    out["row_small_block"] = float(-F[1])
    out["max_deficit"] = float(F[bulk].max())
    out["tail_0"] = float(np.dot(counts, np.maximum(F, 0) ** 2) / root)
    for eta in ETAS:
        hinge = np.maximum(F - eta, 0)
        out[f"tail_{eta}"] = float(np.dot(counts, hinge ** 2) / root)
        out[f"count_{eta}"] = int(counts[hinge > 0].sum())

    y0c, _, saved0 = orbit(0)
    psi0 = activation(y0c, 0)
    delta = (kernel @ psi0 - y0c) / 2
    residual = 0.0
    for s in (-1, 1):
        A_s = (psi0 + s * y0c) / 2
        lhs = kernel @ A_s - s * A_s
        rhs = delta - s * (kernel @ delta) - s * mean_coeff(psi0) / 2
        residual = max(residual, float(np.max(np.abs(lhs - rhs))))
    out["res_sector"] = residual
    y0 = y0c / cells
    L = log(2 + T)
    B = sqrt(T) / L ** 2
    out["B"] = B
    out["y0_l2"] = float(sqrt(np.dot(counts[bulk], y0[bulk] ** 2)) / root)
    out["y0_mean_abs"] = float(np.dot(counts[bulk], np.abs(y0[bulk])) / (n - 1))
    out["y0_neg_max_over_d"] = float(max(0.0, -y0[bulk].min()) / d)
    out["y0_pos_max_over_d"] = float(max(0.0, y0[bulk].max()) / d)

    x = np.where(bulk, np.maximum(-y0, 0), 0)
    xc = (x - np.abs(saved0["y_a"] / cells) - inner / cells) / d
    out["xc_max"] = float(xc[bulk].max())
    for eta in ETAS:
        out[f"xc_tail_{eta}"] = float(np.dot(counts[bulk], np.maximum(xc[bulk] - eta, 0) ** 2) / root)
    rho = (F - xc)[bulk]
    out["rho_l2_ratio"] = float(sqrt(np.dot(counts[bulk], rho ** 2)) / n ** 0.25)
    out["rho_linf"] = float(np.max(np.abs(rho)))

    W = np.where(bulk, np.maximum(-y0 - B, 0), 0)  # per-coordinate
    in_S = W > 0
    size = float(counts[in_S].sum())
    w_norm = sqrt(np.dot(counts, W ** 2))
    out["S_cells"] = "".join(str(int(flag)) for flag in in_S)
    out["S_size"] = int(size)
    out["S_frac"] = size / n
    out["support_ratio"] = size * sqrt(2 * n + 1) / n
    out["W_l2_ratio"] = w_norm / (d * n ** 0.25)
    out["W_l1_ratio"] = float(np.dot(counts, W) / (d * root))
    for key in ("rq_W", "rminus_ratio", "eq2_ratio", "lam_min_cells", "gap_cells",
                "gap_cells_logT", "lam_min_full", "gap_full", "lanczos_iters",
                "lanczos_resid", "res_K2_full", "res_reduced_vs_full",
                "res_orbit_vs_full", "max_entry_sqrt_n"):
        out[key] = ""
    if size:
        w_coeff = W * cells
        kw = kernel @ w_coeff
        out["rq_W"] = float(w_coeff @ kw) / w_norm ** 2
        r_minus = float(np.linalg.norm(kw + w_coeff))
        out["rminus_ratio"] = r_minus / (d * n ** 0.25)
        out["eq2_ratio"] = r_minus ** 2 * L / (d ** 2 * root)
        # Cell-constant vectors supported on S are invariant under K_{S,S}:
        # this is the exact minimum over that subspace, an upper bound overall.
        lam_cells = float(np.linalg.eigvalsh(kernel[np.ix_(in_S, in_S)])[0])
        out["lam_min_cells"] = lam_cells
        out["gap_cells"] = 1 + lam_cells
        out["gap_cells_logT"] = (1 + lam_cells) * L

    if m <= full_max:
        full = FullWalsh(m)
        rng = np.random.default_rng(m)
        probe = rng.standard_normal(n)
        out["res_K2_full"] = float(np.max(np.abs(full(full(probe)) - (probe - probe.mean()))))
        modes = [(full.label5 == k) / cells[k] for k in range(5)]
        images = [full(mode) for mode in modes]
        reduced = np.array([[modes[i] @ images[j] for j in range(5)] for i in range(5)])
        leak = max(float(np.max(np.abs(images[j] - sum(reduced[i, j] * modes[i] for i in range(5)))))
                   for j in range(5))
        out["res_reduced_vs_full"] = max(float(np.max(np.abs(reduced - kernel))), leak)
        if m <= 32:
            dense = np.column_stack([full(e) for e in np.eye(n)])
            assert np.max(np.abs(dense - dense.T)) < 1e-12
            assert np.max(np.abs(dense.sum(axis=0))) < 1e-12
            out["max_entry_sqrt_n"] = float(np.max(np.abs(dense)) * root)
        if m <= orbit_full_max:
            # Full orbit at the positive floor, compared with the reduced one.
            weight = np.full(n, 4 * tau)
            weight[0] = 4 * n
            state = np.zeros(n)
            for _ in range(b):
                state = (state + full(np.sqrt(state * state + weight))) / 2
            out["res_orbit_vs_full"] = float(np.max(np.abs(state - (y / cells)[full.label5])))
        if size:
            S = np.flatnonzero(in_S[full.label5])
            embed = np.zeros(n)

            def compressed(vec):
                embed[S] = vec
                return full(embed)[S]

            rq, resid, iters, _, _ = lanczos_min(compressed, len(S), m, min(lanczos_kmax, len(S)))
            out["lam_min_full"] = rq
            out["gap_full"] = 1 + rq
            out["lanczos_iters"] = iters
            out["lanczos_resid"] = resid
    out["seconds"] = round(time.time() - start, 1)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--log2-m", nargs="+", type=int, default=list(range(4, 19)))
    parser.add_argument("--full-max", type=int, default=512)
    parser.add_argument("--orbit-full-max", type=int, default=128)
    parser.add_argument("--lanczos-kmax", type=int, default=300)
    args = parser.parse_args()
    with open(args.out, "w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        for exponent in args.log2_m:
            row = analyse(2 ** exponent, args.full_max, args.orbit_full_max, args.lanczos_kmax)
            writer.writerow(row)
            handle.flush()
            print(f"saved walsh m=2^{exponent} in {row['seconds']}s", file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
