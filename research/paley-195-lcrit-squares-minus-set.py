"""Round 195 l-criteria-field-test: where the minus side of the capped / stationary row
sits at squares q = r^2.  Floating diagnostics.

For each r, Z = {k != 0 : lambda_k = -r} (exact saturation to 1e-6, lambda = FFT of the sign),
and P = {k != 0 : lambda_k = +r}.  Reports |Z|, |P|, the scaled stationary row
Y = sqrt(n) v (smoothing.py fixed point, weights 4 tau/n, 4) on Z and off Z, the capped
fixed point U (t, M) min and argmin membership in Z, and A_- mass on Z.
Usage: .venv/bin/python -B research/paley-195-lcrit-squares-minus-set.py r [r ...] [--tau 0.05] [--M 10]
"""
import argparse, importlib.util, json, sys
from math import sqrt
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from smoothing import smoothing
spec = importlib.util.spec_from_file_location("f", ROOT / "research/paley-194-nsuniv-field.py")
f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
cap = importlib.util.spec_from_file_location("c", ROOT / "research/paley-195-lcrit-compute.py")
c = importlib.util.module_from_spec(cap); cap.loader.exec_module(c)

ap = argparse.ArgumentParser(); ap.add_argument("r", nargs="+", type=int)
ap.add_argument("--tau", type=float, default=0.05); ap.add_argument("--M", type=float, default=10.0)
ap.add_argument("--k", type=int, default=2)
ap.add_argument("--square-archive", action="store_true", help="use square_control.square_field_sign (k=2)")
a = ap.parse_args()
for r in a.r:
    if a.square_archive and a.k == 2:
        from square_control import square_field_sign
        s = square_field_sign(r)
    else:
        s, _ = f.sign_a(r, a.k)
    n = len(s); q = r ** a.k; rt = sqrt(q)
    lam = np.fft.fft(s.astype(float)).real
    Z = np.flatnonzero(np.abs(lam + rt) < 1e-6); Z = Z[Z != 0]
    P = np.flatnonzero(np.abs(lam - rt) < 1e-6); P = P[P != 0]
    v, met = smoothing(s.astype(np.int8), a.tau, 1e-10, 20000)
    Y = sqrt(n) * v
    w = np.full(n, a.tau / n); w[0] = 1; g = np.arcsinh(v / (2 * np.sqrt(w)))
    Am = np.sqrt(w) * np.exp(-g)
    U, *_ = c.capped_fixed_point(s.astype(np.int8), a.tau, a.M)
    off = np.setdiff1d(np.arange(1, n), np.r_[Z, P])
    rec = {"r": r, "k": a.k, "q": q, "n": n, "r_mod4": r % 4, "tau=t": a.tau, "M": a.M,
           "Z_size": int(len(Z)), "P_size": int(len(P)),
           "Y_mean_on_Z": float(Y[Z].mean()) if len(Z) else None,
           "Y_min_on_Z": float(Y[Z].min()) if len(Z) else None,
           "Y_mean_on_P": float(Y[P].mean()) if len(P) else None,
           "Y_min_off_ZP": float(Y[off].min()), "Y_max_off_ZP": float(Y[off].max()),
           "Y_min_bulk": float(Y[1:].min()),
           "U_min_bulk": float(U[1:].min()), "U_argmin_in_Z": bool(int(np.argmin(U[1:])) + 1 in set(Z.tolist())),
           "U_min_off_Z": float(U[np.setdiff1d(np.arange(1, n), Z)].min()),
           "U_mean_on_Z": float(U[Z].mean()) if len(Z) else None,
           "U_min_on_Z": float(U[Z].min()) if len(Z) else None,
           "U_mean_on_P": float(U[P].mean()) if len(P) else None,
           "n_U_below_minus_M_on_Z": int((U[Z] < -a.M).sum()) if len(Z) else 0,
           "n_U_below_minus_M_off_Z": int((U[np.setdiff1d(np.arange(1, n), Z)] < -a.M).sum()),
           "Aminus_sq_on_Z": float((Am[Z] ** 2).sum()), "Aminus_sq_total": float((Am ** 2).sum()),
           "lambda_min_off_Z_over_sqrtq": float(lam[np.setdiff1d(np.arange(1, n), Z)].min() / rt)}
    print(json.dumps(rec), flush=True)
