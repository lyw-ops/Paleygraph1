"""Independent binary64 check of the R301 reduction (audit companion).

Written for the audit note round-301-reduction-audit.md. It does not import
research/paley-301-marked-window.py. The field symbols come from the audit
author's earlier control script; the orbit, readouts and identities are
recomputed here from the definitions in the R301 report.
"""
import argparse
import json
import sys
from math import ceil, log2, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "python"))
CONTROL = run_path(str(HERE / "round-296-square-order-control-check.py"))
prime_symbol, square_symbol, window = CONTROL["prime_symbol"], CONTROL["square_symbol"], CONTROL["window"]


def analyse(kind, base, history_cap):
    q = base if kind == "prime" else base * base
    n = (q - 1) // 2
    symbol = prime_symbol(base) if kind == "prime" else square_symbol(base)
    assert symbol[0] == 0 and np.all(np.abs(symbol[1:]) == 1)          # Kj=0, K^2=I-jj*
    assert np.array_equal(symbol[1:], symbol[:0:-1])                   # K real symmetric
    half = symbol[: n // 2 + 1]

    def K(v):
        return irfft(half * rfft(v), n=n)

    T = window(n)
    b = 4 * T
    e0 = np.zeros(n)
    e0[0] = 1
    k = K(e0)
    L = sqrt(q / n)
    out = {"kind": kind, "base": base, "q": q, "n": n, "T": T, "b": b,
           "entry_ratio": float(np.max(np.abs(k)) * sqrt(n) / L),
           "k_l1_over_sqrt_n": float(np.abs(k).sum() / sqrt(n))}

    x = np.zeros(n)
    E, mu, r, r_alt, mark, kin, phi0 = [], [], [], [], [], [], []
    keep = min(b, history_cap)
    phis = np.empty((keep, n)) if keep else None
    xs = np.empty((keep + 1, n)) if keep else None
    for t in range(b + 1):
        phi = np.abs(x)
        phi[0] = sqrt(4 + x[0] ** 2)
        E.append(float(x @ x))
        mu.append(float(phi.sum() / (2 * sqrt(n))))
        r.append(float(k @ x))
        r_alt.append(float(K(x)[0]))
        mark.append(float(x[0]))
        phi0.append(float(phi[0]))
        if t < keep:
            phis[t] = phi
        if t <= keep and keep:
            xs[t] = x
        if t == b:
            break
        new = (x + K(phi)) / 2
        kin.append(float((new - x) @ (new - x)))
        x = new
    E, mu, r, mark, phi0, kin = map(np.array, (E, mu, r, mark, phi0, kin))
    g = np.maximum(r - 2 * mu, 0)
    u = np.maximum(2 - r, 0)

    res = {
        "r_two_readouts": float(np.max(np.abs(r - np.array(r_alt)))),
        "r_recurrence": float(np.max(np.abs(r[1:] - (r[:-1] / 2 + phi0[:-1] / 2 - mu[:-1] / sqrt(n))))),
        "energy_identity": float(np.max(np.abs(E[1:] - E[:-1] - (2 - 2 * mu[:-1] ** 2 - kin)))),
        "u_recurrence_slack_min": float(np.min(u[:-1] / 2 + mu[:-1] / sqrt(n) - u[1:])),
        "mark_recurrence_slack_min": float(np.min(np.abs(mark[:-1]) / 2 + L * mu[:-1] - np.abs(mark[1:]))),
        "pointwise_slack_min": float(np.min(u[:b] + g[:b] - 2 * np.maximum(1 - mu[:b], 0))),
    }
    out["residuals"] = res
    sum_u, sum_g = float(u[:b].sum()), float(g[:b].sum())
    windows = [2 ** j for j in range(64) if 2 ** j < 2 * T] + [2 * T]
    cover = np.zeros(b, dtype=bool)
    for m in windows:
        cover[m:2 * m] = True
    assert cover[1:].all() and len(windows) == 1 + ceil(log2(2 * T))
    A = np.array([g[m:2 * m].sum() for m in range(1, 2 * T + 1)])
    positive = np.nonzero(g[:b] > 0)[0]
    out["chain"] = {
        "E_b": float(E[b]), "E_b_over_sqrt_T": float(E[b] / sqrt(T)),
        "two_sum_pos_1_minus_mu2": float(2 * np.maximum(1 - mu[:b] ** 2, 0).sum()),
        "sum_u": sum_u, "sum_u_bound": 4 + 2 * b / sqrt(n),
        "sum_g": sum_g, "dyadic_cover_sum": float(sum(A[m - 1] for m in windows)),
        "bound_with_actual_g": 8 + 4 * b / sqrt(n) + 2 * sum_g,
        "sum_mu": float(mu[:b].sum()), "sum_mu2": float((mu[:b] ** 2).sum()),
        "sum_abs_mark": float(np.abs(mark[:b]).sum()), "two_L_b": 2 * L * b,
        "max_mu": float(mu[:b].max()), "max_r": float(r[:b].max()), "max_abs_mark": float(np.abs(mark).max()),
    }
    out["windows"] = {
        "max_A": float(A.max()), "argmax_m": int(A.argmax() + 1), "A_2T": float(A[-1]),
        "positive_times": [int(positive.min()), int(positive.max()), int(len(positive))] if len(positive) else [],
        "positive_count_over_sqrt_T": float(len(positive) / sqrt(T)),
        "first_g": [float(v) for v in g[1:9]],
    }
    # How A_m sits between the energy increment and the kinetic sum (audit remark).
    over = 2 * np.maximum(mu[:b] ** 2 - 1, 0) + np.maximum(r[:b] - 2, 0)
    sandwich = []
    for m in sorted(set(windows + [int(A.argmax() + 1)])):
        hi = min(2 * m, b)
        sandwich.append({"m": m, "A_m": float(A[m - 1]), "E_incr": float(E[hi] - E[m]),
                         "kinetic": float(kin[m:hi].sum()), "overshoot": float(over[m:hi].sum()),
                         "deficit_2_minus_r": float(u[m:hi].sum())})
        assert A[m - 1] <= E[hi] - E[m] + kin[m:hi].sum() + over[m:hi].sum() + 1e-9
    out["sandwich"] = sandwich

    # Identity (1) and its error terms on every window that fits in the stored history.
    worst, rows = 0.0, []
    if keep:
        for m in range(1, 2 * T + 1):
            d = 2 * m - 1
            if d >= keep:
                break
            D = [t for t in range(m, 2 * m) if g[t] > 0]
            z = np.sign(xs[d])
            z[0] = xs[d][0] / phis[d][0]
            c = 4 / phis[d][0]
            beta = np.array([sum(2.0 ** (s - t) for t in D if t > s) for s in range(d)])
            H = beta @ phis[:d] if d else np.zeros(n)
            assert np.allclose(sum(xs[t] for t in D) if D else 0 * H, K(H), atol=1e-10)
            a = K(z) / sqrt(n)
            P = (1 - a[0]) * H[0]
            C = float(a[1:] @ H[1:])
            U = H.sum() / n + c * len(D) / sqrt(n)
            gap = [(phis[t].sum() - z @ xs[t] - c) / sqrt(n) for t in D]
            gap0 = [(phis[t][0] - z[0] * xs[t][0] - c) / sqrt(n) for t in D]
            assert all(v >= -1e-12 for v in gap + gap0)
            Lsum, L0 = float(sum(gap)), float(sum(gap0))
            worst = max(worst, abs(A[m - 1] - (P - C - U - Lsum)))
            assert U <= (2 * b + 2 * m) / sqrt(n) + 1e-12 and L0 <= (4 * L + 2) * b / sqrt(n) + 1e-12
            assert H[0] >= 2 * sum(1 - 2.0 ** -t for t in D) - 1e-12
            if D and len(D) == m:
                rows.append({"m": m, "a0": float(a[0]), "P": float(P), "C_D": C, "U_D": float(U),
                             "L_bulk": Lsum - L0, "L_mark": L0, "A_m": float(A[m - 1])})
    out["identity_1"] = {"windows_checked": int(min(2 * T, keep // 2)),
                         "max_abs_error": worst, "last_fully_active": rows[-1] if rows else None}
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, nargs="*", default=[])
    parser.add_argument("--square", type=int, nargs="*", default=[])
    parser.add_argument("--history-cap", type=int, default=160)
    args = parser.parse_args()
    for kind, bases in (("prime", args.prime), ("square", args.square)):
        for base in bases:
            cap = args.history_cap if (base if kind == "prime" else base * base) < 2_000_000 else 0
            print(json.dumps(analyse(kind, base, cap)), flush=True)


if __name__ == "__main__":
    main()
