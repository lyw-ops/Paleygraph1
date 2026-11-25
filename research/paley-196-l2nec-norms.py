"""Round 196 (call l2-criterion-necessity): ||A_+(tau)||_2 and ||A_-(tau)||_2 at the stationary point.

Floating diagnostics.  One JSON line per (order, tau).

  .venv/bin/python -B research/paley-196-l2nec-norms.py ORDER [ORDER ...] [--tau ...]
        [--solver picard|anderson] [--warm]

ORDER is 'p' or 'p^k' (sign array from research/paley-195-nsscan-field.py).  At squares r^2 the
row also carries function-side diagnostics of f_sigma = inverse transform of sqrt(n/W) A_sigma:
the mass on the subgroups B = F_r^x (order r-1) and N^2 (order (r+1)/2) of Q, and the signs on them.
"""

import argparse
import importlib.util
import json
import sys
import time
from math import sqrt
from pathlib import Path

import numpy as np
import scipy.fft as sf

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("l2nec_core", HERE / "paley-196-l2nec-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def square_diagnostics(sign, r, plus, minus, W):
    """Subgroup masses of the functions with spectra sqrt(n/W) A_sigma.  Q is cyclic of order
    n = (r^2-1)/2 with index j <-> g^(2j); its subgroup of order m is the set of multiples of n/m."""
    n = len(sign)
    out = {}
    step_B, step_N = (r + 1) // 2, r - 1
    idx_B = np.arange(0, n, step_B)
    idx_N = np.arange(0, n, step_N)
    out["sign_on_B_minus_identity"] = sorted(set(int(x) for x in sign[idx_B[1:]]))
    out["sign_on_N2_minus_identity"] = sorted(set(int(x) for x in sign[idx_N[1:]]))
    for name, spectrum in (("plus", plus), ("minus", minus)):
        # for an even real array the inverse transform equals the forward transform / n
        f = sf.rfft(sqrt(n / W) * spectrum).real / n
        full = np.empty(n)
        full[: n // 2 + 1] = f
        full[n // 2 + 1:] = f[1:(n + 1) // 2][::-1]
        out[f"f_{name}_at_identity"] = float(full[0])
        out[f"f_{name}_sum"] = float(full.sum())
        out[f"f_{name}_sum_sq"] = float(np.dot(full, full))
        out[f"f_{name}_mass_on_B"] = float(full[idx_B].sum())
        out[f"f_{name}_mass_on_N2"] = float(full[idx_N].sum())
        out[f"f_{name}_mean_on_B_minus_identity"] = float(full[idx_B[1:]].mean())
        out[f"f_{name}_mean_on_N2_minus_identity"] = float(full[idx_N[1:]].mean())
        wrong = full[sign == (-1 if name == "plus" else 1)]
        out[f"f_{name}_max_abs_off_support"] = float(np.max(np.abs(wrong))) if len(wrong) else 0.0
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("orders", nargs="+")
    ap.add_argument("--tau", nargs="+", type=float, default=[0.2, 0.05, 0.01, 0.002])
    ap.add_argument("--solver", choices=["picard", "anderson"], default="picard")
    ap.add_argument("--warm", action="store_true", help="start each tau at the previous solution")
    ap.add_argument("--max-steps", type=int, default=400000)
    args = ap.parse_args()
    for order in args.orders:
        info = core.order_info(order)
        t0 = time.time()
        sign = core.sign_for(order)
        info["seconds_sign"] = round(time.time() - t0, 2)
        n = len(sign)
        lam = sf.rfft(sign.astype(float)).real
        info["max_abs_lambda_over_sqrt_q"] = float(np.max(np.abs(lam[1:])) / sqrt(info["q"]))
        K = core.Kernel(sign)
        prev = None
        for tau in args.tau:
            t1 = time.time()
            v, res, steps = core.stationary(K, tau, max_steps=args.max_steps,
                                            start=prev if args.warm else None,
                                            anderson=6 if args.solver == "anderson" else 0)
            row = dict(info)
            row.update({"tau": tau, "solver": args.solver, "warm": bool(args.warm and prev is not None),
                        "residual_l2": res, "steps": steps})
            row.update(core.stationary_summary(K, v, tau))
            if info["k"] == 2:
                plus, minus = core.spectra(v, tau)
                row.update(square_diagnostics(sign, info["p"], plus, minus, row["W"]))
            row["seconds"] = round(time.time() - t1, 2)
            print(json.dumps(row), flush=True)
            prev = v


if __name__ == "__main__":
    sys.exit(main())
