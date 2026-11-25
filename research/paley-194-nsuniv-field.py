"""Round 194 (ns-universality-certified): Paley sign sequences over F_{p^k}.

Two independent constructions of s(j) = chi(1 - g^(2j)), j in Z/n, n = (q-1)/2:

  A. F_p[x]/(f) with f the lexicographically first monic degree-k polynomial for
     which x is a primitive element (checked by walking the full cycle of x:
     q-1 distinct nonzero powers before returning to 1 forces f irreducible and
     x of order q-1).  chi is read off the discrete-log table (chi = (-1)^log).
  B. F_p[x]/(h) with h the lexicographically LAST monic irreducible polynomial
     (Rabin's test), generator found by the order test over the prime divisors of
     q-1, chi computed by Euler's criterion y^((q-1)/2) with batched polynomial
     arithmetic.  No log table and no code shared with A.

Any two constructions must agree up to a multiplier: s_B(j) = s_A(u j) for some
unit u of Z/n (u = discrete log of the B-generator transported to A, mod n).
That relabelling is an automorphism of the circulant LP, so it preserves theta.

Library module (imported by the other paley-194-nsuniv-* scripts by path).
Run directly for self-checks:  .venv/bin/python -B research/paley-194-nsuniv-field.py 5^3 7^2
"""

import itertools
import sys
from math import gcd, isqrt

import numpy as np


def prime_divisors(m):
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


def is_prime(m):
    return m >= 2 and all(m % d for d in range(2, isqrt(m) + 1))


# ---------------------------------------------------------------- construction A

def construction_a(p, k):
    """Return (f, exp_table, log_table) with exp_table[e] = x^e encoded base p."""
    q = p ** k
    weights = [p ** i for i in range(k)]
    for tail in itertools.product(range(p), repeat=k):
        f = list(tail)  # f = x^k + sum f[i] x^i, low degree first
        if f[0] == 0:
            continue
        exp = np.empty(q - 1, dtype=np.int64)
        log = np.full(q, -1, dtype=np.int64)
        c = [1] + [0] * (k - 1)
        ok = True
        for e in range(q - 1):
            code = sum(ci * w for ci, w in zip(c, weights))
            if log[code] != -1:
                ok = False
                break
            log[code] = e
            exp[e] = code
            top = c[-1]
            c = [0] + c[:-1]
            if top:
                c = [(ci - top * fi) % p for ci, fi in zip(c, f)]
        if ok and c == [1] + [0] * (k - 1):
            return f, exp, log
    raise RuntimeError("no primitive polynomial found")


