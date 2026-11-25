"""Round 196 audit: recomputation of samples of report A's Paley-array numerics
(norm ladder, parity / marked coordinates, square control).  Auditor's own code (audit core);
floating diagnostics only.

  .venv/bin/python -B research/paley-196-audit-paley.py norms ORDER [ORDER ...] [--tau ...]
  .venv/bin/python -B research/paley-196-audit-paley.py parity ORDER [...] [--tau ...]
One JSON line per (order, tau).
"""

import argparse
import importlib.util
import json
import time
from math import sqrt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("audit_core", HERE / "paley-196-audit-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)

DEPTHS = {2, 8, 32, 128, 512}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["norms", "parity"])
    ap.add_argument("orders", nargs="+")
    ap.add_argument("--tau", nargs="+", type=float, default=[0.05])
    ap.add_argument("--solver", choices=["picard", "newton"], default="picard")
    ap.add_argument("--workers", type=int, default=4)
    args = ap.parse_args()
    core.WORKERS = args.workers
    for order in args.orders:
        t0 = time.time()
        s = core.sign_for(order)
        n = len(s)
        K = core.Kernel(s)
        base = {"order": order, "n": n, "sign_seconds": round(time.time() - t0, 1),
                "count_plus": int((s == 1).sum())}
        for tau in args.tau:
            t0 = time.time()
            row = dict(base, mode=args.mode, tau=tau)
            if args.mode == "norms":
                if args.solver == "newton":
                    v, res, steps = core.solve_newton(K, tau)
                else:
                    v, res, steps = core.solve_picard(K, tau)
                row.update(core.summary(K, v, tau))
                row.update(residual=res, steps=steps, solver=args.solver)
            else:
                av = core.averaged(K, tau, DEPTHS)
                marks = core.picard_marks(K, tau, 8)
                row.update(
                    sqrt_n_z_T_0={T: sqrt(n) * av[T]["z_T_0"] for T in sorted(av)},
                    z_T_0={T: av[T]["z_T_0"] for T in sorted(av)},
                    Hbar_T={T: av[T]["Hbar_T"] for T in sorted(av)},
                    sqrt_n_Hbar_512=sqrt(n) * av[512]["Hbar_T"],
                    sqrt_n_Hbar_512_bulk=sqrt(n) * av[512]["Hbar_T_bulk"],
                    picard_marks_t1_to_8=marks,
                    sqrt_n_max_picard=sqrt(n) * max(abs(m) for m in marks))
            row["seconds"] = round(time.time() - t0, 1)
            print(json.dumps(row), flush=True)


if __name__ == "__main__":
    main()
