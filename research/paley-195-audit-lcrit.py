"""Round 195 audit of the call l-criteria-field-test: independent recomputation of a sample.

Own code path throughout (floating point, numpy):
  * sign arrays: primes by my own Euler-criterion construction (paley-195-audit-primes.py);
    prime powers by my own field F_p[y]/(h) with my own random primitive modulus
    (paley-195-audit-nsscan.py: my_modulus, power_table), s(j) = chi(1 - y^(2j)).
    These differ from the call's arrays by a unit multiplier of Z/n, which leaves every
    quantity below unchanged; agreement is therefore also a check of that invariance.
  * E1: stationary point v = K Phi(v), Phi(x)_i = sqrt(x_i^2 + 4 w_i), w_0 = 1,
    w_i = tau/n, iterated here directly (not via smoothing.smoothing);
    A_- = (Phi(v) - v)/2, A_+ = (Phi(v) + v)/2 (research/signed-drift.md); ||.||_2.
  * drift: z_0 = 0, z_{t+1} = (z_t + K Phi(z_t))/2, d_sigma(T) = sigma <z_T, A_sigma>/T
    (same note), own loop (not signed_drift.drift_rows).
  * E15: U = K Phi_t(C_M(U)), t_0 = n, t_i = t; a = Phi_t(C_M(U)); eps = -1:
    z = a + U, T_i = (-U_i - A)_+ (i != 0), A = sqrt(M^2 + 4t),
    c_- = max_i ( -(K T)_i - (z_i)_+ )_+ ; eps = +1 analogously
    (research/projected-cap-completion-108.md).
  * the set Z = {k != 0 : lambda_k = -sqrt q} of the sign spectrum (squares).

Usage: .venv/bin/python -B research/paley-195-audit-lcrit.py ORDER[:quick] ...  > out.jsonl
       ORDER is p or p^k; ":quick" skips the drift and the small caps.
"""

import importlib.util
import json
import sys
import time
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), ROOT / "research" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


AP = load("paley-195-audit-primes")
AN = load("paley-195-audit-nsscan")


def my_sign(p, k):
    if k == 1:
        return AP.my_prime_sign(p)[0], "own prime construction"
    q = p ** k
    n = (q - 1) // 2
    h, _ = AN.my_modulus(p, k, [])
    digits = AN.power_table(p, k, h).astype(np.int64)
    weights = np.array([p ** i for i in range(k)], dtype=np.int64)
    codes = digits @ weights
    log = np.full(q, -1, dtype=np.int64)
    log[codes] = np.arange(q - 1)
    sq = digits[0:q - 1:2]
    d = (-sq) % p
    d[:, 0] = (1 - sq[:, 0]) % p
    dc = d @ weights
    s = np.zeros(n, dtype=np.int8)
    s[1:] = np.where(log[dc[1:]] % 2 == 0, 1, -1)
    return s, f"own field, modulus {h}"


def K(sign_half, x):
    n = len(x)
    return np.fft.irfft(sign_half * np.fft.rfft(x), n)


def stationary(sh, n, tau, tol=1e-10, max_steps=20000):
    w4 = np.full(n, 4 * tau / n)
    w4[0] = 4.0
    v = np.zeros(n)
    for step in range(max_steps):
        new = K(sh, np.sqrt(v * v + w4))
        res = np.linalg.norm(new - v)
        if step >= 3 and res <= tol:
            break
        v = new
    phi = np.sqrt(v * v + w4)
    return v, (phi + v) / 2, (phi - v) / 2, res


def drift(sh, n, tau, a_plus, a_minus, depths):
    w4 = np.full(n, 4 * tau / n)
    w4[0] = 4.0
    z = np.zeros(n)
    out = {}
    for t in range(1, max(depths) + 1):
        z = (z + K(sh, np.sqrt(z * z + w4))) / 2
        if t in depths:
            out[t] = [float(np.dot(z, a_plus) / t), float(-np.dot(z, a_minus) / t)]
    return out


def capped(sh, n, q, t, M, tol=1e-11, max_steps=400000):
    ft = np.full(n, 4.0 * t)
    ft[0] = 4.0 * n
    U = np.zeros(n)
    for step in range(max_steps):
        new = K(sh, np.sqrt(ft + np.clip(U, -M, M) ** 2))
        dn = np.linalg.norm(new - U) / sqrt(n)
        U = new
        if step >= 3 and dn <= tol:
            break
    a = np.sqrt(ft + np.clip(U, -M, M) ** 2)
    A = sqrt(M * M + 4 * t)
    nu = 2 * sqrt(1 + t - t / n)
    res = {"t": t, "M": M, "steps": step + 1, "min_U_bulk": float(U[1:].min()), "max_U_bulk": float(U[1:].max()),
           "sd_U_bulk": float(U[1:].std()), "argmin_U": int(np.argmin(U[1:])) + 1}
    for eps, name in ((-1, "minus"), (1, "plus")):
        z = a - eps * U
        T = np.maximum(eps * U - A, 0.0)
        T[0] = 0.0
        KT = K(sh, T)
        c = float(max(np.max(eps * KT - np.maximum(z, 0.0)), 0.0))
        ell = max(eps * KT[0], 0.0) / sqrt(n)
        d = z[0] / sqrt(n)
        res[name] = {"c": c, "support_T": int((T > 0).sum()), "d": float(d), "ell": float(ell),
                     "bound2": float((nu + c) / (d - ell))}
    return res


def main():
    for arg in sys.argv[1:]:
        quick = arg.endswith(":quick")
        text = arg.split(":")[0]
        p, k = (int(x) for x in text.split("^")) if "^" in text else (int(text), 1)
        q = p ** k
        n = (q - 1) // 2
        t0 = time.time()
        sign, src = my_sign(p, k)
        sh = sign[:n // 2 + 1].astype(float)
        rec = {"order": text, "q": q, "n": n, "sign_source": src}
        lam = np.fft.rfft(sign.astype(float)).real
        if k % 2 == 0:
            r = p ** (k // 2)
            lam_full = np.fft.fft(sign.astype(float)).real
            rec["r_mod_4"] = r % 4
            rec["Z_size_lambda_eq_minus_sqrt_q"] = int(np.sum(np.abs(lam_full[1:] + r) < 1e-6))
            rec["count_lambda_eq_plus_sqrt_q"] = int(np.sum(np.abs(lam_full[1:] - r) < 1e-6))
            rec["theta_minus_over_sqrt_n"] = (r + 1) / 2 / sqrt(n)
        rec["max_abs_lambda_over_sqrt_q"] = float(np.max(np.abs(lam[1:])) / sqrt(q))
        rec["E1"] = {}
        taus = [0.05] if quick else [0.2, 0.05, 0.01]
        for tau in taus:
            v, ap, am, res = stationary(sh, n, tau)
            e = {"norm_minus": float(np.linalg.norm(am)), "norm_plus": float(np.linalg.norm(ap)), "residual": float(res)}
            if tau == 0.05 and not quick:
                e["drift_T_[d_plus,d_minus]"] = drift(sh, n, tau, ap, am, {32, 128, 512})
            rec["E1"][str(tau)] = e
        caps = [(0.01, 10.0)] if quick else [(0.05, 10.0), (0.01, 10.0), (0.05, 6.0), (0.05, 4.0)]
        rec["E15"] = [capped(sh, n, q, t, M) for t, M in caps]
        rec["seconds"] = round(time.time() - t0, 1)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