def sign_a(p, k):
    q = p ** k
    n = (q - 1) // 2
    f, exp, log = construction_a(p, k)
    digits = (exp[0:q - 1:2, None] // np.array([p ** i for i in range(k)])) % p  # g^(2j)
    diff = (-digits) % p
    diff[:, 0] = (1 - digits[:, 0]) % p
    codes = diff @ np.array([p ** i for i in range(k)], dtype=np.int64)
    s = np.zeros(n, dtype=np.int8)
    nz = codes != 0
    s[nz] = np.where(log[codes[nz]] % 2 == 0, 1, -1)
    assert not nz[0] and nz[1:].all()
    return s, {"modulus_low_first": f, "generator": "x"}


# ---------------------------------------------------------------- construction B

def poly_mulmod_batch(a, b, h, p):
    """Rows of a, b are polynomials (low degree first, length k) mod monic h."""
    k = len(h)
    prod = np.zeros((a.shape[0], 2 * k - 1), dtype=np.int64)
    for i in range(k):
        prod[:, i:i + k] += a[:, i:i + 1] * b
    prod %= p
    for d in range(2 * k - 2, k - 1, -1):
        top = prod[:, d].copy()
        prod[:, d] = 0
        for j in range(k):
            prod[:, d - k + j] = (prod[:, d - k + j] - top * h[j]) % p
    return prod[:, :k] % p


def poly_powmod_batch(a, e, h, p):
    k = len(h)
    result = np.zeros_like(a)
    result[:, 0] = 1
    base = a.copy()
    while e:
        if e & 1:
            result = poly_mulmod_batch(result, base, h, p)
        base = poly_mulmod_batch(base, base, h, p)
        e >>= 1
    return result


def _trim(v):
    v = [c for c in v]
    while v and v[-1] == 0:
        v.pop()
    return v


def _polymod(a, m, p):
    a = _trim(a)
    m = _trim(m)
    inv = pow(m[-1], p - 2, p)
    while len(a) >= len(m):
        c = a[-1] * inv % p
        shift = len(a) - len(m)
        for i, mi in enumerate(m):
            a[shift + i] = (a[shift + i] - c * mi) % p
        a = _trim(a)
    return a


def _polygcd(a, b, p):
    a, b = _trim(a), _trim(b)
    while b:
        a, b = b, _polymod(a, b, p)
    return a


def _x_power_mod(e, h, p):
    """x^e mod monic h (full-degree list, low first), single polynomial."""
    k = len(h)
    hh = np.array(h, dtype=np.int64)
    x = np.zeros((1, k), dtype=np.int64)
    if k == 1:
        x[0, 0] = (-h[0]) % p
    else:
        x[0, 1] = 1
    return [int(c) for c in poly_powmod_batch(x, e, hh, p)[0]]


def rabin_irreducible(h, p):
    """Rabin's test for monic h = x^k + sum h[i] x^i."""
    k = len(h)
    full = list(h) + [1]
    xpk = _x_power_mod(p ** k, h, p)
    xx = [0, 1] + [0] * max(0, k - 2) if k > 1 else [(-h[0]) % p]
    if _trim([(a - b) % p for a, b in zip(xpk, xx[:k] + [0] * (k - len(xx)))]):
        return False
    for r in prime_divisors(k):
        t = _x_power_mod(p ** (k // r), h, p)
        t = (t + [0] * k)[:k]
        t[1 if k > 1 else 0] = (t[1 if k > 1 else 0] - 1) % p
        g = _polygcd(full, t, p)
        if len(g) != 1:
            return False
    return True


def construction_b(p, k):
    q = p ** k
    for tail in itertools.product(range(p - 1, -1, -1), repeat=k):
        h = list(reversed(tail))  # lexicographically last first
        if h[0] == 0:
            continue
        if k == 1 or rabin_irreducible(h, p):
            break
    hh = np.array(h, dtype=np.int64)
    divisors = prime_divisors(q - 1)
    for cand in itertools.product(range(p), repeat=k):
        g = np.array([cand], dtype=np.int64)
        if not g.any():
            continue
        if all((poly_powmod_batch(g, (q - 1) // r, hh, p)[0] != np.eye(1, k, 0, dtype=np.int64)[0]).any()
               for r in divisors):
            return h, g[0]
    raise RuntimeError("no generator")


def sign_b(p, k):
    q = p ** k
    n = (q - 1) // 2
    h, g = construction_b(p, k)
    hh = np.array(h, dtype=np.int64)
    g2 = poly_mulmod_batch(g[None, :], g[None, :], hh, p)
    # powers g^(2j) for j < n, built in blocks by repeated multiplication
    powers = np.zeros((n, k), dtype=np.int64)
    powers[0, 0] = 1
    block = 1
    while block < n:
        step = poly_powmod_batch(g2, block, hh, p)  # g^(2*block)
        m = min(block, n - block)
        powers[block:block + m] = poly_mulmod_batch(powers[:m], np.repeat(step, m, axis=0), hh, p)
        block *= 2
    diff = (-powers) % p
    diff[:, 0] = (1 - powers[:, 0]) % p
    s = np.zeros(n, dtype=np.int8)
    nz = diff.any(axis=1)
    euler = poly_powmod_batch(diff[nz], (q - 1) // 2, hh, p)
    one = np.zeros(k, dtype=np.int64)
    one[0] = 1
    minus_one = np.zeros(k, dtype=np.int64)
    minus_one[0] = p - 1
    is_one = (euler == one).all(axis=1)
    is_minus = (euler == minus_one).all(axis=1)
    assert (is_one | is_minus).all(), "Euler criterion did not return +-1"
    s[nz] = np.where(is_one, 1, -1)
    assert not nz[0] and nz[1:].all()
    return s, {"modulus_low_first": h, "generator_low_first": [int(c) for c in g]}


# ---------------------------------------------------------------- checks

def find_multiplier(s_a, s_b):
    """Smallest unit u of Z/n with s_b(j) = s_a(u j mod n) for all j, or None."""
    n = len(s_a)
    j = np.arange(n)
    for u in range(1, n):
        if gcd(u, n) != 1:
            continue
        if s_a[(u * 17) % n] != s_b[17 % n]:
            continue
        if np.array_equal(s_a[(u * j) % n], s_b):
            return u
    return None


def basic_checks(s, q):
    """Exact checks valid for every odd q = 1 mod 4 (see report)."""
    n = len(s)
    j = np.arange(n)
    out = {
        "symmetric": bool(np.array_equal(s, s[(-j) % n])),
        "s0_zero": int(s[0]) == 0,
        "count_plus": int((s == 1).sum()),
        "count_minus": int((s == -1).sum()),
        "sum_s": int(s.astype(np.int64).sum()),
    }
    lam = np.fft.fft(s.astype(float)).real
    out["lambda0"] = float(lam[0])
    out["max_abs_lambda_over_sqrt_q"] = float(np.max(np.abs(lam[1:])) / np.sqrt(q))
    return out


def parse_order(text):
    p, k = (int(t) for t in text.split("^")) if "^" in text else (int(text), 1)
    if not is_prime(p) or k < 1:
        raise ValueError(f"expected prime^k, got {text}")
    return p, k


if __name__ == "__main__":
    import json
    for arg in sys.argv[1:]:
        p, k = parse_order(arg)
        q = p ** k
        sa, ia = sign_a(p, k)
        sb, ib = sign_b(p, k)
        rec = {"order": arg, "q": q, "n": len(sa), "construction_a": ia, "construction_b": ib,
               "multiplier_b_from_a": find_multiplier(sa, sb), **basic_checks(sa, q)}
        if k == 1:
            sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
            from theta import paley_sign
            rec["multiplier_theta_py_from_a"] = find_multiplier(sa, paley_sign(p).astype(np.int8))
        print(json.dumps(rec), flush=True)
