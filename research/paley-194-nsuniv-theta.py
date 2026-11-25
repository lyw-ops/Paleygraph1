"""Round 194 (ns-universality-certified): certified theta_+/theta_- over F_{p^k}.

For each order q = p^k (q = 1 mod 4) this builds the Paley sign s(j) = chi(1 - g^(2j))
on Q = <g^2> (construction A of paley-194-nsuniv-field.py), then

  --method lp      solves the dense circulant LP with theta.optimize (HiGHS, floating),
                   and certifies a rational lower bound on each side twice:
                     (i)  theta.certify with theta.cosine_intervals (rational cosine
                          enclosures, the theta.py --certify path);
                     (ii) an independent interval-DFT certificate (python-flint acb.dft)
                          of the same rounded integer row, implemented here.
  --method smooth  runs the complementary smoothing fixed point of smoothing.py at
                   the listed tau values and certifies both candidate rows with the
                   interval DFT (ii).  This is the bracket tool for orders where the
                   dense LP is too slow.

Upper bounds come from theta_+ theta_- = n (vertex-transitive, Lovasz):
theta_+ <= n / (certified lower bound of theta_-), and symmetrically.

Output: one CSV row per (order, method, tau) to stdout; exact fractions are written
as num/den strings.  Every certified bound is valid independently of the floating
LP/iteration that produced the candidate row.

Usage (repository root):
  .venv/bin/python -B research/paley-194-nsuniv-theta.py --method lp 7^2 13^2 3^6 5^3
  .venv/bin/python -B research/paley-194-nsuniv-theta.py --method smooth --tau 1e-3 29^3
"""

import argparse
import csv
import importlib.util
import sys
import time
from fractions import Fraction
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import theta as T  # noqa: E402
import smoothing as S  # noqa: E402

_spec = importlib.util.spec_from_file_location("nsfield", ROOT / "research" / "paley-194-nsuniv-field.py")
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)


def frac(x):
    return f"{x.numerator}/{x.denominator}"


