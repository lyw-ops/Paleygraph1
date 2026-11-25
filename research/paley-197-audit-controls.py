"""Round 197 audit: independent numerical controls for the fixed-depth statement.

Own field construction, own iteration code.  Nothing is imported from the
reviewed scripts (research/paley-197-parity-*), from smoothing.py or theta.py.

Objects (notation of research/smoothing.md): q = p^k with q = 1 mod 4,
n = (q-1)/2, Q = nonzero squares = {g^(2j)}, s[j] = chi(1 - g^(2j)), s[0] = 0,
lambda = DFT(s), x = lambda/sqrt(n), K = F diag(s) F^-1 on even real vectors,
Phi(v)_0 = sqrt(v_0^2 + 4), Phi(v)_k = sqrt(v_k^2 + 4 tau/n).

Commands (JSON lines on stdout):

  selftest ORDER...            dense-matrix checks of K at small fields
  marks ORDER... [--tau T] [--depths 2,8,32,128,512]
  words ORDER...
  deep ORDER... [--tau T] [--depth D]

ORDER is a prime "1009" or a prime power "97^2", "5^7".  All arithmetic on
the iterates is float64 (numerical evidence only); sign arrays are exact.

Run from the repository root with  .venv/bin/python -B .
"""

import argparse
import json
import math
import sys
import time

import numpy as np


# ---------------------------------------------------------------- fields

def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            return False
        d += 2
    return True


def prime_factors(m):
    out = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        out.append(m)
    return out


def parse_order(text):
    if "^" in text:
        p, k = text.split("^")
        p, k = int(p), int(k)
    else:
        p, k = int(text), 1
    if not is_prime(p) or k < 1:
        raise SystemExit(f"not a prime power: {text}")
    q = p ** k
    if q % 4 != 1:
        raise SystemExit(f"q = {q} is not 1 mod 4")
    return p, k, q


