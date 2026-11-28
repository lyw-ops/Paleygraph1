"""Round 220 proof lane: positive-floor fixed points along the floor.

Companion of research/native-claude-optimal-pair-spread-220.md; loads the
field and orbit code of research/paley-220-pair-spread-proof-checks.py.
Double-precision diagnostics only.

For each instance and each floor tau = n^(-e) the positive-floor orbit
(root weight 1, bulk weight tau/n) is run for a fixed number of steps.  The
last iterate z gives the cone pair u' = A_+/sqrt(W), v' = A_-/sqrt(W) of mean
1/sqrt(n) with pi = u'(0) v'(0) = 1/W.  Reported: the residual, |z|^2, the
value |u'-v'|^2 + 16 T (1 - sqrt(pi)) that Theorem A of the report compares
with the zero-floor energy at b = 4T, and that energy.

Run from the repository root with
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-profile.py ...
"""

import argparse
import importlib.util
import os
import sys
import time
from math import sqrt

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("checks220", os.path.join(HERE, "paley-220-pair-spread-proof-checks.py"))
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--primes", type=int, nargs="*", default=[])
    ap.add_argument("--squares", type=int, nargs="*", default=[])
    ap.add_argument("--exponents", type=float, nargs="+", default=[0.0, 1 / 12, 1 / 6, 1 / 4, 1 / 3, 1 / 2])
    ap.add_argument("--steps", type=int, default=60000)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    insts = [(f"prime_{p}", ck.sign_prime(p)) for p in args.primes]
    insts += [(f"square_{r}_reverse", -ck.sign_square(r)) for r in args.squares]
    box = [None]
    with open(args.out, "w", newline="") as out:
        for name, s in insts:
            n = len(s)
            K = ck.multiplier(s)
            T, a, b, d = ck.window(n)
            zb = None
            for t, z, phi in ck.orbit(K, n, b, 0.0):
                zb = z
            e0 = float(np.sum(zb * zb))
            for e in args.exponents:
                t0 = time.time()
                tau = n ** (-e)
                W = 1 + tau * (1 - 1 / n)
                z, phi = ck.long_fixed(K, n, args.steps, tau)
                resid = float(np.linalg.norm((z + K(phi)) / 2 - z))
                u = (phi + z) / (2 * sqrt(W))
                v = (phi - z) / (2 * sqrt(W))
                pi_ = float(u[0] * v[0])
                pn = float(np.sum((u - v) ** 2))
                ck.emit(box, out, {
                    "instance": name, "n": n, "T": T, "b": b, "floor_exponent": ck.fmt(e), "tau": ck.fmt(tau),
                    "steps": args.steps, "residual": ck.fmt(resid),
                    "fixed_point_norm_sq": ck.fmt(float(np.sum(z * z))),
                    "pair_norm_sq": ck.fmt(pn),
                    "pi": ck.fmt(pi_), "one_minus_sqrt_pi": ck.fmt(1 - sqrt(pi_)),
                    "u_min": ck.fmt(float(u.min())), "v_min": ck.fmt(float(v.min())),
                    "pair_value_norm_plus_16T_gap": ck.fmt(pn + 16 * T * (1 - sqrt(pi_))),
                    "four_times_pair_value": ck.fmt(4 * (pn + 16 * T * (1 - sqrt(pi_)))),
                    "zero_floor_energy_at_b": ck.fmt(e0),
                    "root_ratio_v_over_sqrt_W": ck.fmt(float(v[0])),
                    "max_abs_y_bulk": ck.fmt(float(np.abs(z[1:]).max() * sqrt(n))),
                    "seconds": f"{time.time() - t0:.1f}",
                })
    return 0


if __name__ == "__main__":
    sys.exit(main())
