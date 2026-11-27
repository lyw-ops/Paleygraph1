"""Round 219 proof lane: floating-point check of the Schur-square identity.

Companion of research/native-claude-zero-floor-negative-part-219.md, Section 5.
For a theta-optimal pair (u, v) of the two Fourier LPs, scaled to mean 1/sqrt(n):

    ||v||^2 = ( sqrt(n) - sum_{k != 0} u(k) (v*v)(k) ) / u(0),
    ||u||^2 = ( sqrt(n) - sum_{k != 0} v(k) (u*u)(k) ) / v(0),

with * the cyclic convolution on frequencies, and sum_a F(a)^2 <= theta for
every feasible F.  Double precision only; nothing here is a proof.

The Paley sign, the square-order sign and the LP are loaded from
research/paley-219-zero-floor-proof-checks.py (same directory).  Run from the
repository root with
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-schur.py --primes ... --squares ... --out ...
"""

import argparse
import csv
import importlib.util
import os
from math import sqrt

import numpy as np

_spec = importlib.util.spec_from_file_location(
    "checks", os.path.join(os.path.dirname(os.path.abspath(__file__)), "paley-219-zero-floor-proof-checks.py"))
checks = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(checks)


def autoconv(v):
    return np.fft.irfft(np.fft.rfft(v) ** 2, len(v))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--squares", type=int, nargs="*", default=[])
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    jobs = [("prime", p, checks.sign_prime(p)) for p in args.primes]
    jobs += [("square", r, checks.sign_square(r)) for r in args.squares]
    with open(args.out, "w", newline="") as out:
        writer = None
        for kind, q, s in jobs:
            n = len(s)
            rn = sqrt(n)
            Fp, Fm = checks.theta_lp(s, 1), checks.theta_lp(s, -1)
            u, v = np.fft.fft(Fp).real / rn, np.fft.fft(Fm).real / rn
            cu, cv = autoconv(u), autoconv(v)
            rhs_v = (rn - float(u[1:] @ cv[1:])) / u[0]
            rhs_u = (rn - float(v[1:] @ cu[1:])) / v[0]
            row = {
                "kind": kind, "q": q, "n": n,
                "theta_plus_over_sqrt_n": f"{Fp.sum() / rn:.10g}",
                "theta_minus_over_sqrt_n": f"{Fm.sum() / rn:.10g}",
                "product_over_n_minus_1": f"{Fp.sum() * Fm.sum() / n - 1:.3e}",
                "min_spectrum": f"{min(u.min(), v.min()):.3e}",
                "pairing_minus_1": f"{float(u @ v) - 1:.3e}",
                "norm_sq_v": f"{float(v @ v):.10g}", "identity_rhs_v": f"{rhs_v:.10g}",
                "norm_sq_u": f"{float(u @ u):.10g}", "identity_rhs_u": f"{rhs_u:.10g}",
                "residual": f"{max(abs(float(v @ v) - rhs_v), abs(float(u @ u) - rhs_u)):.3e}",
                "sum_F_minus_sq_over_theta_minus": f"{float(Fm @ Fm) / Fm.sum():.10g}",
                "sum_F_plus_sq_over_theta_plus": f"{float(Fp @ Fp) / Fp.sum():.10g}",
                "pair_norm_sq": f"{float(u @ u + v @ v) - 2:.10g}",
                "sqrt_2n": f"{sqrt(2 * n):.10g}",
            }
            if writer is None:
                writer = csv.DictWriter(out, fieldnames=list(row), lineterminator="\n")
                writer.writeheader()
            writer.writerow(row)
            out.flush()
            print(" ".join(f"{k}={val}" for k, val in row.items()), flush=True)


if __name__ == "__main__":
    main()
