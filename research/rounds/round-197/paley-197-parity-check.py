"""Round 197 review of research/iteration-parity.md: control computations.

Written for the review research/native-claude-review-iteration-parity-197.md.
Nothing here is part of a proof.  Three kinds of output, labelled per row:

  "exact"    integer arithmetic on the group Q of nonzero squares (no rounding);
  "interval" outward Arb enclosures (python-flint) of the first Picard updates;
  "floating" numpy float64 diagnostics.

Objects (smoothing.py, research/smoothing.md, research/iteration-parity.md):
  q = p^k = 1 mod 4, Q = nonzero squares of F_q, n = (q-1)/2, Q cyclic with
  generator g^2; s_i = chi(1 - g^(2i)), s_0 = 0 (even: s_i = s_{-i});
  K = F diag(s) F^{-1} on even real vectors indexed by Z/n, K_{jk} = lambda_{j-k}/n,
  lambda = F s, x = lambda / sqrt(n);
  Picard: v^(0) = 0, v^(t+1) = K Phi(v^(t)), Phi(v)_k = sqrt(v_k^2 + 4 w_k),
  w_0 = 1, w_k = tau/n;  averaged: z^(t+1) = (z^(t) + K Phi(z^(t)))/2;
  bulk model: W_0 = 0, W_{t+1} = 2x + K phi(W_t), phi(y) = sqrt(y^2 + 4 tau).

The field construction is this file's own (not the Round 195/196 code): for
k >= 2 it searches, in lexicographic order, for a monic f of degree k over F_p
such that the class of X in F_p[X]/(f) has multiplicative order q-1.  Then the
q-1 powers of X are distinct units, so the ring is a field and X is primitive.

A "field" in the word tests is F(g) n^(-e/2) for an integer array g on Z/n;
x = (s, 1); the product of fields is the cyclic convolution of the arrays;
K multiplies the array by s; the mean over the n frequencies is g[0] n^(-e/2).
So every word mean is an exact integer divided by a power of sqrt(n).

Usage (repository root):
  .venv/bin/python -B research/paley-197-parity-check.py words 13 29 ... > out.jsonl
  .venv/bin/python -B research/paley-197-parity-check.py picard 13 29 5^2 7^2 --tau 1/20
  .venv/bin/python -B research/paley-197-parity-check.py ladder 1009 97^2 5^5 --tau 0.05
  .venv/bin/python -B research/paley-197-parity-check.py deep 9413 97^2 --tau 0.05 --depth 1024
"""

import argparse
import json
import sys
import time
from fractions import Fraction
from math import isqrt, sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


# ----------------------------------------------------------------------------
# finite fields and the sign array
# ----------------------------------------------------------------------------

def prime_factors(m):
    out, d = [], 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def parse_order(text):
    if "^" in text:
        p, k = text.split("^")
        p, k = int(p), int(k)
    else:
        p, k = int(text), 1
    if p < 3 or prime_factors(p) != [p]:
        raise ValueError(f"{text}: base is not an odd prime")
    q = p ** k
    if q % 4 != 1:
        raise ValueError(f"{text}: q is not 1 mod 4")
    return p, k, q


def poly_mul(a, b, red, p):
    """Product of two elements of F_p[X]/(X^k - sum red_j X^j), as lists."""
    k = len(red)
    prod = [0] * (2 * k - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] = (prod[i + j] + ai * bj) % p
    for deg in range(2 * k - 2, k - 1, -1):
        top = prod[deg]
        if top:
            prod[deg] = 0
            for j in range(k):
                prod[deg - k + j] = (prod[deg - k + j] + top * red[j]) % p
    return prod[:k]


def poly_pow(base, exponent, red, p):
    k = len(red)
    result = [1] + [0] * (k - 1)
    while exponent:
        if exponent & 1:
            result = poly_mul(result, base, red, p)
        base = poly_mul(base, base, red, p)
        exponent >>= 1
    return result


