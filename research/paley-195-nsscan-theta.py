"""Round 195 (ns-regime-scan): certified smoothing brackets of theta_+ and theta_- with saved witnesses.

For each order q = p^k (q = 1 mod 4) and each tau:

  1. sign s(j) = chi(1 - g^(2j)) from construction A' (paley-195-nsscan-field.py);
  2. the complementary smoothing fixed point v = K Phi_tau(v) of smoothing.py
     (shared tool, called unchanged: smoothing.smoothing);
  3. the two candidate rows of smoothing.certify_spectrum, rebuilt here with the same
     formula (spectrum (total +- v)/2, irfft, divide by row[0], round at scale 10^12 on
     the support {s = +-1}, zero elsewhere, mirror) and SAVED as integer half rows;
  4. an interval DFT (python-flint acb.dft, 128 bits) of each integer row: with
     m = max(0, -floor(min_{k>=1} lower Re A(k))) the row (a + m e_0)/(10^12 + m) is
     feasible for the theta LP of that side, so theta_side >= (sum a + m)/(10^12 + m)
     (and >= 1 from the delta row).  Upper bounds by theta_+ theta_- = n;
  5. the shared tool's own certificate smoothing.certify (96 bits, same rows) is run as
     well and recorded; the reported bound is the larger of the two lower bounds
     (both are valid; they normally coincide).

Validity of every bound depends only on the saved integer row, the sign array and the
interval DFT, not on the floating iteration.  `paley-195-nsscan-verify.py` re-checks a
witness file without re-solving.

Usage (repository root):
  .venv/bin/python -B research/paley-195-nsscan-theta.py 53^3 --tau 1e-4 --max-steps 200000
Output: CSV rows on stdout; witness files research/paley-195-nsscan-witness-<order>-tau<tau>.npz
"""

import argparse
import csv
import hashlib
import importlib.util
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import smoothing as S  # noqa: E402

_spec = importlib.util.spec_from_file_location("nsscanfield", ROOT / "research" / "paley-195-nsscan-field.py")
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)

SCALE = 10**12


def frac(x):
    return f"{x.numerator}/{x.denominator}"


def candidate_half_row(sign, side, mass):
    """Exactly the half row of smoothing.certify_spectrum (scale 10^12)."""
    n = len(sign)
    row = np.fft.irfft(mass[:n // 2 + 1], n)
    half = [SCALE] + [
        round(SCALE * float(row[j] / row[0])) if sign[j] == side else 0
        for j in range(1, n // 2 + 1)
    ]
    return np.array(half, dtype=np.int64)


def full_from_half(half, n):
    half = [int(v) for v in half]
    assert n % 2 == 0 and len(half) == n // 2 + 1
    return half + half[-2:0:-1]


def certify_half(sign, side, half, prec=128):
    """Return (lower bound Fraction, repair m, min lower endpoint as float) for a half row."""
    from flint import acb, ctx

    n = len(sign)
    full = full_from_half(half, n)
    assert full[0] == SCALE
    for j in range(1, n // 2 + 1):
        if full[j] != 0:
            assert sign[j] == side, "row leaves the support"
    ctx.prec = prec
    spectrum = acb.dft([acb(v) for v in full])
    min_lower = min(spectrum[k].real.lower() for k in range(1, n // 2 + 1))
    m = max(0, -int(min_lower.floor().unique_fmpz()))
    total = sum(full)
    value = Fraction(total + m, SCALE + m)
    return max(Fraction(1), value), m, float(min_lower)


def witness_path(order, tau):
    tag = order.replace("^", "_")
    return ROOT / "research" / f"paley-195-nsscan-witness-{tag}-tau{tau:g}.npz"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("orders", nargs="+")
    ap.add_argument("--tau", nargs="+", type=float, default=[1e-4])
    ap.add_argument("--max-steps", type=int, default=200000)
    ap.add_argument("--tolerance", type=float, default=1e-10)
    ap.add_argument("--no-shared-certify", action="store_true",
                    help="skip the second (96-bit) certificate by smoothing.certify")
    ap.add_argument("--header", action="store_true")
    args = ap.parse_args()

    w = csv.writer(sys.stdout, lineterminator="\n")
    if args.header:
        w.writerow(["order", "q", "p", "k", "n", "tau", "steps", "residual", "final_marker",
                    "plus_lower", "plus_upper", "minus_lower", "minus_upper",
                    "plus_repair", "minus_repair", "plus_min_lower_dft", "minus_min_lower_dft",
                    "shared_plus_lower", "shared_minus_lower",
                    "plus_lower_dec", "plus_upper_dec", "minus_lower_dec", "minus_upper_dec",
                    "sign_sha256", "witness_file", "witness_sha256",
                    "seconds_sign", "seconds_iterate", "seconds_certify"])
        sys.stdout.flush()
    for order in args.orders:
        p, k = F.parse_order(order)
        q = p ** k
        t0 = time.time()
        sign = F.sign_array(order)
        sha = F.sign_sha256(sign)
        n = len(sign)
        t_sign = time.time() - t0
        for tau in args.tau:
            t1 = time.time()
            vector, metrics = S.smoothing(sign, tau, args.tolerance, args.max_steps)
            t_iter = time.time() - t1
            t2 = time.time()
            weights = np.full(n, 4 * tau / n)
            weights[0] = 4
            total = np.sqrt(vector ** 2 + weights)
            plus_half = candidate_half_row(sign, 1, (total + vector) / 2)
            minus_half = candidate_half_row(sign, -1, (total - vector) / 2)
            lo_p, m_p, ml_p = certify_half(sign, 1, plus_half)
            lo_m, m_m, ml_m = certify_half(sign, -1, minus_half)
            sh_p = sh_m = ""
            if not args.no_shared_certify:
                sp, _, sm, _ = S.certify(sign, vector, tau)
                sh_p, sh_m = frac(sp), frac(sm)
                lo_p, lo_m = max(lo_p, sp), max(lo_m, sm)
            t_cert = time.time() - t2
            path = witness_path(order, tau)
            np.savez_compressed(path, plus_half=plus_half, minus_half=minus_half,
                                scale=np.int64(SCALE), n=np.int64(n), p=np.int64(p), k=np.int64(k),
                                tau=np.float64(tau), sign_sha256=np.array(sha),
                                plus_lower=np.array(frac(lo_p)), minus_lower=np.array(frac(lo_m)))
            wsha = hashlib.sha256(path.read_bytes()).hexdigest()
            up_p, up_m = Fraction(n) / lo_m, Fraction(n) / lo_p
            w.writerow([order, q, p, k, n, tau, metrics[-1], metrics[-2], metrics[-4],
                        frac(lo_p), frac(up_p), frac(lo_m), frac(up_m),
                        m_p, m_m, ml_p, ml_m, sh_p, sh_m,
                        float(lo_p), float(up_p), float(lo_m), float(up_m),
                        sha, path.name, wsha,
                        round(t_sign, 2), round(t_iter, 1), round(t_cert, 1)])
            sys.stdout.flush()


if __name__ == "__main__":
    main()