def rounded_row(sign, edge_sign, row, scale):
    """Symmetric integer row: scale at 0, round(scale*row) on the allowed support."""
    n = len(sign)
    half = [scale]
    for j in range(1, n // 2 + 1):
        if sign[j] == edge_sign:
            mass = row[j] if j == n - j else (row[j] + row[n - j]) / 2
            half.append(round(scale * float(mass)))
        else:
            half.append(0)
    full = half + half[-2:0:-1] if n % 2 == 0 else half + half[:0:-1]
    assert len(full) == n
    return full


def certify_dft(sign, edge_sign, row, scale=10**12, prec=128):
    """Lower bound on theta for f supported on {0} u {s = edge_sign}, by interval DFT.

    The integer vector a (a_0 = scale, symmetric, zero off the support) has real DFT
    A(k) = sum_j a_j cos(2 pi jk/n).  With m = max(0, -min_{k>=1} lower(A(k))) rounded
    up, (a + m e_0)/(scale + m) is feasible: value 1 at 0, support respected,
    every Fourier coefficient >= 0 (k = 0 included: A(0) = sum a >= ... checked).
    Its objective is (sum a + m)/(scale + m)."""
    from flint import acb, ctx

    ctx.prec = prec
    a = rounded_row(sign, edge_sign, row, scale)
    n = len(a)
    for j in range(1, n):
        assert a[j] == a[n - j]
        if a[j] != 0:
            assert sign[j] == edge_sign
    spectrum = acb.dft([acb(v) for v in a])
    lows = [spectrum[k].real.lower() for k in range(1, n // 2 + 1)]
    min_lower = min(lows)
    m = max(0, -int(min_lower.floor().unique_fmpz()))
    total = sum(a) + m
    if total < scale + m:  # objective below the delta row; delta at 0 is feasible
        return Fraction(1)
    return max(Fraction(1), Fraction(total, scale + m))


def certify_rational(sign, edge_sign, row, n, cosines, scale):
    return T.certify(sign, edge_sign, row, cosines, scale)


def build_sign(order):
    p, k = F.parse_order(order)
    if k == 1:
        return p, k, T.paley_sign(p)
    s, _ = F.sign_a(p, k)
    return p, k, s


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orders", nargs="+", help="p^k (or a prime p)")
    ap.add_argument("--method", choices=["lp", "smooth"], default="lp")
    ap.add_argument("--tau", nargs="+", type=float, default=[1e-3])
    ap.add_argument("--max-steps", type=int, default=20000)
    ap.add_argument("--tolerance", type=float, default=1e-10)
    ap.add_argument("--no-rational", action="store_true", help="skip the theta.certify path in lp mode")
    ap.add_argument("--lp-method", default="highs", help="scipy linprog method for the dense LP")
    args = ap.parse_args()

    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["order", "q", "p", "k", "n", "method", "tau", "float_plus", "float_minus",
                "plus_lower", "plus_upper", "minus_lower", "minus_upper",
                "plus_lower_rational_path", "minus_lower_rational_path",
                "plus_lower_dec", "plus_upper_dec", "seconds", "residual"])
    for order in args.orders:
        t0 = time.time()
        p, k, sign = build_sign(order)
        q = p ** k
        n = len(sign)
        if args.method == "lp":
            T_lp = T.optimize.__globals__["linprog"]
            if args.lp_method != "highs":
                # same LP as theta.optimize, only the HiGHS variant changes
                def lp(*a, **kw):
                    kw["method"] = args.lp_method
                    return T_lp(*a, **kw)
                T.optimize.__globals__["linprog"] = lp
            plus_row, plus_f = T.optimize(sign, 1)
            minus_row, minus_f = T.optimize(sign, -1)
            T.optimize.__globals__["linprog"] = T_lp
            lo_p = certify_dft(sign, 1, plus_row)
            lo_m = certify_dft(sign, -1, minus_row)
            rp = rm = ""
            if not args.no_rational:
                scale = 10**10
                cos = T.cosine_intervals(n, scale)
                rp_f = T.certify(sign, 1, plus_row, cos, scale)
                rm_f = T.certify(sign, -1, minus_row, cos, scale)
                rp, rm = frac(rp_f), frac(rm_f)
                lo_p, lo_m = max(lo_p, rp_f), max(lo_m, rm_f)
            w.writerow([order, q, p, k, n, "lp", "", plus_f[0], minus_f[0],
                        frac(lo_p), frac(Fraction(n) / lo_m), frac(lo_m), frac(Fraction(n) / lo_p),
                        rp, rm, float(lo_p), float(Fraction(n) / lo_m), round(time.time() - t0, 1), ""])
            sys.stdout.flush()
        else:
            for tau in args.tau:
                t1 = time.time()
                vector, metrics = S.smoothing(sign, tau, args.tolerance, args.max_steps)
                lo_p, up_p, lo_m, up_m = S.certify(sign, vector, tau)
                # S.certify is the repository bracket tool; re-check its rows with certify_dft
                weights = np.full(n, 4 * tau / n)
                weights[0] = 4
                total = np.sqrt(vector ** 2 + weights)
                rows = []
                for side, spec in ((1, (total + vector) / 2), (-1, (total - vector) / 2)):
                    row = np.fft.irfft(spec[:n // 2 + 1], n)
                    rows.append(certify_dft(sign, side, row / row[0]))
                lo_p2, lo_m2 = rows
                lo_p, lo_m = max(lo_p, lo_p2), max(lo_m, lo_m2)
                w.writerow([order, q, p, k, n, "smooth", tau, "", "",
                            frac(lo_p), frac(Fraction(n) / lo_m), frac(lo_m), frac(Fraction(n) / lo_p),
                            "", "", float(lo_p), float(Fraction(n) / lo_m),
                            round(time.time() - t1, 1), metrics[-2]])
                sys.stdout.flush()


if __name__ == "__main__":
    main()
