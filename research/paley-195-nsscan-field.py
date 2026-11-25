"""Round 195 (ns-regime-scan): Paley sign arrays over F_{p^k}, fast exact construction.

Construction A' (this file) reproduces construction A of paley-194-nsuniv-field.py with
vectorised arithmetic, so that it reaches q ~ 2*10^6:

  * candidate moduli f = x^k + sum f[i] x^i are scanned in exactly the order of
    construction A (itertools.product over the low-first coefficient tuple, f[0] != 0);
  * the first f for which x has multiplicative order q-1 in F_p[x]/(f) is taken.
    The test is x^(q-1) = 1 and x^((q-1)/r) != 1 for every prime r | q-1.  If f were
    reducible, the unit group of F_p[x]/(f) would have fewer than q-1 elements, so the
    test certifies at once that f is irreducible and x is primitive;
  * the power table x^0, ..., x^(q-2) is built by doubling (powers[b:2b] = powers[:b] x^b)
    and then checked to be a permutation of the q-1 nonzero residues (the certificate
    used by construction A, re-done on the final table);
  * s(j) = chi(1 - x^(2j)), chi = (-1)^log from the table.

At every order where both run, A' must equal construction A exactly (same modulus, same
generator, same array); `--compare-a` checks this.  Construction B of the Round 194 file
(last irreducible modulus, Euler's criterion, no log table) is used unchanged as the
independent cross-check, with a fast multiplier search.

Library module (imported by the other paley-195-nsscan-* scripts by path).
Self-check:  .venv/bin/python -B research/paley-195-nsscan-field.py [--compare-a] [--b] 53^3 7^4
Output: one JSON line per order.
"""

import hashlib
import importlib.util
import itertools
import json
import sys
import time
from math import gcd
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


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
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


def parse_order(text):
    p, k = (int(t) for t in text.split("^")) if "^" in text else (int(text), 1)
    if not is_prime(p) or k < 1:
        raise ValueError(f"expected prime^k, got {text}")
    return p, k


def mulmod(a, b, f, p):
    """Rows of a, b: polynomials of degree < k (low first) modulo monic x^k + sum f[i] x^i."""
    k = len(f)
    a = np.asarray(a, dtype=np.int64)
    b = np.asarray(b, dtype=np.int64)
    rows = max(a.shape[0], b.shape[0])
    prod = np.zeros((rows, 2 * k - 1), dtype=np.int64)
    for i in range(k):
        for j in range(k):
            prod[:, i + j] += a[:, i] * b[:, j]
    prod %= p
    for d in range(2 * k - 2, k - 1, -1):
        top = prod[:, d]
        for i in range(k):
            if f[i]:
                prod[:, d - k + i] -= top * f[i]
        prod[:, d - k:d] %= p
    return prod[:, :k] % p


def powmod(a, e, f, p):
    k = len(f)
    result = np.zeros((a.shape[0], k), dtype=np.int64)
    result[:, 0] = 1
    base = a.copy()
    while e:
        if e & 1:
            result = mulmod(result, base, f, p)
        base = mulmod(base, base, f, p)
        e >>= 1
    return result


def x_poly(k, f, p):
    x = np.zeros((1, k), dtype=np.int64)
    if k == 1:
        x[0, 0] = (-f[0]) % p
    else:
        x[0, 1] = 1
    return x


def is_one(v):
    return v[0, 0] == 1 and not v[0, 1:].any()


