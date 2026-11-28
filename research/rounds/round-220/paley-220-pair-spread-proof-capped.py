"""Round 220 proof lane: the theta linear programmes with a capped spectrum.

Companion of research/native-claude-optimal-pair-spread-220.md; loads the
field code of research/paley-220-pair-spread-proof-checks.py.
Double-precision linear programming (HiGHS); diagnostics only.

For a sign sigma and a cap c the programme is
    theta_sigma(c) = max sum_a F(a)
    F(1) = 1, F even, support in {1} and {s = sigma},
    0 <= F^(k) <= c for every nontrivial character k.
Its optimiser u' = F^/sqrt(n) lies in the cone, has mean 1/sqrt(n) and
bulk squared norm at most c.  The product theta_+(c) theta_-(c) / n is the
number pi of Theorem A of the report for the pair of capped optimisers.

Run from the repository root with
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-capped.py ...
"""

import argparse
import importlib.util
import os
import sys
import time
from math import pi, sqrt

import numpy as np
from scipy.optimize import linprog

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("checks220", os.path.join(HERE, "paley-220-pair-spread-proof-checks.py"))
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)


def capped_lp(s, side, cap):
    n = len(s)
    js = np.array([j for j in range(1, n // 2 + 1) if s[j] == side])
    mult = np.where(2 * js == n, 1.0, 2.0)
    ks = np.arange(1, n // 2 + 1)
    cosm = np.cos((2 * pi / n) * (np.multiply.outer(ks, js) % n)) * mult[None, :]
    if cap is None:
        A, b = -cosm, np.ones(len(ks))
    else:
        A = np.vstack([-cosm, cosm])
        b = np.concatenate([np.ones(len(ks)), np.full(len(ks), cap - 1.0)])
    res = linprog(-mult, A_ub=A, b_ub=b, bounds=(None, None), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    F = np.zeros(n)
    F[0] = 1.0
    F[js] = res.x
    F[(-js) % n] = res.x
    return F


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--primes", type=int, nargs="*", default=[])
    ap.add_argument("--squares", type=int, nargs="*", default=[])
    ap.add_argument("--caps", type=float, nargs="+", default=[3, 4, 6, 8, 12, 16])
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    insts = [(f"prime_{p}", ck.sign_prime(p)) for p in args.primes]
    insts += [(f"square_{r}_forward", ck.sign_square(r)) for r in args.squares]
    box = [None]
    with open(args.out, "w", newline="") as out:
        for name, s in insts:
            n = len(s)
            T, a, b, d = ck.window(n)
            base = {}
            for cap in [None] + list(args.caps):
                t0 = time.time()
                row = {"instance": name, "n": n, "T": T, "cap": "none" if cap is None else ck.fmt(cap)}
                vals, pair = {}, {}
                for side, tag in ((1, "plus"), (-1, "minus")):
                    F = capped_lp(s, side, cap)
                    spec_ = np.fft.fft(F).real
                    vals[tag] = float(spec_[0])
                    pair[tag] = spec_ / sqrt(n)
                    row[f"theta_{tag}"] = ck.fmt(vals[tag])
                    row[f"theta_{tag}_over_sqrt_n"] = ck.fmt(vals[tag] / sqrt(n))
                    row[f"max_spectrum_{tag}"] = ck.fmt(float(spec_[1:].max()))
                    row[f"min_spectrum_{tag}"] = ck.fmt(float(spec_[1:].min()))
                    row[f"row_norm_sq_minus_1_{tag}"] = ck.fmt(float(np.sum(F[1:] ** 2)))
                if cap is None:
                    base = dict(vals)
                pi_ = vals["plus"] * vals["minus"] / n
                pn = float(np.sum((pair["plus"] - pair["minus"]) ** 2))
                row["plus_over_uncapped"] = ck.fmt(vals["plus"] / base["plus"])
                row["minus_over_uncapped"] = ck.fmt(vals["minus"] / base["minus"])
                row["pi_product_over_n"] = ck.fmt(pi_)
                row["one_minus_sqrt_pi"] = ck.fmt(1 - sqrt(pi_))
                row["pair_norm_sq"] = ck.fmt(pn)
                row["pair_value_norm_plus_16T_gap"] = ck.fmt(pn + 16 * T * (1 - sqrt(min(pi_, 1.0))))
                row["n_to_minus_one_sixth"] = ck.fmt(n ** (-1 / 6))
                row["seconds"] = f"{time.time() - t0:.1f}"
                ck.emit(box, out, row)
    return 0


if __name__ == "__main__":
    sys.exit(main())
