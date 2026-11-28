"""Round 196 (call l2-criterion-necessity): the fixed-depth parity quantity and the marked coordinate.

Floating diagnostics.  One JSON line per (order, tau, T) for the averaged iteration
z_0 = 0, z_{t+1} = (z_t + K Phi(z_t))/2 of research/signed-drift.md:

  Hbar_T = (1/T) sum_{t<T} H(z_t), split into its marked part (1/T) sum arsinh(z_{t,0}/2) and its
  bulk part (1/T) sum_t (tau/n) sum_{i != 0} arsinh(sqrt(n) z_{t,i} / (2 sqrt(tau)));
  the marked coordinate z_{T,0}; max_{t <= T} |z_{t,0}|;
and one line per (order, tau) with the Picard marks v^{(t)}_0, t <= 8 (research/iteration-parity.md).
With --drift the stationary point is solved too and d_+(T), d_-(T), H(v) are added.

  .venv/bin/python -B research/paley-196-l2nec-parity.py ORDER [...] [--tau ...] [--depths ...] [--drift]
"""

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("l2nec_core", HERE / "paley-196-l2nec-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("orders", nargs="+")
    ap.add_argument("--tau", nargs="+", type=float, default=[0.05, 0.01])
    ap.add_argument("--depths", nargs="+", type=int, default=[2, 8, 32, 128, 512])
    ap.add_argument("--drift", action="store_true")
    ap.add_argument("--solver", choices=["picard", "anderson"], default="picard")
    args = ap.parse_args()
    for order in args.orders:
        info = core.order_info(order)
        K = core.Kernel(core.sign_for(order))
        for tau in args.tau:
            t0 = time.time()
            plus = minus = None
            extra = {}
            if args.drift:
                v, res, steps = core.stationary(K, tau, anderson=6 if args.solver == "anderson" else 0)
                plus, minus = core.spectra(v, tau)
                summary = core.stationary_summary(K, v, tau)
                extra = {"H_v": summary["H_v"], "v0_stationary": summary["v0"],
                         "norm_A_plus": summary["norm_A_plus"], "norm_A_minus": summary["norm_A_minus"],
                         "stationary_residual_l2": res}
            marks = core.picard_marks(K, tau, 8)
            head = dict(info)
            head.update({"kind": "picard_marks", "tau": tau, "v_t_0_t1_to_8": marks})
            print(json.dumps(head), flush=True)
            for row in core.averaged_rows(K, tau, args.depths, plus, minus):
                out = dict(info)
                out["kind"] = "averaged"
                out.update(row)
                out.update(extra)
                print(json.dumps(out), flush=True)
            print(json.dumps({"kind": "timing", "order": order, "tau": tau,
                              "seconds": round(time.time() - t0, 2)}), flush=True)


if __name__ == "__main__":
    sys.exit(main())
