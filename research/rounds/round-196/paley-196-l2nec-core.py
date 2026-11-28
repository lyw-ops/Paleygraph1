"""Round 196 (call l2-criterion-necessity): shared numerical core.

Floating-point diagnostics only (numpy float64, scipy.fft).  Nothing here certifies anything.

Objects (research/signed-drift.md, first section; smoothing.py):
  weights w_0 = 1, w_i = tau/n (i != 0), W = sum w_i;
  K = real circulant multiplier by the even sign array s (s(0) = 0), K x = irfft(s * rfft(x));
  Phi(x)_i = sqrt(x_i^2 + 4 w_i);  stationary point v = K Phi(v);
  A_+ = (Phi(v) + v)/2, A_- = (Phi(v) - v)/2;
  averaged iteration z_0 = 0, z_{t+1} = (z_t + K Phi(z_t))/2;
  gamma_i(x) = arsinh(x_i / (2 sqrt(w_i))), H(x) = sum_i w_i gamma_i(x), Hbar_T = (1/T) sum_{t<T} H(z_t);
  d_sigma(T) = sigma <z_T, A_sigma> / T.

Sign arrays: research/paley-195-nsscan-field.py (construction A', unmodified, loaded by path), for
primes ("p"), prime powers ("p^k") and squares ("r^2").  At a prime the array equals theta.paley_sign
(same generator of the squares: the least primitive root g and -g have the same square).

Library module; self-check:
  .venv/bin/python -B research/paley-196-l2nec-core.py
"""

import importlib.util
import os
import sys
from math import sqrt
from pathlib import Path

import numpy as np
import scipy.fft as sf

ROOT = Path(__file__).resolve().parents[1]
WORKERS = int(os.environ.get("L2NEC_WORKERS", "4"))