def first_primitive_modulus(p, k):
    q = p ** k
    rs = prime_divisors(q - 1)
    for tail in itertools.product(range(p), repeat=k):
        f = list(tail)
        if f[0] == 0:
            continue
        x = x_poly(k, f, p)
        if not is_one(powmod(x, q - 1, f, p)):
            continue
        if all(not is_one(powmod(x, (q - 1) // r, f, p)) for r in rs):
            return f
    raise RuntimeError("no primitive modulus")


def power_table(p, k, f):
    """powers[e] = x^e for 0 <= e < q-1 (rows, low first), by doubling."""
    q = p ** k
    N = q - 1
    powers = np.zeros((N, k), dtype=np.int64)
    powers[0, 0] = 1
    x = x_poly(k, f, p)
    block = 1
    step = x.copy()  # x^block
    while block < N:
        m = min(block, N - block)
        powers[block:block + m] = mulmod(powers[:m], np.repeat(step, m, axis=0), f, p)
        step = mulmod(step, step, f, p)
        block *= 2
    return powers


def sign_a_fast(p, k):
    q = p ** k
    n = (q - 1) // 2
    f = first_primitive_modulus(p, k)
    powers = power_table(p, k, f)
    weights = np.array([p ** i for i in range(k)], dtype=np.int64)
    codes = powers @ weights
    # certificate of construction A, re-done on the table: q-1 distinct nonzero residues,
    # and x * x^(q-2) = 1
    log = np.full(q, -1, dtype=np.int64)
    log[codes] = np.arange(q - 1)
    assert (codes != 0).all() and (log[1:] >= 0).all() and log[0] == -1, "table is not a permutation"
    last = mulmod(powers[q - 2:q - 1], x_poly(k, f, p), f, p)
    assert is_one(last), "x^(q-1) != 1"
    sq = powers[0:q - 1:2]  # x^(2j), j < n
    diff = (-sq) % p
    diff[:, 0] = (1 - sq[:, 0]) % p
    dcodes = diff @ weights
    s = np.zeros(n, dtype=np.int8)
    nz = dcodes != 0
    assert not nz[0] and nz[1:].all()
    s[nz] = np.where(log[dcodes[nz]] % 2 == 0, 1, -1)
    return s, {"modulus_low_first": [int(c) for c in f], "generator": "x"}


def sign_array(order):
    """Sign array used by the Round 195 scan (construction A')."""
    p, k = parse_order(order)
    return sign_a_fast(p, k)[0]


def sign_sha256(s):
    return hashlib.sha256(np.ascontiguousarray(s, dtype=np.int8).tobytes()).hexdigest()


def find_multiplier_fast(s_a, s_b):
    """A unit u of Z/n with s_b(j) = s_a(u j mod n) for all j, or None."""
    n = len(s_a)
    cand = np.arange(1, n, dtype=np.int64)
    cand = cand[np.gcd(cand, n) == 1]
    j = 1
    while len(cand) > 8 and j < n:
        cand = cand[s_a[(cand * j) % n] == s_b[j]]
        j += 1
    jj = np.arange(n, dtype=np.int64)
    for u in cand:
        if np.array_equal(s_a[(int(u) * jj) % n], s_b):
            return int(u)
    return None


def basic_checks(s, q):
    n = len(s)
    j = np.arange(n)
    out = {
        "symmetric": bool(np.array_equal(s, s[(-j) % n])),
        "s0_zero": int(s[0]) == 0,
        "count_plus": int((s == 1).sum()),
        "count_minus": int((s == -1).sum()),
        "sum_s": int(s.astype(np.int64).sum()),
    }
    out["exact_identities_hold"] = bool(out["symmetric"] and out["s0_zero"]
                                        and out["count_plus"] == (n - 2) // 2
                                        and out["count_minus"] == n // 2 and out["sum_s"] == -1)
    lam = np.fft.rfft(s.astype(float)).real
    out["float_lambda0"] = float(lam[0])
    out["float_max_abs_lambda_over_sqrt_q"] = float(np.max(np.abs(lam[1:])) / np.sqrt(q))
    return out


def load_r194_field():
    spec = importlib.util.spec_from_file_location("nsfield194", ROOT / "research" / "paley-194-nsuniv-field.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


if __name__ == "__main__":
    args = sys.argv[1:]
    compare_a = "--compare-a" in args
    do_b = "--b" in args
    orders = [a for a in args if not a.startswith("--")]
    F194 = load_r194_field() if (compare_a or do_b) else None
    for arg in orders:
        p, k = parse_order(arg)
        q = p ** k
        t0 = time.time()
        sa, ia = sign_a_fast(p, k)
        rec = {"order": arg, "q": q, "n": len(sa), "construction_a_prime": ia,
               "sign_sha256": sign_sha256(sa), "seconds_a_prime": round(time.time() - t0, 2)}
        rec.update(basic_checks(sa, q))
        if compare_a:
            t1 = time.time()
            s194, i194 = F194.sign_a(p, k)
            rec["equals_r194_construction_a"] = bool(np.array_equal(sa, s194)
                                                     and i194["modulus_low_first"] == ia["modulus_low_first"])
            rec["seconds_r194_a"] = round(time.time() - t1, 2)
        if do_b:
            t1 = time.time()
            sb, ib = F194.sign_b(p, k)
            rec["construction_b"] = {"modulus_low_first": [int(c) for c in ib["modulus_low_first"]],
                                     "generator_low_first": ib["generator_low_first"]}
            rec["multiplier_b_from_a_prime"] = find_multiplier_fast(sa, sb)
            rec["seconds_b"] = round(time.time() - t1, 2)
        print(json.dumps(rec), flush=True)
