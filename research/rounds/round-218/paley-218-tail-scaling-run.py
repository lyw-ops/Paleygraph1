"""Round 218: scaling of the delayed-window fixed-threshold negative tail.

Floating-point diagnostics for `cand:delayed-window-negative-tail` at Paley
orders q (prime p = 1 mod 4, or q = r^2 as a control).  Window: n = (q-1)/2,
T = ceil(n^(1/3)), tau = 1/T, a = isqrt(T), b = 4T, d = b - a.

Everything is computed in the scaled units y = sqrt(n) z, psi = sqrt(n) phi,
so bulk weights are 4 tau and the root weight is 4 n.  K is the cyclic
convolution on Z_n whose multiplier is the Paley sign.  Its first column is
obtained by a Bluestein chirp transform and K is then applied with a
zero-padded real FFT of a 5-smooth length N >= 2n, because the length-n FFT
is slow and memory hungry when n has a large prime factor.  Each order
checks the column against its definition at random frequencies and checks
K^2 = I - J on a random vector.

For `--side -1` the multiplier K is replaced by -K, which is the reverse
side of the same window.

Reported per order (CSV columns):
  tail_eta          n^(-1/2) sum_i (E_i - U_i - eta)_+^2, all i
  max_deficit       max over i != 0 of E_i - U_i
  S_size, support_ratio = |S| sqrt(q)/n, S = supp W_-,
                    W_-(i) = (-y_b^0(i) - B)_+ off the root, B = sqrt(T)/log(2+T)^2
  lam_min, gap, gap_logT = (1 + lambda_min(K_{S,S})) log(2+T), by two-pass
                    Lanczos; lam_min is the explicit Rayleigh quotient of the
                    Ritz vector and lanczos_resid its true residual norm
  gap_free          1 - 2 sqrt(rho(1-rho)), rho = |S|/n (free-compression value)
  W_l2_ratio        ||W_-||_2 / (d n^(1/4));  W_l1_ratio = ||W_-||_1/(d sqrt(n))
  rminus_ratio      ||(I+K) W_-||_2 / (d n^(1/4));  eq2_ratio = its square
                    times log(2+T) (equation (2) of the obstruction draft)
  y0_*              statistics of the zero-floor terminal state y_b^0 (bulk)
  xc_*, rho_*       (x - C)/d of the transport draft and its distance to E - U
  res_*             residuals of the identities used (see the report)

Nothing here is a proof.  A row is one finite floating-point experiment.
"""

import argparse
import csv
from math import isqrt, log, sqrt
import multiprocessing as mp
import os
import resource
import sys
import time

import numpy as np
import scipy.fft as sf
from scipy.linalg import eigh_tridiagonal

ETAS = (0.005, 0.02, 0.05, 0.1)

FIELDS = [
    "kind", "q", "char", "side", "q_mod8", "n", "fft_len", "T", "a", "b", "d",
    "g", "m", "max_deficit", "tail_0",
    *[f"tail_{e}" for e in ETAS], *[f"count_{e}" for e in ETAS],
    "ytau_l2", "B", "S_size", "S_frac", "support_ratio",
    "W_l2_ratio", "W_l1_ratio", "y0_l2", "y0_mean_abs",
    "y0_neg_max_over_d", "y0_pos_max_over_d",
    "rq_W", "rminus_ratio", "eq2_ratio",
    "lam_min", "gap", "gap_logT", "gap_free",
    "lanczos_iters", "lanczos_resid", "lanczos_est", "lam_ritz_half",
    "xc_max", *[f"xc_tail_{e}" for e in ETAS], "rho_l2_ratio", "rho_linf",
    "res_UE", "res_terminal", "res_sector", "res_K2", "res_Kpad", "seconds",
]


# ---------------------------------------------------------------- arithmetic

def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    f = 3
    while f * f <= m:
        if m % f == 0:
            return False
        f += 2
    return True


def prime_factors(m):
    out = set()
    f = 2
    while f * f <= m:
        while m % f == 0:
            out.add(f)
            m //= f
        f += 1
    if m > 1:
        out.add(m)
    return out


