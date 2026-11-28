"""Round 196 audit: recomputation of samples of report B (rows E9 and E13).
Auditor's own code (audit core, own sign arrays, own LP parametrisation); floating diagnostics.

E9  (research/averaged-mark-35.md, eqs (2)-(4)): v^(0)=0, phi_t = sqrt(v^(t)^2+4w), v^(t+1)=K phi_t,
    mu_t = sum(phi_t)/(2n), M_T = mean_{t=1..T} mu_t, A_{s,t} = (phi_t + s v^(t))/2,
    X_{s,T} = M_T 1 + (1/T) sum_{t=1..T} P_s A_{s,t}, P_s = (I - J + s K)/2, z = X/M_T.
E13 (research/critical-shell-44.md): S_{s,T} = max s<mu, Y_T>, mu >= 0 in R1+V_s, sum mu = 1,
    sqrt(n) mu_0 = sqrt(W), Y_T = sqrt(n) v^(T); B_T, F_T as in the note.

  .venv/bin/python -B research/paley-196-audit-e9e13.py e9 ORDER [...]
  .venv/bin/python -B research/paley-196-audit-e9e13.py e13 ORDER [...] [--tau ...] [--depths ...]
  .venv/bin/python -B research/paley-196-audit-e9e13.py single389
"""

import argparse
import importlib.util
import json
from math import sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("audit_core", HERE / "paley-196-audit-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)

E9_TAUS = [0.25, 0.05, 0.01, 0.001]
E9_DEPTHS = [4, 16, 48, 64, 256, 1024, 4096]


def e9(order, taus=E9_TAUS, depths=E9_DEPTHS, single=()):
    s = core.sign_for(order)
    n = len(s)
    K = core.Kernel(s)
    for tau in taus:
        w = core.weights(n, tau)
        W = 1 + (n - 1) * tau / n
        v = np.zeros(n)
        sum_mu = 0.0
        acc_phi = np.zeros(n)
        acc_v = np.zeros(n)
        v0_hist = [0.0]
        for t in range(0, max(list(depths) + list(single)) + 1):
            phi = np.sqrt(v * v + 4 * w)
            mu = float(phi.sum()) / (2 * n)
            nxt = K(phi)
            if t >= 1:
                sum_mu += mu
                acc_phi += phi
                acc_v += v
            if t >= 1 and t in single:
                for sg in (1, -1):
                    A = (phi + sg * v) / 2
                    z = 1 + ((A - A.mean()) + sg * K(A)) / 2 / mu
                    print(json.dumps({"check": "e9_single", "order": order, "n": n, "tau": tau, "t": t,
                                      "sigma": sg, "mark": float(z[0])}), flush=True)
            if t >= 1 and t in depths:
                M = sum_mu / t
                row = {"check": "e9", "order": order, "n": n, "tau": tau, "T": t, "sqrtn_M_T": sqrt(n) * M,
                       "v0_T": float(v[0]), "B_nT": W + (1 - sqrt(tau / n)) ** 2 * (1 - 1 / n) / t}
                for sg, key in ((1, "plus"), (-1, "minus")):
                    A = (acc_phi + sg * acc_v) / (2 * t)
                    X = M + ((A - A.mean()) + sg * K(A)) / 2
                    row[f"X_{key}_0"] = float(X[0])
                    row[f"z_{key}_0"] = float(X[0]) / M
                    row[f"z_{key}_min"] = float(X.min()) / M
                print(json.dumps(row), flush=True)
            v = nxt
            v0_hist.append(float(v[0]))


def e13(order, taus, depths):
    s = core.sign_for(order)
    n = len(s)
    K = core.Kernel(s)
    half = n // 2
    k = np.arange(0, half + 1)
    lp = {}
    for sg in (1, -1):
        pos = np.array([j for j in range(1, half + 1) if s[j] == sg])
        mult = np.where(2 * pos == n, 1.0, 2.0)
        C = np.cos(2 * np.pi * np.outer(k, pos) / n) * mult      # row_k = 1 + C f
        lp[sg] = (pos, mult, C)
    max_mark = {sg: core.theta_lp(s, sg) / sqrt(n) for sg in (1, -1)}
    for tau in taus:
        W = 1 + (1 - 1 / n) * tau
        a = sqrt(W)
        w = core.weights(n, tau)
        v = np.zeros(n)
        F = B = 0.0
        for t in range(1, max(depths) + 1):
            phi = np.sqrt(v * v + 4 * w)
            F += 2 * (a - float(phi.sum()) / (2 * sqrt(n)))
            B += 2 - (sqrt(4 + v[0] ** 2) - sqrt(4 * tau / n + v[0] ** 2))
            v = K(phi)
            if t not in depths:
                continue
            Y = sqrt(n) * v
            Yhat = np.fft.fft(Y).real
            for sg in (-1, 1):
                pos, mult, C = lp[sg]
                row = {"check": "e13", "order": order, "n": n, "tau": tau, "T": t, "sigma": sg, "a": a,
                       "A_sigma_lp": max_mark[sg], "F_T": F, "aB_T": a * B}
                cost = sg * mult * Yhat[pos] / n                       # score = sum cost_j f_j (+ mean Y = 0)
                res = linprog(-cost, A_ub=-C, b_ub=np.ones(len(k)), A_eq=mult[None, :],
                              b_eq=[sqrt(n * W) - 1], bounds=(None, None), method="highs")
                row["status"] = int(res.status)
                if res.status == 0:
                    row["S"] = float(cost @ res.x + sg * Y.mean())
                    row["S_over_T"] = row["S"] / t
                row["slice_empty_by_mark"] = bool(max_mark[sg] < a)
                print(json.dumps(row), flush=True)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["e9", "e13", "single389"])
    ap.add_argument("orders", nargs="*")
    ap.add_argument("--tau", nargs="+", type=float, default=None)
    ap.add_argument("--depths", nargs="+", type=int, default=None)
    args = ap.parse_args()
    if args.mode == "single389":
        e9("389^2", taus=[0.05], depths=[48], single=(48,))
    elif args.mode == "e9":
        for o in args.orders:
            e9(o, taus=args.tau or E9_TAUS, depths=args.depths or E9_DEPTHS)
    else:
        for o in args.orders:
            e13(o, args.tau or [0.25, 0.05, 0.01, 0.001], set(args.depths or [7, 16, 64, 256]))