def load_by_path(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


_FIELD = None


def field():
    global _FIELD
    if _FIELD is None:
        _FIELD = load_by_path("nsscan195", "research/paley-195-nsscan-field.py")
    return _FIELD


# Moduli that the search of construction A' (first_primitive_modulus) returned in Round 195, with the
# SHA-256 of the resulting array, both read from research/paley-195-nsscan-field-checks-new.jsonl.
# The search alone takes 40 min at 5^9 and 9 min at 17^5.  Unless L2NEC_FULL_SEARCH=1, sign_for()
# skips the search at these orders: it runs the unmodified sign_a_fast with the recorded modulus
# and requires the array hash to equal the recorded one (so the array is the Round 195 array).
RECORDED_MODULI = {
    "5^9": ([2, 0, 0, 0, 0, 0, 0, 2, 4], "7e96ecd3edcd41cf577c769e4e8e3d23250a390216460e8c41ef11f86c95f2da"),
    "17^5": ([3, 0, 0, 0, 4], "958c541d368a904be124df948a54de7431e0fb68bf018d3654c5691c58612da0"),
    "113^3": ([3, 0, 3], "857625138c07ee18c6289b59855a2c1b46b3e7bc0026215597a3e589874dff8b"),
}


def sign_for(order):
    """int8 sign array of the Paley localization at a prime power given as 'p' or 'p^k'."""
    F = field()
    if order in RECORDED_MODULI and os.environ.get("L2NEC_FULL_SEARCH") != "1":
        modulus, digest = RECORDED_MODULI[order]
        p, k = F.parse_order(order)
        search = F.first_primitive_modulus
        F.first_primitive_modulus = lambda pp, kk: list(modulus)
        try:
            sign, info = F.sign_a_fast(p, k)
        finally:
            F.first_primitive_modulus = search
        assert F.sign_sha256(sign) == digest, f"{order}: array differs from the Round 195 array"
        return sign
    return F.sign_array(order)


def order_info(order):
    p, k = field().parse_order(order)
    q = p ** k
    return {"order": order, "p": p, "k": k, "q": q, "n": (q - 1) // 2}


def next_primes_1mod4(lower, count):
    """The `count` least primes p = 1 mod 4 with p > lower (trial division)."""
    out = []
    m = lower + 1
    while m % 4 != 1:
        m += 1
    isp = field().is_prime
    while len(out) < count:
        if isp(m):
            out.append(m)
        m += 4
    return out


class Kernel:
    """K x = irfft(s * rfft(x)) for an even sign array s (any even real multiplier works)."""

    def __init__(self, sign):
        self.n = len(sign)
        self.half = np.asarray(sign[: self.n // 2 + 1], dtype=np.float64)

    def __call__(self, x):
        return sf.irfft(self.half * sf.rfft(x, workers=WORKERS), self.n, workers=WORKERS)


def weights(n, tau):
    w = np.full(n, tau / n)
    w[0] = 1.0
    return w


def stationary(K, tau, tol=1e-10, max_steps=200000, start=None, anderson=0):
    """Solve v = K Phi(v).  Returns (v, residual_l2, steps), residual = ||K Phi(v) - v||_2 at the
    returned v (the convention of smoothing.smoothing).  anderson = m > 0 switches on Anderson
    mixing of depth m (a different path to the same fixed point; the acceptance test is the same
    residual).  start: optional warm start.
    """
    n = K.n
    w4 = 4.0 * weights(n, tau)
    v = np.zeros(n) if start is None else start.copy()
    hist_x, hist_f = [], []
    best = None
    for step in range(1, max_steps + 1):
        full = K(np.sqrt(v * v + w4))
        f = full - v
        res = float(np.linalg.norm(f))
        if best is None or res < best[1]:
            best = (v.copy() if anderson else None, res)
        if res <= tol:
            return v, res, step
        if not anderson:
            v = full
            continue
        hist_x.append(v.copy())
        hist_f.append(f.copy())
        if len(hist_x) > anderson + 1:
            hist_x.pop(0)
            hist_f.pop(0)
        m = len(hist_x) - 1
        if m == 0 or res > 50 * best[1]:
            # plain Picard step (also the safeguard after a bad mixed step)
            if res > 50 * best[1]:
                hist_x, hist_f = [], []
            v = full
            continue
        dF = np.stack([hist_f[i + 1] - hist_f[i] for i in range(m)], axis=1)
        dX = np.stack([hist_x[i + 1] - hist_x[i] for i in range(m)], axis=1)
        gram = dF.T @ dF
        rhs = dF.T @ f
        try:
            coef = np.linalg.solve(gram + 1e-14 * np.trace(gram) * np.eye(m), rhs)
        except np.linalg.LinAlgError:
            v = full
            continue
        v = full - (dX + dF) @ coef
    raise RuntimeError(f"no convergence: residual {res} after {max_steps} steps")


def spectra(v, tau):
    """A_+ and A_- at v, without cancellation at large |v_i|."""
    n = len(v)
    w = weights(n, tau)
    larger = (np.hypot(v, 2.0 * np.sqrt(w)) + np.abs(v)) / 2.0
    smaller = w / larger
    plus = np.where(v >= 0, larger, smaller)
    minus = np.where(v >= 0, smaller, larger)
    return plus, minus


def stationary_summary(K, v, tau):
    n = K.n
    w = weights(n, tau)
    W = float(w.sum())
    plus, minus = spectra(v, tau)
    c = sqrt(W / n)
    sector = max(float(np.max(np.abs(K(plus) - plus + c))), float(np.max(np.abs(K(minus) + minus - c))))
    gamma = np.arcsinh(v / (2.0 * np.sqrt(w)))
    return {
        "W": W,
        "v0": float(v[0]),
        "A_plus_0": float(plus[0]),
        "A_minus_0": float(minus[0]),
        "norm_A_plus": float(np.linalg.norm(plus)),
        "norm_A_minus": float(np.linalg.norm(minus)),
        "bulk_A_plus_sq": float(np.dot(plus[1:], plus[1:])),
        "bulk_A_minus_sq": float(np.dot(minus[1:], minus[1:])),
        "H_v": float(np.dot(w, gamma)),
        "H_v_marked": float(gamma[0]),
        "sector_identity_error": sector,
        "theta_plus_over_sqrt_n_bracket": [float(plus[0] / sqrt(W)), float(plus[0] * sqrt(W))],
    }


def averaged_rows(K, tau, depths, plus=None, minus=None):
    """Averaged iteration from 0.  One dict per depth T in `depths`:
    Hbar_T and its marked and bulk parts, the marked coordinate z_{T,0}, max over t <= T of |z_{t,0}|,
    ||z_T||_2^2/T, and (when the stationary spectra are given) d_+(T), d_-(T).
    """
    n = K.n
    w = weights(n, tau)
    roots = np.sqrt(w)
    z = np.zeros(n)
    sum_mark = sum_bulk = 0.0
    max_mark = 0.0
    out = []
    depth_set = set(depths)
    for depth in range(1, max(depths) + 1):
        gamma = np.arcsinh(z / (2.0 * roots))
        sum_mark += float(gamma[0])
        sum_bulk += float(np.dot(w[1:], gamma[1:]))
        z = (z + K(np.hypot(z, 2.0 * roots))) / 2.0
        max_mark = max(max_mark, abs(float(z[0])))
        if depth in depth_set:
            row = {
                "tau": tau, "T": depth,
                "Hbar_T": (sum_mark + sum_bulk) / depth,
                "Hbar_T_marked": sum_mark / depth,
                "Hbar_T_bulk": sum_bulk / depth,
                "z_T_0": float(z[0]),
                "max_abs_z_t_0_t_le_T": max_mark,
                "z_T_normsq_over_T": float(np.dot(z, z)) / depth,
            }
            if plus is not None:
                row["d_plus"] = float(np.dot(z, plus)) / depth
                row["d_minus"] = -float(np.dot(z, minus)) / depth
            out.append(row)
    return out


def picard_marks(K, tau, steps):
    """Marked coordinates v^{(t)}_0, t = 1..steps, of the undamped Picard iteration from 0
    (the iteration of research/iteration-parity.md)."""
    n = K.n
    w4 = 4.0 * weights(n, tau)
    v = np.zeros(n)
    marks = []
    for _ in range(steps):
        v = K(np.sqrt(v * v + w4))
        marks.append(float(v[0]))
    return marks


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    from smoothing import smoothing
    from theta import paley_sign

    s = sign_for("9413")
    assert np.array_equal(s, paley_sign(9413)), "prime array differs from theta.paley_sign"
    K = Kernel(s)
    for tau in (0.05, 0.002):
        ref, metrics = smoothing(s, tau, 1e-10, 200000)
        v1, r1, n1 = stationary(K, tau)
        v2, r2, n2 = stationary(K, tau, anderson=6)
        print(f"9413 tau={tau}: picard steps {n1} (archive {metrics[-1]}), anderson steps {n2}, "
              f"|v_picard - v_archive| {np.linalg.norm(v1 - ref):.2e}, |v_anderson - v_archive| {np.linalg.norm(v2 - ref):.2e}")
    print("self-check ok")
