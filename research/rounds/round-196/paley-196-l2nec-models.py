"""Round 196 (call l2-criterion-necessity): counter-models and comparison models for part (i).

Floating diagnostics of the smoothed spectra for even sign arrays that are NOT Paley arrays.
One JSON line per (model, tau) (kind "stationary") and, with --depths, per (model, tau, T).

Models (s(0) = 0 always; "flip:" in front of any model replaces s by -s):
  cliques:h     Z/h^2.   s = +1 on the subgroup hZ minus 0, -1 elsewhere.
                theta_+ = theta_- = h = sqrt(n) exactly (report, Proposition 1).
  balanced:h    Z/4h^2.  s = +1 on odd j, +1 on multiples of 4h (j != 0), -1 on the other even j.
                theta_+ = theta_- = 2h = sqrt(n) exactly (Proposition 2); #{s=+1} = n/2 + h - 1.
  twocopies:r   Z/2n1, n1 = (r^2-1)/2.  s(2j) = Paley sign of F_{r^2} at j, s(odd) = -1.
                theta_+ = r - 1, theta_- = r + 1 (Proposition 3).
  lex:r         Z/n1 x Z/2 (not cyclic).  s(x, y) = Paley sign of F_{r^2} at x for x != 0, s(0, 1) = -1.
                theta_+ = r - 1, theta_- = r + 1 (Proposition 3).
  random:n:seed Z/n, n even.  Uniformly random even sign array with exactly n/2 - 1 plus signs
                (the Paley count); theta not known, only the bracket from A_+(0).
  planted:h:m:seed  Z/(h m), h m even.  The random array of random:(h m):seed with s set to +1 on the
                subgroup mZ minus 0 (order h): a planted subgroup clique of order h = c sqrt(n),
                c = sqrt(h/m).  theta_+ >= h; theta not known, only the bracket from A_+(0).

  .venv/bin/python -B research/paley-196-l2nec-models.py MODEL [...] [--tau ...] [--depths ...] [--lp]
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
ROOT = HERE.parent
spec = importlib.util.spec_from_file_location("l2nec_core", HERE / "paley-196-l2nec-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


class LexKernel:
    """K on Z/n1 x Z/2 for s(x, y) = s1(x) (x != 0), s(0, 1) = -1.  A frequency vector is stored as
    [x(., +), x(., -)] (characters of Z/2), the mark is index 0 = (0, +)."""

    def __init__(self, sign1):
        self.n1 = len(sign1)
        self.n = 2 * self.n1
        self.h0 = np.asarray(sign1[: self.n1 // 2 + 1], dtype=np.float64)
        self.h1 = self.h0.copy()
        self.h1[0] = -1.0

    def _apply(self, half, x):
        return sf.irfft(half * sf.rfft(x, workers=core.WORKERS), self.n1, workers=core.WORKERS)

    def __call__(self, x):
        xp, xm = x[: self.n1], x[self.n1:]
        a = self._apply(self.h0, (xp + xm) / 2.0)
        b = self._apply(self.h1, (xp - xm) / 2.0)
        return np.concatenate([a + b, a - b])


def build(model):
    """Returns (kernel, info, cyclic sign array or None)."""
    flip = model.startswith("flip:")
    name = model[5:] if flip else model
    parts = name.split(":")
    kind = parts[0]
    info = {"model": model, "kind_model": kind, "flip": flip}
    sign = None
    if kind == "cliques":
        h = int(parts[1])
        n = h * h
        sign = -np.ones(n, dtype=np.int8)
        sign[::h] = 1
        sign[0] = 0
        info.update({"h": h, "n": n, "theta_plus_exact": h, "theta_minus_exact": h})
    elif kind == "balanced":
        h = int(parts[1])
        n = 4 * h * h
        sign = -np.ones(n, dtype=np.int8)
        sign[1::2] = 1
        sign[:: 4 * h] = 1
        sign[0] = 0
        info.update({"h": h, "n": n, "theta_plus_exact": 2 * h, "theta_minus_exact": 2 * h})
    elif kind in ("twocopies", "lex"):
        r = int(parts[1])
        s1 = core.sign_for(f"{r}^2")
        n1 = len(s1)
        info.update({"r": r, "n1": n1, "n": 2 * n1, "theta_plus_exact": r - 1, "theta_minus_exact": r + 1})
        if kind == "twocopies":
            sign = -np.ones(2 * n1, dtype=np.int8)
            sign[::2] = s1
        else:
            if flip:
                raise ValueError("use the unflipped lex model and read the other sign")
            return LexKernel(s1), info, None
    elif kind in ("random", "planted"):
        if kind == "random":
            n, seed = int(parts[1]), int(parts[2])
        else:
            h, m, seed = int(parts[1]), int(parts[2]), int(parts[3])
            n = h * m
            info.update({"h": h, "m": m, "c": sqrt(h / m)})
        assert n % 2 == 0
        rng = np.random.default_rng(seed)
        pairs = n // 2 - 1                      # {j, -j}, 1 <= j < n/2
        plus_target = n // 2 - 1                # Paley count of +1
        mid = -1 if pairs % 2 == 0 else 1       # s(n/2), chosen so that the rest is an even count
        plus_pairs = (plus_target - (1 if mid == 1 else 0)) // 2
        half = -np.ones(pairs, dtype=np.int8)
        half[rng.choice(pairs, size=plus_pairs, replace=False)] = 1
        sign = np.zeros(n, dtype=np.int8)
        sign[1: n // 2] = half
        sign[n // 2] = mid
        sign[n // 2 + 1:] = half[::-1]
        if kind == "planted":
            sign[::m] = 1
            sign[0] = 0
        info.update({"n": n, "seed": seed})
    else:
        raise ValueError(model)
    if flip:
        sign = -sign
        info["theta_plus_exact"], info["theta_minus_exact"] = info.get("theta_minus_exact"), info.get("theta_plus_exact")
    j = np.arange(len(sign))
    assert np.array_equal(sign, sign[(-j) % len(sign)]) and sign[0] == 0
    info["count_plus"] = int((sign == 1).sum())
    info["count_minus"] = int((sign == -1).sum())
    lam = sf.rfft(sign.astype(float)).real
    info["lambda_0"] = float(lam[0])
    info["max_abs_lambda_over_sqrt_n"] = float(np.max(np.abs(lam[1:])) / sqrt(len(sign)))
    return core.Kernel(sign), info, sign


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("models", nargs="+")
    ap.add_argument("--tau", nargs="+", type=float, default=[0.2, 0.05, 0.01, 0.002])
    ap.add_argument("--depths", nargs="*", type=int, default=[])
    ap.add_argument("--lp", action="store_true", help="floating LP value of theta_+/- (cyclic, n <= 3000)")
    ap.add_argument("--solver", choices=["picard", "anderson"], default="anderson")
    args = ap.parse_args()
    for model in args.models:
        K, info, sign = build(model)
        n = K.n
        if args.lp and sign is not None and n <= 3000:
            sys.path.insert(0, str(ROOT))
            from theta import optimize
            info["theta_plus_lp"] = float(optimize(sign, 1)[1][0])
            info["theta_minus_lp"] = float(optimize(sign, -1)[1][0])
        for tau in args.tau:
            t0 = time.time()
            v, res, steps = core.stationary(K, tau, anderson=6 if args.solver == "anderson" else 0)
            row = dict(info)
            row.update({"kind": "stationary", "tau": tau, "residual_l2": res, "steps": steps})
            summary = core.stationary_summary(K, v, tau)
            row.update(summary)
            W = summary["W"]
            row["sum_f_plus_sq"] = summary["norm_A_plus"] ** 2 / W
            row["sum_f_minus_sq"] = summary["norm_A_minus"] ** 2 / W
            row["sqrt_n"] = sqrt(n)
            row["seconds"] = round(time.time() - t0, 2)
            print(json.dumps(row), flush=True)
            if args.depths:
                plus, minus = core.spectra(v, tau)
                for r in core.averaged_rows(K, tau, args.depths, plus, minus):
                    out = {"model": model, "n": n, "kind": "averaged", "H_v": summary["H_v"]}
                    out.update(r)
                    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    sys.exit(main())