def prime_sign(p):
    """s[j] = chi(1 - g^(2j)) for a primitive root g of the prime p."""
    factors = prime_factors(p - 1)
    g = 2
    while any(pow(g, (p - 1) // f, p) == 1 for f in factors):
        g += 1
    n = (p - 1) // 2
    square = np.zeros(p, dtype=bool)
    a = np.arange(1, p, dtype=np.int64)
    square[(a * a) % p] = True
    powers = np.empty(n, dtype=np.int64)
    value, step = 1, (g * g) % p
    for j in range(n):
        powers[j] = value
        value = (value * step) % p
    if value != 1 or len(np.unique(powers)) != n:
        raise SystemExit("g^2 does not generate the squares")
    y = (1 - powers) % p
    s = np.where(square[y], 1.0, -1.0)
    s[y == 0] = 0.0
    return s, {"generator": g}


def poly_mulmod(a, b, f_low, p):
    """a*b in F_p[X]/(X^k + f_low), lists of length k (low degree first)."""
    k = len(a)
    prod = [0] * (2 * k - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] = (prod[i + j] + ai * bj) % p
    for d in range(2 * k - 2, k - 1, -1):
        c = prod[d]
        if c:
            prod[d] = 0
            for i in range(k):
                prod[d - k + i] = (prod[d - k + i] - c * f_low[i]) % p
    return prod[:k]


def poly_pow_x(e, f_low, p):
    k = len(f_low)
    result = [1] + [0] * (k - 1)
    base = [0, 1] + [0] * (k - 2) if k > 1 else [(-f_low[0]) % p]
    while e:
        if e & 1:
            result = poly_mulmod(result, base, f_low, p)
        base = poly_mulmod(base, base, f_low, p)
        e >>= 1
    return result


def power_sign(p, k):
    """Sign array for q = p^k, k >= 2, in F_p[X]/(f) with X of order q-1."""
    q = p ** k
    factors = prime_factors(q - 1)
    one = [1] + [0] * (k - 1)
    f_low = None
    # deterministic search, highest coefficients first so that it differs
    # from a search that varies the constant term first
    for code in range(1, q):
        cand = [(code // p ** (k - 1 - i)) % p for i in range(k)]
        if cand[0] == 0:
            continue
        if poly_pow_x(q - 1, cand, p) != one:
            continue
        if any(poly_pow_x((q - 1) // f, cand, p) == one for f in factors):
            continue
        f_low = cand
        break
    if f_low is None:
        raise SystemExit("no modulus found")
    # enumerate X^j; codes are base-p integers of the coefficient vectors
    log = np.full(q, -1, dtype=np.int64)
    codes = np.empty(q - 1, dtype=np.int64)
    vec = one[:]
    weights = [p ** i for i in range(k)]
    red = [(-c) % p for c in f_low]
    for j in range(q - 1):
        c = 0
        for i in range(k):
            c += vec[i] * weights[i]
        if log[c] != -1:
            raise SystemExit("X is not primitive (repeat)")
        log[c] = j
        codes[j] = c
        top = vec[k - 1]
        vec = [0] + vec[:k - 1]
        if top:
            for i in range(k):
                vec[i] = (vec[i] + top * red[i]) % p
    if vec != one or np.any(log[1:] < 0):
        raise SystemExit("X is not primitive (cycle)")
    n = (q - 1) // 2
    sq = codes[0::2]
    digits = [(sq // weights[i]) % p for i in range(k)]
    digits[0] = (1 - digits[0]) % p
    for i in range(1, k):
        digits[i] = (-digits[i]) % p
    y = sum(digits[i] * weights[i] for i in range(k))
    ylog = log[y]
    s = np.where(ylog % 2 == 0, 1.0, -1.0)
    s[y == 0] = 0.0
    info = {"modulus_low_coefficients": f_low}
    if k == 2:
        # independent evaluation: chi_q(u + vX) = chi_p(norm), norm = u^2 - c1 u v + c0 v^2
        u, v = digits[0].astype(object), digits[1].astype(object)
        c0, c1 = f_low[0], f_low[1]
        norm = np.array([(int(a) * int(a) - c1 * int(a) * int(b) + c0 * int(b) * int(b)) % p
                         for a, b in zip(u, v)], dtype=np.int64)
        residue = np.zeros(p, dtype=bool)
        t = np.arange(1, p, dtype=np.int64)
        residue[(t * t) % p] = True
        s2 = np.where(residue[norm], 1.0, -1.0)
        s2[norm == 0] = 0.0
        info["norm_formula_agrees"] = bool(np.array_equal(s, s2))
    if k % 2 == 0:
        r = p ** (k // 2)
        step = (r + 1) // 2
        idx = np.arange(1, r - 1) * step
        info["plus_one_on_subfield"] = bool(np.all(s[idx] == 1.0))
    return s, info


def build(text):
    p, k, q = parse_order(text)
    start = time.time()
    s, info = prime_sign(p) if k == 1 else power_sign(p, k)
    n = len(s)
    rev = np.concatenate(([s[0]], s[:0:-1]))
    lam = np.fft.fft(s).real
    info.update({
        "order": text, "p": p, "k": k, "q": q, "n": n,
        "check_s0_zero": bool(s[0] == 0.0),
        "check_pm_one": bool(np.all(np.abs(s[1:]) == 1.0)),
        "check_sum_minus_one": bool(int(round(float(s.sum()))) == -1),
        "check_even": bool(np.array_equal(s, rev)),
        "lambda_0": float(lam[0]),
        "max_abs_lambda_over_sqrt_q": float(np.max(np.abs(lam[1:])) / math.sqrt(q)),
        "field_seconds": round(time.time() - start, 2),
    })
    return s, lam, info


# ------------------------------------------------------------- operators

class Kernel:
    def __init__(self, s):
        self.n = len(s)
        self.half = s[: self.n // 2 + 1].copy()

    def __call__(self, v):
        # K v = F (s . F^-1 v); for real even v this is irfft(s * rfft(v))
        return np.fft.irfft(self.half * np.fft.rfft(v), self.n)


def dense_kernel(lam):
    n = len(lam)
    idx = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n
    return lam[idx] / n


# ---------------------------------------------------------------- commands

def cmd_selftest(orders, args):
    for text in orders:
        s, lam, info = build(text)
        n = info["n"]
        K = Kernel(s)
        D = dense_kernel(lam)
        rng = np.random.default_rng(197)
        v = rng.standard_normal(n)
        v = v + np.concatenate(([v[0]], v[:0:-1]))          # even vector
        J = np.full((n, n), 1.0 / n)
        info.update({
            "kind": "selftest",
            "K00_plus_1_over_n": float(D[0, 0] + 1.0 / n),
            "max_abs_fft_minus_dense": float(np.max(np.abs(K(v) - D @ v))),
            "max_abs_K2_minus_I_plus_J": float(np.max(np.abs(D @ D - np.eye(n) + J))),
            "max_abs_K_times_one": float(np.max(np.abs(D @ np.ones(n)))),
            "max_abs_entry_times_n_over_sqrt_q": float(np.max(np.abs(D)) * n / math.sqrt(info["q"])),
            "norm_x_normalized_sq_minus_(n-1)/n": float(np.sum(lam ** 2) / n ** 2 - (n - 1) / n),
        })
        print(json.dumps(info), flush=True)


def odd_stats(V, tau, n):
    """sqrt(n) * bulk means of odd functions of the scaled field (index 0 dropped)."""
    b = V[1:]
    root = math.sqrt(n)
    return {
        "arsinh": float(root * np.mean(np.arcsinh(b / (2 * math.sqrt(tau))))),
        "tanh": float(root * np.mean(np.tanh(b))),
        "clip1": float(root * np.mean(np.clip(b, -1.0, 1.0))),
        "cube": float(root * np.mean(b ** 3)),
        "fifth": float(root * np.mean(b ** 5)),
        "max_abs": float(np.max(np.abs(b))),
    }


def cmd_marks(orders, args):
    depths = [int(t) for t in args.depths.split(",")]
    tau = args.tau
    for text in orders:
        s, lam, info = build(text)
        start = time.time()
        n, q = info["n"], info["q"]
        root = math.sqrt(n)
        K = Kernel(s)
        w = np.full(n, 4 * tau / n)
        w[0] = 4.0
        x = lam / root

        # Picard iterates and the bulk model
        v = np.zeros(n)
        W = np.zeros(n)
        marks, dist, xphiW, stats, recurrence = [], [], [], [], []
        for t in range(1, args.picard + 1):
            a_prev = v[0]
            b_prev = math.sqrt(4 + a_prev ** 2) - math.sqrt(a_prev ** 2 + 4 * tau / n)
            V_prev = root * v
            v_new = K(np.sqrt(v * v + w))
            # the draft's exact bulk recurrence, evaluated separately
            V_rec = b_prev * x + K(np.sqrt(V_prev ** 2 + 4 * tau))
            a_rec = float(np.mean(x * np.sqrt(V_prev ** 2 + 4 * tau)) - b_prev / n)
            recurrence.append(max(float(np.max(np.abs(V_rec - root * v_new))), abs(a_rec - float(v_new[0]))))
            xphiW.append(float(root * np.mean(x * np.sqrt(W * W + 4 * tau))))
            W = 2 * x + K(np.sqrt(W * W + 4 * tau))
            v = v_new
            marks.append(float(v[0]))
            dist.append(float(np.sqrt(np.mean((root * v - W) ** 2))))
            if t in (2, 4, 8):
                stats.append({"t": t, **odd_stats(root * v, tau, n)})
        a = 1 - math.sqrt(tau / n)
        v1_closed = -2 * a / n
        v2_closed = (-math.sqrt(4 + v1_closed ** 2) / n
                     + (2 / n) * float(np.sum(x[1:] * np.sqrt(a * a * x[1:] ** 2 + tau))))

        # averaged iterates
        z = np.zeros(n)
        zmarks, zstats = {}, {}
        hbar = 0.0
        hbar_at = {}
        for t in range(1, max(depths) + 1):
            # H(z_{t-1}) enters Hbar_t
            hbar += math.asinh(z[0] / 2) + (tau / n) * float(np.sum(np.arcsinh(root * z[1:] / (2 * math.sqrt(tau)))))
            z = 0.5 * (z + K(np.sqrt(z * z + w)))
            if t in depths:
                zmarks[str(t)] = float(root * z[0])
                zstats[str(t)] = odd_stats(root * z, tau, n)
                hbar_at[str(t)] = float(root * hbar / t)
        info.update({
            "kind": "marks", "tau": tau,
            "sqrt_n_v_t_0": [root * m for m in marks],
            "max_sqrt_n_abs_v_t_0": float(max(abs(root * m) for m in marks)),
            "v1_minus_closed_form": float(marks[0] - v1_closed),
            "v2_minus_closed_form": float(marks[1] - v2_closed),
            "bulk_recurrence_max_abs_error": float(max(recurrence)),
            "dist_V_W_l2n": dist,
            "sqrt_n_mean_x_phi_W": xphiW,
            "picard_bulk_odd_stats_sqrt_n": stats,
            "sqrt_n_z_T_0": zmarks,
            "sqrt_n_Hbar_T": hbar_at,
            "averaged_bulk_odd_stats_sqrt_n": zstats,
            "seconds": round(time.time() - start, 2),
        })
        print(json.dumps(info), flush=True)


ODD_WORDS = ["xxx", "xxA", "xAA", "AAA", "xxB", "xAB", "ABB", "BBB", "xxC", "xCC", "CCC",
             "xBC", "xxD", "ADD", "xxxxx", "xxxAA", "xAAAA", "AAAAA", "xxxxxxx",
             "xPP", "PPP", "xAR", "RRR", "xxR", "APR", "BPR", "xABCD"]
EVEN_WORDS = ["xx", "xxxx", "AA", "BB", "CC", "PP", "RR", "xxAA", "xA", "xB", "AC", "xR"]


def cmd_words(orders, args):
    for text in orders:
        s, lam, info = build(text)
        start = time.time()
        n, q = info["n"], info["q"]
        K = Kernel(s)
        x = lam / math.sqrt(n)
        F = {"x": x}
        F["A"] = K(x * x)
        F["B"] = K(x * F["A"])
        F["C"] = K(F["A"] ** 2)
        F["D"] = K(x ** 4)
        F["P"] = K(F["B"] ** 2)          # not in the reviewed word list
        F["R"] = K(x * F["B"])           # not in the reviewed word list

        def mean(word):
            prod = np.ones(n)
            for ch in word:
                prod = prod * F[ch]
            return float(np.mean(prod))

        odd = {wd: mean(wd) * math.sqrt(q) for wd in ODD_WORDS}
        even = {wd: mean(wd) for wd in EVEN_WORDS}
        # explicit instance of the uniform bound for x^d, d odd (see the audit report):
        # |mean x^d| <= (q/n)^(d/2) * (d/sqrt(q) + 4/(q-1))
        explicit = {}
        for d in (3, 5, 7):
            lhs = abs(mean("x" * d))
            rhs = (q / n) ** (d / 2) * (d / math.sqrt(q) + 4 / (q - 1))
            explicit[str(d)] = {"abs_mean": lhs, "bound": rhs, "ratio": lhs / rhs}
        # exact integer value of sum_{abc=1} s(a)s(b)s(c) for small n
        exact3 = None
        if n <= 3000:
            si = np.rint(s).astype(np.int64)
            idx = (-(np.arange(n)[:, None] + np.arange(n)[None, :])) % n
            triple = int(np.sum(si[:, None] * si[None, :] * si[idx]))
            exact3 = {"triple_sum": triple,
                      "float_minus_exact_mean_xxx": mean("xxx") - triple / n ** 1.5}
        info.update({
            "kind": "words",
            "odd_mean_times_sqrt_q": odd,
            "max_odd_abs_mean_times_sqrt_q": float(max(abs(val) for val in odd.values())),
            "argmax_odd": max(odd, key=lambda wd: abs(odd[wd])),
            "even_mean": even,
            "explicit_bound_x_powers": explicit,
            "exact_xxx": exact3,
            "seconds": round(time.time() - start, 2),
        })
        print(json.dumps(info), flush=True)


def cmd_deep(orders, args):
    tau = args.tau
    for text in orders:
        s, lam, info = build(text)
        n = info["n"]
        K = Kernel(s)
        w = np.full(n, 4 * tau / n)
        w[0] = 4.0
        z = np.zeros(n)
        trace = {}
        for t in range(1, args.depth + 1):
            z = 0.5 * (z + K(np.sqrt(z * z + w)))
            if t in (2, 8, 32, 128, 512, 1024, 2048, 4096):
                trace[str(t)] = float(z[0])
        res = z - K(np.sqrt(z * z + w))
        info.update({
            "kind": "deep", "tau": tau, "depth": args.depth,
            "z_T_0": float(z[0]),
            "z_t_0_along_the_run": trace,
            "residual_l2": float(np.linalg.norm(res)),
            "sqrt_n_max_abs_bulk": float(math.sqrt(n) * np.max(np.abs(z[1:]))),
        })
        print(json.dumps(info), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["selftest", "marks", "words", "deep"])
    parser.add_argument("orders", nargs="+")
    parser.add_argument("--tau", type=float, default=0.05)
    parser.add_argument("--depths", default="2,8,32,128,512")
    parser.add_argument("--picard", type=int, default=8)
    parser.add_argument("--depth", type=int, default=1024)
    args = parser.parse_args()
    {"selftest": cmd_selftest, "marks": cmd_marks, "words": cmd_words, "deep": cmd_deep}[args.command](args.orders, args)


if __name__ == "__main__":
    sys.exit(main())