def prime_sign(p):
    """sign[j] = chi(1 - h^j), h = g^2, on the n = (p-1)/2 squares of F_p."""
    assert p % 4 == 1 and is_prime(p)
    order = p - 1
    factors = prime_factors(order)
    g = next(c for c in range(2, p) if all(pow(c, order // f, p) != 1 for f in factors))
    h = g * g % p
    n = order // 2
    powers = np.empty(n, dtype=np.int64)
    powers[0] = 1
    filled = 1
    while filled < n:
        take = min(filled, n - filled)
        np.multiply(powers[:take], pow(h, filled, p), out=powers[filled: filled + take])
        powers[filled: filled + take] %= p
        filled += take
    is_square = np.zeros(p, dtype=bool)
    is_square[powers] = True
    assert np.count_nonzero(is_square) == n  # h generates all nonzero squares
    np.subtract(1, powers, out=powers)
    powers %= p  # 1 - h^j mod p
    sign = np.where(is_square[powers], np.int8(1), np.int8(-1))
    sign[0] = 0
    return sign


def square_sign(r):
    """The same sign on the squares of F_(r^2), r an odd prime."""
    assert r % 2 == 1 and is_prime(r)
    chi = np.full(r, -1, dtype=np.int64)
    chi[0] = 0
    chi[np.arange(1, r) ** 2 % r] = 1
    ns = int(np.flatnonzero(chi == -1)[0])
    order = r * r - 1
    n = order // 2

    def mul(x, y):
        return ((x[0] * y[0] + ns * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)

    def power(x, e):
        result = (1, 0)
        while e:
            if e & 1:
                result = mul(result, x)
            x = mul(x, x)
            e >>= 1
        return result

    factors = prime_factors(order)
    gen = next(
        (a, b) for b in range(1, r) for a in range(r)
        if all(power((a, b), order // f) != (1, 0) for f in factors)
    )
    h = mul(gen, gen)
    pa = np.ones(1, dtype=np.int64)
    pb = np.zeros(1, dtype=np.int64)
    while len(pa) < n:
        sa, sb = power(h, len(pa))
        pa, pb = (
            np.concatenate((pa, (pa * sa + ns * pb % r * sb) % r)),
            np.concatenate((pb, (pa * sb + pb * sa) % r)),
        )
    pa, pb = pa[:n], pb[:n]
    assert len(np.unique(pa * r + pb)) == n
    norm = ((1 - pa) ** 2 - ns * pb % r * pb) % r
    sign = chi[norm].astype(np.int8)
    assert sign[0] == 0 and np.all(sign[1:] != 0)
    return sign


def window(n):
    T = max(1, round(n ** (1 / 3)))
    while T ** 3 < n:
        T += 1
    while (T - 1) ** 3 >= n:
        T -= 1
    assert (T - 1) ** 3 < n <= T ** 3
    return T, isqrt(T), 4 * T


# ------------------------------------------------------------------- kernel

def even_dft(x):
    """sum_j x[j] cos(2 pi j k / n) for a real even x of any length n.

    Bluestein's chirp transform on the folded half sequence, so that only
    complex FFTs of a smooth length M >= n + 1 are needed.  Phases j^2 mod 2n
    are reduced in exact integer arithmetic.
    """
    n = len(x)
    h = n // 2
    index = np.arange(h + 1, dtype=np.int64)
    chirp = np.exp(-1j * np.pi / n * (index * index % (2 * n)))
    del index
    M = sf.next_fast_len(2 * h + 1, real=False)
    a = np.zeros(M, dtype=complex)
    a[: h + 1] = x[: h + 1]
    a[1: h + 1] *= 2
    if n % 2 == 0:
        a[h] = x[h]
    a[: h + 1] *= chirp
    np.fft.fft(a, out=a)
    b = np.zeros(M, dtype=complex)
    np.conjugate(chirp, out=b[: h + 1])
    b[M - h:] = b[h:0:-1]
    np.fft.fft(b, out=b)
    a *= b
    del b
    np.fft.ifft(a, out=a)
    half = (a[: h + 1] * chirp).real
    del a, chirp
    out = np.empty(n)
    out[: h + 1] = half
    out[h + 1:] = half[n - h - 1:0:-1]
    return out


class Kernel:
    """K v = irfft(sign * rfft(v)) on Z_n.

    If n is 5-smooth the length-n FFT is used directly (fft_len = n).
    Otherwise K is applied as a cyclic convolution with its first column,
    evaluated by a zero-padded real FFT of a 5-smooth length N >= 2n.
    """

    def __init__(self, sign):
        sign = np.asarray(sign, dtype=float)
        n = len(sign)
        assert sign[0] == 0 and np.all(np.abs(sign[1:]) == 1)
        assert np.array_equal(sign[1:], sign[:0:-1])  # even, so K is real symmetric
        self.n = n
        self.sign_half = sign[: n // 2 + 1].copy()
        self.column_residual = 0.0
        self.imag_leak = 0.0
        if sf.next_fast_len(n, real=True) == n:
            self.N = n
            self.khat = self.sign_half
            self._allocate()
            return
        column = even_dft(sign)  # K[i, j] = column[(i - j) % n]
        column /= n
        # Spot check of the column against its definition by direct summation.
        rng = np.random.default_rng(n)
        index = np.arange(n, dtype=np.int64)
        for k in rng.integers(0, n, size=8):
            value = float(column @ np.cos(2 * np.pi / n * (index * int(k) % n)))
            self.column_residual = max(self.column_residual, abs(value - sign[k]))
        del index
        self.N = N = sf.next_fast_len(2 * n, real=True)
        padded = np.zeros(N)
        padded[:n] = column
        padded[N - n + 1:] = column[1:]
        del column
        spectrum = np.fft.rfft(padded)
        del padded
        self.imag_leak = float(np.max(np.abs(spectrum.imag)))
        self.khat = spectrum.real.copy()
        del spectrum
        self._allocate()

    def _allocate(self):
        # Work buffers reused by every application, so that a call allocates
        # nothing except the returned length-n array.
        self._real = np.zeros(self.N)
        self._complex = np.zeros(self.N // 2 + 1, dtype=complex)

    def __call__(self, v):
        n = self.n
        self._real[:n] = v
        self._real[n:] = 0
        np.fft.rfft(self._real, out=self._complex)
        self._complex *= self.khat
        np.fft.irfft(self._complex, n=self.N, out=self._real)
        return self._real[:n].copy()

    def direct(self, v):
        return sf.irfft(self.sign_half * sf.rfft(v), self.n)


def lanczos_min(apply, dim, seed, kmax, rel_tol=0.02, abs_tol=1e-7):
    """Smallest Ritz value of a symmetric operator by plain two-pass Lanczos.

    Returns the explicit Rayleigh quotient and true residual norm of the
    reconstructed Ritz vector.  The Rayleigh quotient is an upper bound for
    lambda_min up to rounding; the residual bounds the distance to the
    nearest eigenvalue.  `half` is the Ritz value at about half the steps.
    """
    def run(coefficients):
        rng = np.random.default_rng(seed)
        q = rng.standard_normal(dim)
        q /= np.linalg.norm(q)
        q_prev = np.zeros(dim)
        beta = 0.0
        alphas, betas, history = [], [], []
        combo = np.zeros(dim) if coefficients is not None else None
        steps = kmax if coefficients is None else len(coefficients)
        for k in range(1, steps + 1):
            if combo is not None:
                combo += coefficients[k - 1] * q
                if k == steps:
                    return combo
            w = apply(q)
            alpha = float(q @ w)
            w -= alpha * q
            w -= beta * q_prev
            beta_new = float(np.linalg.norm(w))
            alphas.append(alpha)
            betas.append(beta_new)
            if combo is None and (k % 10 == 0 or k == steps or beta_new < 1e-13):
                values, vectors = eigh_tridiagonal(
                    np.array(alphas), np.array(betas[:-1]), select="i", select_range=(0, 0)
                )
                theta, s = float(values[0]), vectors[:, 0]
                estimate = beta_new * abs(float(s[-1]))
                history.append((k, theta, estimate))
                if estimate <= rel_tol * (1 + theta) + abs_tol or beta_new < 1e-13 or k == steps:
                    return s, history
            q_prev, q = q, w / beta_new
            beta = beta_new
        raise AssertionError("unreachable")

    s, history = run(None)
    x = run(s)
    x /= np.linalg.norm(x)
    kx = apply(x)
    rq = float(x @ kx)
    resid = float(np.linalg.norm(kx - rq * x))
    k_final, _, estimate = history[-1]
    half = min(history, key=lambda item: abs(item[0] - k_final / 2))[1]
    return rq, resid, k_final, estimate, half


# ----------------------------------------------------------------- analysis

def bulk_root_residual(diff, reference_root):
    """Max |diff| over the bulk, and |diff_0| relative to the root size."""
    np.abs(diff, out=diff)
    root_part = float(diff[0]) / max(1.0, abs(float(reference_root)))
    return max(float(diff[1:].max()), root_part)


def analyse(kind, q, char, side, sign, lanczos_kmax=600):
    """All diagnostics for one order.  At most about 11 length-n arrays are
    alive at any time, so that n = 5e7 fits in about 4.5 GB."""
    start_time = time.time()
    K = Kernel(side * np.asarray(sign, dtype=float))
    del sign
    n = K.n
    T, a, b = window(n)
    d = b - a
    tau = 1 / T
    root = sqrt(n)
    out = {"kind": kind, "q": q, "char": char, "side": side, "q_mod8": q % 8,
           "n": n, "fft_len": K.N, "T": T, "a": a, "b": b, "d": d}

    rng = np.random.default_rng(q)
    probe = rng.standard_normal(n)
    kp = K(probe)
    out["res_Kpad"] = K.column_residual
    kp = K(kp)
    kp -= probe
    kp += probe.mean()
    out["res_K2"] = float(np.max(np.abs(kp)))
    del probe, kp

    def activation(y, floor):
        if floor:
            psi = y * y
            psi += 4 * floor
            np.sqrt(psi, out=psi)
        else:
            psi = np.abs(y)
        psi[0] = sqrt(y[0] ** 2 + 4 * n)
        return psi

    # ---- positive-floor orbit
    y = np.zeros(n)
    occupation = np.zeros(n)  # 2 * sum_{t=a}^{b-1} A*_{+,t} until halved below
    for t in range(b):
        psi = activation(y, tau)
        if t == a:
            y_a = y.copy()
        if t >= a:
            occupation += psi
            occupation += y
        psi = K(psi)
        y += psi
        y *= 0.5
    del psi
    occupation *= 0.5
    out["ytau_l2"] = float(np.linalg.norm(y[1:]) / root)

    # R = sqrt(n) (J + P_+) mean_t A_+ = (occ + K occ + mean occ) / (2d)
    R = K(occupation)
    R += occupation
    R += occupation.mean()
    R *= 0.5 / d
    out["g"] = float(R.mean())
    out["m"] = float(R[0] / root)

    # F = E - U with E = (K(y_b - y_a) + psi_b - psi_a)/(2d), U = sum_{a<t<=b} A*_+ / d
    F = y - y_a
    F = K(F)
    psi_a, psi_b = activation(y_a, tau), activation(y, tau)
    mean_a, mean_b = float(psi_a.mean()), float(psi_b.mean())
    F += psi_b
    F -= psi_a
    F *= 0.5 / d
    psi_a += y_a
    psi_a *= 0.5
    occupation -= psi_a  # now sum_{a<t<b} A*_{+,t}
    del psi_a
    psi_b += y
    psi_b += 2 * occupation
    psi_b *= 0.5 / d  # U
    F -= psi_b
    del psi_b
    R += F
    out["res_UE"] = bulk_root_residual(R, F[0])
    del R

    # terminal identity of the occupation draft
    term = y - y_a
    term = K(term)  # K y_b - K y_a
    psi_a, psi_b = activation(y_a, tau), activation(y, tau)
    term -= psi_b
    term += psi_a
    term += mean_b - mean_a  # r_b - r_a
    term += psi_b
    term -= y
    term *= 0.5  # (r_b - r_a)/2 + A*_{-,b}
    term -= psi_a
    term -= occupation
    term -= (mean_b - mean_a) / 2
    term /= d
    term -= F
    out["res_terminal"] = bulk_root_residual(term, F[0])
    del term, psi_a, psi_b, y, y_a

    out["max_deficit"] = float(F[1:].max())
    hinge = np.maximum(F, 0)
    out["tail_0"] = float(hinge @ hinge / root)
    for eta in ETAS:
        np.subtract(F, eta, out=hinge)
        np.maximum(hinge, 0, out=hinge)
        out[f"tail_{eta}"] = float(hinge @ hinge / root)
        out[f"count_{eta}"] = int(np.count_nonzero(hinge))
    del hinge

    # ---- zero-floor orbit
    y0 = np.zeros(n)
    for t in range(b):
        if t == a:
            y0_a = y0.copy()
        psi = K(activation(y0, 0))
        y0 += psi
        y0 *= 0.5
    del psi

    L = log(2 + T)
    B = sqrt(T) / L ** 2
    out["B"] = B
    out["y0_l2"] = float(np.linalg.norm(y0[1:]) / root)
    out["y0_mean_abs"] = float(np.abs(y0[1:]).mean())
    out["y0_neg_max_over_d"] = float(max(0.0, -y0[1:].min()) / d)
    out["y0_pos_max_over_d"] = float(max(0.0, y0[1:].max()) / d)

    # (x - C)/d with x = (-y_b^0)_+, C = |y_a^0| + sum_{a<t<b} A*_+ (bulk only)
    np.abs(y0_a, out=y0_a)
    occupation += y0_a
    del y0_a
    xc = np.maximum(-y0, 0)
    xc -= occupation
    xc /= d
    del occupation
    xc = xc[1:]
    out["xc_max"] = float(xc.max())
    for eta in ETAS:
        hinge = np.maximum(xc - eta, 0)
        out[f"xc_tail_{eta}"] = float(hinge @ hinge / root)
    del hinge
    xc -= F[1:]
    del F
    out["rho_l2_ratio"] = float(np.linalg.norm(xc) / n ** 0.25)
    out["rho_linf"] = float(np.max(np.abs(xc)))
    del xc

    # sector identity (1) of the obstruction draft, s = -1 and +1
    psi0 = activation(y0, 0)
    psi0_mean = float(psi0.mean())
    delta = K(psi0)
    delta -= y0
    delta *= 0.5
    kdelta = K(delta)
    residual = 0.0
    for s in (-1, 1):
        A_s = psi0 + s * y0
        A_s *= 0.5
        lhs = K(A_s)
        lhs -= s * A_s
        del A_s
        lhs -= delta
        lhs += s * kdelta
        lhs += s * psi0_mean / 2
        residual = max(residual, float(np.max(np.abs(lhs))))
        del lhs
    out["res_sector"] = residual
    del delta, kdelta, psi0

    W = -y0
    del y0
    W -= B
    np.maximum(W, 0, out=W)
    W[0] = 0
    S = np.flatnonzero(W)
    size = len(S)
    w_norm = float(np.linalg.norm(W))
    out["S_size"] = size
    out["S_frac"] = size / n
    out["support_ratio"] = size * sqrt(q) / n
    out["W_l2_ratio"] = w_norm / (d * n ** 0.25)
    out["W_l1_ratio"] = float(W.sum() / (d * root))
    out["gap_free"] = 1 - 2 * sqrt(size / n * (1 - size / n))
    for key in ("rq_W", "rminus_ratio", "eq2_ratio", "lam_min", "gap", "gap_logT",
                "lanczos_iters", "lanczos_resid", "lanczos_est", "lam_ritz_half"):
        out[key] = ""
    if size:
        kw = K(W)
        out["rq_W"] = float(W @ kw) / w_norm ** 2
        kw += W
        r_minus = float(np.linalg.norm(kw))
        out["rminus_ratio"] = r_minus / (d * n ** 0.25)
        out["eq2_ratio"] = r_minus ** 2 * L / (d ** 2 * root)
        del kw, W
        embed = np.zeros(n)

        def compressed(v):
            embed[S] = v
            return K(embed)[S]

        rq, resid, iters, estimate, half = lanczos_min(compressed, size, q, min(lanczos_kmax, size))
        out["lam_min"] = rq
        out["gap"] = 1 + rq
        out["gap_logT"] = (1 + rq) * L
        out["lanczos_iters"] = iters
        out["lanczos_resid"] = resid
        out["lanczos_est"] = estimate
        out["lam_ritz_half"] = half
    out["seconds"] = round(time.time() - start_time, 1)
    out["_peak_rss_mb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 2 ** 20)
    return out


# ------------------------------------------------------------------- driver

def prime_ladder(k_values, per_class):
    """First `per_class` primes >= 10^(3 + k/4) in each class 1, 5 mod 8."""
    tasks = []
    for k in k_values:
        start = int(round(10 ** (3 + k / 4)))
        for residue in (1, 5):
            p = start + (residue - start) % 8
            found = 0
            while found < per_class:
                if is_prime(p):
                    tasks.append(p)
                    found += 1
                p += 8
    return sorted(set(tasks))


def run_task(task):
    kind, q, char, side, kmax = task
    sign = prime_sign(char) if kind == "prime" else square_sign(char)
    return analyse(kind, q, char, side, sign, kmax)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True)
    parser.add_argument("--primes", nargs="*", type=int, default=[])
    parser.add_argument("--ladder", nargs="*", type=int, default=[],
                        help="quarter-decade indices k: primes near 10^(3+k/4)")
    parser.add_argument("--per-class", type=int, default=2)
    parser.add_argument("--square-roots", nargs="*", type=int, default=[])
    parser.add_argument("--sides", nargs="+", type=int, default=[1])
    parser.add_argument("--procs", type=int, default=1)
    parser.add_argument("--lanczos-kmax", type=int, default=600)
    args = parser.parse_args()

    primes = sorted(set(args.primes) | set(prime_ladder(args.ladder, args.per_class)))
    tasks = [("prime", p, p, side, args.lanczos_kmax) for p in primes for side in args.sides]
    tasks += [("square", r * r, r, side, args.lanczos_kmax)
              for r in args.square_roots for side in args.sides]
    done = set()
    if os.path.exists(args.out):
        with open(args.out, newline="") as handle:
            for row in csv.DictReader(handle):
                done.add((row["kind"], int(row["q"]), int(row["side"])))
    tasks = [t for t in tasks if (t[0], t[1], t[3]) not in done]
    tasks.sort(key=lambda t: t[1])
    print(f"{len(tasks)} tasks, {len(done)} already saved", file=sys.stderr, flush=True)

    new_file = not os.path.exists(args.out)
    with open(args.out, "a", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS, lineterminator="\n")
        if new_file:
            writer.writeheader()
            handle.flush()

        def save(row):
            peak = row.pop("_peak_rss_mb")
            writer.writerow(row)
            handle.flush()
            os.fsync(handle.fileno())
            print(f"saved {row['kind']} {row['q']} side {row['side']} in {row['seconds']}s, peak {peak} MB",
                  file=sys.stderr, flush=True)

        if args.procs <= 1:
            for task in tasks:
                save(run_task(task))
        else:
            with mp.get_context("spawn").Pool(args.procs, maxtasksperchild=1) as pool:
                for row in pool.imap_unordered(run_task, tasks):
                    save(row)


if __name__ == "__main__":
    main()