def primitive_modulus(p, k):
    """First red (lexicographic, red[0] != 0) for which X has order p^k - 1."""
    q = p ** k
    ells = prime_factors(q - 1)
    one = [1] + [0] * (k - 1)
    xelt = [0, 1] + [0] * (k - 2)
    code = 0
    while True:
        code += 1
        red = [(code // p ** j) % p for j in range(k)]
        if code >= p ** k:
            raise RuntimeError("no primitive modulus found")
        if red[0] == 0:
            continue
        if poly_pow(xelt, q - 1, red, p) != one:
            continue
        if any(poly_pow(xelt, (q - 1) // ell, red, p) == one for ell in ells):
            continue
        return red


def sign_array(p, k):
    """s_i = chi(1 - gen^(2i)), i in Z/n, with meta data about the construction."""
    q = p ** k
    n = (q - 1) // 2
    if k == 1:
        ells = prime_factors(p - 1)
        root = next(g for g in range(2, p) if all(pow(g, (p - 1) // e, p) != 1 for e in ells))
        chi = np.full(p, -1, dtype=np.int8)
        chi[0] = 0
        half = np.arange(1, p // 2 + 1, dtype=np.int64)
        chi[(half * half) % p] = 1
        powers = np.ones(n, dtype=np.int64)
        g2, m = root * root % p, 1
        while m < n:
            step = pow(g2, m, p)
            hi = min(2 * m, n)
            powers[m:hi] = powers[: hi - m] * step % p
            m = hi
        sign = chi[(1 - powers) % p].astype(np.int64)
        return sign, {"generator": root, "modulus": None}
    red = primitive_modulus(p, k)
    red_arr = np.array(red, dtype=np.int64)

    def mulx(block):
        top = block[:, k - 1].copy()
        out = np.empty_like(block)
        out[:, 1:] = block[:, : k - 1]
        out[:, 0] = 0
        out += top[:, None] * red_arr[None, :]
        out %= p
        return out

    def mul_fixed(block, elt):
        acc = np.zeros_like(block)
        cur = block
        for j in range(k):
            if elt[j]:
                acc = (acc + elt[j] * cur) % p
            if j + 1 < k:
                cur = mulx(cur)
        return acc

    total = q - 1
    powers = np.zeros((total, k), dtype=np.int64)
    powers[0, 0] = 1
    xelt = [0, 1] + [0] * (k - 2)
    m = 1
    while m < total:
        step = poly_pow(xelt, m, red, p)
        hi = min(2 * m, total)
        powers[m:hi] = mul_fixed(powers[: hi - m], step)
        m = hi
    place = p ** np.arange(k, dtype=np.int64)
    codes = powers @ place
    parity = np.full(q, -1, dtype=np.int8)
    parity[codes] = np.arange(total) % 2
    if (parity[1:] < 0).any():
        raise RuntimeError("power table does not cover the field")
    squares = powers[0::2][:n]
    other = (-squares) % p
    other[:, 0] = (1 - squares[:, 0]) % p
    other_codes = other @ place
    sign = np.where(parity[other_codes] == 0, 1, -1).astype(np.int64)
    sign[0] = 0
    return sign, {"generator": "X", "modulus": red}


def checked_sign(text):
    p, k, q = parse_order(text)
    sign, meta = sign_array(p, k)
    n = len(sign)
    checks = {
        "s0_is_zero": bool(sign[0] == 0),
        "others_pm1": bool((np.abs(sign[1:]) == 1).all()),
        "sum_is_minus_one": int(sign.sum()) == -1,
        "even": bool((sign[1:] == sign[1:][::-1]).all()),
    }
    if k % 2 == 0:
        # F_{sqrt q}^* lies in Q and is closed under differences: s = +1 on it.
        r = isqrt(q)
        stride = (r + 1) // 2
        checks["plus_on_subfield"] = bool((sign[stride::stride] == 1).all())
    if not all(checks.values()):
        raise RuntimeError(f"{text}: sign array failed {checks}")
    return {"order": text, "p": p, "k": k, "q": q, "n": n, **meta}, sign, checks


# ----------------------------------------------------------------------------
# exact word means
# ----------------------------------------------------------------------------

LIMIT = 2 ** 62


def _fold(full, n):
    out = full[:n].copy()
    out[: n - 1] += full[n:]
    return out


def _crt_primes(n, need):
    """Primes m with n m^2 < 2^62 whose product exceeds `need`."""
    bits = (62 - n.bit_length()) // 2
    cand, primes, prod = (1 << bits) - 1, [], 1
    while prod <= need:
        if all(cand % d for d in range(2, isqrt(cand) + 1)):
            primes.append(cand)
            prod *= cand
        cand -= 2
    return primes, prod


def cyc_conv(a, b):
    """Exact cyclic convolution of integer arrays.

    int64 when the a-priori bound ||a||_1 ||b||_inf fits; otherwise residues
    modulo several primes (each an exact int64 convolution) and the Chinese
    remainder theorem in Python integers, with the same bound fixing the sign.
    """
    n = len(a)
    abs_a = [abs(int(v)) for v in a]
    abs_b = [abs(int(v)) for v in b]
    bound = min(sum(abs_a) * max(abs_b), sum(abs_b) * max(abs_a))
    if a.dtype != object and b.dtype != object and bound < LIMIT:
        return _fold(np.convolve(a, b), n)
    primes, prod = _crt_primes(n, 2 * bound + 1)
    total = [0] * n
    for m in primes:
        ra = np.array([int(v) % m for v in a], dtype=np.int64)
        rb = np.array([int(v) % m for v in b], dtype=np.int64)
        res = _fold(np.convolve(ra, rb), n) % m
        cofactor = prod // m
        lift = cofactor * pow(cofactor, -1, m)
        for i in range(n):
            total[i] = (total[i] + int(res[i]) * lift) % prod
    signed = [v - prod if v > prod // 2 else v for v in total]
    if max(abs(v) for v in signed) < LIMIT:
        return np.array(signed, dtype=np.int64)
    out = np.empty(n, dtype=object)
    out[:] = signed
    return out


class Exact:
    """Field F(g) n^(-e/2) with integer g."""

    def __init__(self, g, e):
        self.g, self.e = g, e

    def __mul__(self, other):
        return Exact(cyc_conv(self.g, other.g), self.e + other.e)


def build_fields(x, k_op):
    """The negative fields used in the word tests (same recipe for both arithmetics)."""
    f = {"x": x}
    f["A"] = k_op(f["x"] * f["x"])                # K(x^2)
    f["B"] = k_op(f["x"] * f["A"])                # K(x K(x^2))
    f["C"] = k_op(f["A"] * f["A"])                # K(K(x^2)^2)
    f["D"] = k_op(f["x"] * f["x"] * f["x"] * f["x"])  # K(x^4)
    f["E"] = k_op(f["B"] * f["C"])                # K(B C), depth 3
    f["G"] = k_op(f["A"] * f["D"])                # K(A D)
    return f


ODD_WORDS = [
    "xxx", "xxA", "xAA", "AAA", "xxB", "xAB", "ABB", "BBB", "xxC", "xAC", "xCC", "CCC",
    "xxD", "xDD", "ADD", "xBC", "ABC", "xxE", "xEE", "AEG", "xGG", "EEE",
    "xxxxx", "xxxAA", "xAAAA", "xxxxA", "xABCD", "xxABC", "AAAAA", "xxxxxxx",
]
EVEN_WORDS = ["xx", "xxxx", "xA", "AA", "xB", "BB", "AC", "CC", "DD", "AD", "EE", "xxAA", "xxxA"]


def word_value(fields, word):
    out = fields[word[0]]
    for letter in word[1:]:
        out = out * fields[letter]
    return out


def cmd_words(args):
    for text in args.orders:
        t0 = time.time()
        meta, sign, checks = checked_sign(text)
        n, q = meta["n"], meta["q"]
        # floating version on the frequency side
        half = n // 2 + 1
        sf = sign.astype(float)
        x = np.fft.fft(sf).real / sqrt(n)

        def k_float(v):
            return np.fft.irfft(sf[:half] * np.fft.rfft(v), n)

        ffields = build_fields(x, k_float)
        row = {**meta, "kind": "words", "checks": checks,
               "max_abs_lambda_over_sqrt_q": float(np.abs(x[1:]).max() * sqrt(n) / sqrt(q)),
               "lambda_0": float(x[0] * sqrt(n))}
        exact = n <= args.exact_n
        if exact:
            def k_exact(fld):
                prod = sign.astype(object) * fld.g if fld.g.dtype == object else sign * fld.g
                return Exact(prod, fld.e)

            efields = build_fields(Exact(sign.copy(), 1), k_exact)
        odd, even, worst = {}, {}, 0.0
        for word in ODD_WORDS + EVEN_WORDS:
            fval = float(word_value(ffields, word).mean())
            entry = {"mean_float": fval}
            if exact:
                val = word_value(efields, word)
                numerator = int(val.g[0])
                mean = numerator / n ** (val.e / 2)
                entry = {"numerator": str(numerator), "sqrt_n_power": val.e, "mean": mean}
                worst = max(worst, abs(mean - fval))
            else:
                mean = fval
            if word in ODD_WORDS:
                entry["mean_times_sqrt_q"] = mean * sqrt(q)
                odd[word] = entry
            else:
                even[word] = entry
        row["arithmetic"] = "exact" if exact else "floating"
        if exact:
            row["max_abs_exact_minus_float"] = worst
        row["odd"] = odd
        row["even"] = even
        row["max_abs_odd_mean_times_sqrt_q"] = max(abs(v["mean_times_sqrt_q"]) for v in odd.values())
        row["seconds"] = round(time.time() - t0, 2)
        print(json.dumps(row))
        sys.stdout.flush()


# ----------------------------------------------------------------------------
# interval enclosures of the first updates
# ----------------------------------------------------------------------------

def cmd_picard(args):
    from flint import arb, ctx
    sys.path.insert(0, str(ROOT))
    import smoothing as repo_smoothing

    ctx.prec = args.prec
    tau_q = Fraction(args.tau)
    for text in args.orders:
        meta, sign, checks = checked_sign(text)
        n, q = meta["n"], meta["q"]
        if n > args.max_n:
            raise ValueError(f"{text}: n = {n} too large for the dense interval run")
        tau = arb(tau_q.numerator) / tau_q.denominator
        two_pi = 2 * arb.pi()
        lam = []
        for kfreq in range(n):
            acc = arb(0)
            for i in range(1, n):
                if sign[i]:
                    acc += int(sign[i]) * (two_pi * ((i * kfreq) % n) / n).cos()
            lam.append(acc)
        xs = [lam_k / arb(n).sqrt() for lam_k in lam]

        def k_apply(vec):
            return [sum((lam[(j - kk) % n] * vec[kk] for kk in range(n)), arb(0)) / n for j in range(n)]

        def big_phi(vec):
            return [(vec[0] * vec[0] + 4).sqrt()] + [(vec[kk] * vec[kk] + 4 * tau / n).sqrt() for kk in range(1, n)]

        def small_phi(vec):
            return [(y * y + 4 * tau).sqrt() for y in vec]

        def show(value):
            return {"mid": float(value.mid()), "rad": float(value.rad())}

        row = {**meta, "kind": "picard", "arithmetic": "interval", "prec_bits": args.prec,
               "tau": str(tau_q), "checks": checks}
        # structure of K
        row["K00_plus_1_over_n_contains_0"] = bool((lam[0] / n + arb(1) / n).contains(0))
        row["max_abs_lambda_upper_minus_sqrt_q"] = float(
            max((abs(lam_k) - arb(q).sqrt()).upper() for lam_k in lam[1:]))
        # Picard updates
        vec = [arb(0)] * n
        marks, identity_radius, identity_ok = [], 0.0, True
        vee = [arb(0)] * n          # V_t = sqrt(n) v^(t), exact recurrence of the draft
        wmodel = [arb(0)] * n       # W_t, bulk model
        dist = []
        for step in range(1, args.steps + 1):
            a_t = vec[0]
            b_t = (4 + a_t * a_t).sqrt() - (a_t * a_t + 4 * tau / n).sqrt()
            new = k_apply(big_phi(vec))
            # the draft's exact bulk recurrence, including the exceptional coordinate
            act = small_phi(vee)
            kv = k_apply(act)
            vee_new = [b_t * xs[j] + kv[j] for j in range(n)]
            a_new = sum((xs[j] * act[j] for j in range(n)), arb(0)) / n - b_t / n
            for j in range(n):
                diff = vee_new[j] - arb(n).sqrt() * new[j]
                identity_ok = identity_ok and bool(diff.contains(0))
                identity_radius = max(identity_radius, float(abs(diff).upper()))
            diff = a_new - new[0]
            identity_ok = identity_ok and bool(diff.contains(0))
            identity_radius = max(identity_radius, float(abs(diff).upper()))
            kw = k_apply(small_phi(wmodel))
            wmodel = [2 * xs[j] + kw[j] for j in range(n)]
            vec, vee = new, vee_new
            marks.append(show(vec[0]))
            sq = sum(((vee[j] - wmodel[j]) ** 2 for j in range(n)), arb(0)) / n
            dist.append(show(sq.sqrt()))
        row["v_t_0"] = marks
        row["bulk_recurrence_identity_holds"] = identity_ok
        row["bulk_recurrence_identity_max_abs_upper"] = identity_radius
        row["dist_V_W_normalized_l2"] = dist
        # closed forms of research/smoothing.md for t = 1, 2
        first = -2 * (1 - (tau / n).sqrt()) / n
        vec1 = k_apply(big_phi([arb(0)] * n))
        row["v1_closed_form_overlaps"] = bool(first.overlaps(vec1[0]))
        avar = 1 - (tau / n).sqrt()
        second = -((4 + vec1[0] * vec1[0]).sqrt()) / n + arb(2) / n * sum(
            (xs[kk] * (avar * avar * xs[kk] * xs[kk] + tau).sqrt() for kk in range(1, n)), arb(0))
        vec2 = k_apply(big_phi(vec1))
        row["v2_closed_form_overlaps"] = bool(second.overlaps(vec2[0]))
        # averaged iteration
        zed, zmarks = [arb(0)] * n, []
        for step in range(1, args.steps + 1):
            kz = k_apply(big_phi(zed))
            zed = [(zed[j] + kz[j]) / 2 for j in range(n)]
            zmarks.append(show(zed[0]))
        row["z_t_0"] = zmarks
        # the repository's floating iteration must fall inside the enclosures
        _, metrics = repo_smoothing.smoothing(sign, float(tau_q), 0.0, 3)
        early = [float(m) for m in metrics[:3]]
        row["smoothing_py_first_three_markers"] = early
        row["smoothing_py_inside_enclosure_1e-12"] = all(
            abs(early[i] - marks[i]["mid"]) <= marks[i]["rad"] + 1e-12 for i in range(3))
        print(json.dumps(row))
        sys.stdout.flush()


# ----------------------------------------------------------------------------
# floating ladders
# ----------------------------------------------------------------------------

def float_setup(sign, tau):
    n = len(sign)
    half = n // 2 + 1
    sf = sign.astype(float)
    weights = np.full(n, 4 * tau / n)
    weights[0] = 4.0

    def k_op(v):
        return np.fft.irfft(sf[:half] * np.fft.rfft(v), n)

    x = np.fft.fft(sf).real / sqrt(n)
    return n, k_op, weights, x


def cmd_ladder(args):
    tau = float(Fraction(args.tau))
    depths = [2, 8, 32, 128, 512]
    for text in args.orders:
        t0 = time.time()
        meta, sign, checks = checked_sign(text)
        n, k_op, weights, x = float_setup(sign, tau)
        rootn = sqrt(n)
        phi = lambda y: np.sqrt(y * y + 4 * tau)
        # Picard, with the bulk model alongside
        vec, wmodel = np.zeros(n), np.zeros(n)
        marks, dist, odd_w, odd_bulk = [], [], [], []
        for step in range(1, args.steps + 1):
            odd_w.append(float(np.mean(x * phi(wmodel))))
            vec = k_op(np.sqrt(vec * vec + weights))
            wmodel = 2 * x + k_op(phi(wmodel))
            marks.append(float(vec[0]))
            dist.append(float(np.sqrt(np.mean((rootn * vec - wmodel) ** 2))))
            odd_bulk.append(float(np.mean(np.arcsinh(rootn * vec[1:] / (2 * sqrt(tau))))))
        # averaged iteration
        zed = np.zeros(n)
        zmarks, hbar_bulk, acc_bulk = {}, {}, 0.0
        for step in range(1, max(depths) + 1):
            acc_bulk += tau * float(np.mean(np.arcsinh(rootn * zed[1:] / (2 * sqrt(tau))))) * (n - 1) / n
            zed = (zed + k_op(np.sqrt(zed * zed + weights))) / 2
            if step in depths:
                zmarks[str(step)] = float(zed[0])
                hbar_bulk[str(step)] = acc_bulk / step
        row = {**meta, "kind": "ladder", "arithmetic": "floating", "tau": tau, "checks": checks,
               "sqrt_n_times_v_t_0": [rootn * m for m in marks],
               "max_sqrt_n_abs_v_t_0": rootn * max(abs(m) for m in marks),
               "dist_V_W_normalized_l2": dist,
               "sqrt_n_times_mean_x_phi_W_t": [rootn * v for v in odd_w],
               "sqrt_n_times_bulk_mean_arsinh_V_t": [rootn * v for v in odd_bulk],
               "sqrt_n_times_z_T_0": {key: rootn * val for key, val in zmarks.items()},
               "sqrt_n_times_Hbar_T_bulk_part": {key: rootn * val for key, val in hbar_bulk.items()},
               "seconds": round(time.time() - t0, 2)}
        print(json.dumps(row))
        sys.stdout.flush()


def cmd_deep(args):
    tau = float(Fraction(args.tau))
    for text in args.orders:
        meta, sign, checks = checked_sign(text)
        n, k_op, weights, x = float_setup(sign, tau)
        wsum = 1 + (n - 1) * tau / n
        zed = np.zeros(n)
        worst_identity, worst_ratio = 0.0, 0.0
        for step in range(args.depth):
            feedback = np.sqrt(zed * zed + weights)
            image = k_op(feedback)
            resid = zed - image
            s_t = feedback.sum() / sqrt(n)
            new = (zed + image) / 2
            predicted = zed @ zed + 2 * wsum - 0.5 * s_t ** 2 - 0.25 * (resid @ resid)
            worst_identity = max(worst_identity, abs(new @ new - predicted))
            bound = 2 * (1 + sqrt(2)) * sqrt(wsum) * (step + 1) ** -0.25
            worst_ratio = max(worst_ratio, float(np.linalg.norm(resid)) / bound)
            zed = new
        resid = zed - k_op(np.sqrt(zed * zed + weights))
        print(json.dumps({**meta, "kind": "deep", "arithmetic": "floating", "tau": tau,
                          "depth": args.depth, "z_T_0": float(zed[0]),
                          "residual_l2": float(np.linalg.norm(resid)),
                          "z_T_l2": float(np.linalg.norm(zed)),
                          "sqrt_n_max_abs_bulk": float(sqrt(n) * np.abs(zed[1:]).max()),
                          "norm_identity_max_abs_error": worst_identity,
                          "max_residual_over_draft_bound": worst_ratio}))
        sys.stdout.flush()


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    w = sub.add_parser("words")
    w.add_argument("orders", nargs="+")
    w.add_argument("--exact-n", type=int, default=6000, help="largest n treated in exact integers")
    w.set_defaults(func=cmd_words)
    pc = sub.add_parser("picard")
    pc.add_argument("orders", nargs="+")
    pc.add_argument("--tau", default="1/20")
    pc.add_argument("--steps", type=int, default=5)
    pc.add_argument("--prec", type=int, default=256)
    pc.add_argument("--max-n", type=int, default=200)
    pc.set_defaults(func=cmd_picard)
    ld = sub.add_parser("ladder")
    ld.add_argument("orders", nargs="+")
    ld.add_argument("--tau", default="0.05")
    ld.add_argument("--steps", type=int, default=8)
    ld.set_defaults(func=cmd_ladder)
    dp = sub.add_parser("deep")
    dp.add_argument("orders", nargs="+")
    dp.add_argument("--tau", default="0.05")
    dp.add_argument("--depth", type=int, default=1024)
    dp.set_defaults(func=cmd_deep)
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
