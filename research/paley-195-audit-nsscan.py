"""Round 195 audit of the call ns-regime-scan: independent field rebuild and witness re-check.

For each order p^k given on the command line:

 1. FIELD.  Build F_q = F_p[y]/(h) with MY OWN modulus h: monic polynomials of degree k are
    drawn with random.Random(195000 + q) until y is primitive (order test in my own
    pure-Python polynomial arithmetic).  The full power table of y is built by repeated
    multiplication by y (shift and reduce) and checked to be a permutation of the q-1
    nonzero elements.  The modulus f_A recorded by the call (read from its field-checks
    file, or passed with --modulus) is then treated as a polynomial over my field: all its
    roots are found by evaluating f_A at every element (vectorised).  Checks: exactly k
    roots, each rho = y^e with gcd(e, q-1) = 1 (so f_A is irreducible with primitive
    roots).  Sign array s(j) = chi(1 - rho^(2j)), chi from the parity of my log table;
    chi is also checked by Euler's criterion on 200 random elements with my own
    square-and-multiply.  The SHA-256 of the int8 array is compared with the one stored
    in the call's witness files.  Nothing of the call's code is imported.
 2. WITNESS.  For each witness file of the order: a_0 = 10^12, the row vanishes off the
    support {s = side} of MY sign array, and the DFT of the mirrored integer row is
    computed with numpy float64 (a different code path from python-flint's acb.dft).
    Reported: min_k>=1 Re A(k), a crude a priori error allowance
    64 * 2^-53 * ceil(log2 n) * sum|a| (not interval arithmetic), and whether
    min - allowance > 0, in which case the row is feasible with repair 0 and the bound is
    sum(a)/10^12 exactly; this fraction is compared with the stored one.  At the argmin
    frequency and three others the coefficient is re-evaluated as a direct cosine sum in
    ball arithmetic (python-flint arb, 128 bits), which is rigorous for those frequencies.
    With --flint the full interval DFT is also redone (same library as the call).
 3. For squares q = r^2: does [L_+, n/L_-] contain r-1 and [L_-, n/L_+] contain (r+1)/2?

Usage:  .venv/bin/python -B research/paley-195-audit-nsscan.py 61^3 73^3 5^9 3^8 19^2 [--flint]
Output: one JSON line per order.
"""

import glob
import hashlib
import json
import random
import sys
import time
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCALE = 10**12


def prime_factors(m):
    fs, d = [], 2
    while d * d <= m:
        if m % d == 0:
            fs.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fs.append(m)
    return fs


def pmul(a, b, h, p):
    """Polynomials as lists (low first) modulo monic y^k + sum h[i] y^i over F_p."""
    k = len(h)
    prod = [0] * (2 * k - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                prod[i + j] += ai * bj
    for d in range(2 * k - 2, k - 1, -1):
        c = prod[d] % p
        if c:
            for i in range(k):
                prod[d - k + i] -= c * h[i]
    return [c % p for c in prod[:k]]


def ppow(a, e, h, p):
    k = len(h)
    res = [1] + [0] * (k - 1)
    base = a[:]
    while e:
        if e & 1:
            res = pmul(res, base, h, p)
        base = pmul(base, base, h, p)
        e >>= 1
    return res


def my_modulus(p, k, avoid):
    q = p ** k
    rs = prime_factors(q - 1)
    rng = random.Random(195000 + q)
    one = [1] + [0] * (k - 1)
    y = [0, 1] + [0] * (k - 2)
    tries = 0
    while True:
        tries += 1
        h = [rng.randrange(p) for _ in range(k)]
        if h[0] == 0 or h == list(avoid):
            continue
        if ppow(y, q - 1, h, p) != one:
            continue
        if all(ppow(y, (q - 1) // r, h, p) != one for r in rs):
            return h, tries


def power_table(p, k, h):
    """digits[e] = coefficient vector of y^e, 0 <= e < q-1, by shift and reduce."""
    q = p ** k
    N = q - 1
    red = [[(-c * hi) % p for hi in h] for c in range(p)]
    digits = np.zeros((N, k), dtype=np.int16)
    cur = [1] + [0] * (k - 1)
    for e in range(N):
        digits[e] = cur
        c = cur[-1]
        r = red[c]
        cur = [r[0]] + [(cur[i - 1] + r[i]) % p for i in range(1, k)]
    assert cur == [1] + [0] * (k - 1), "y^(q-1) != 1"
    return digits


def rebuild_sign(p, k, f_a):
    q = p ** k
    n = (q - 1) // 2
    N = q - 1
    h, tries = my_modulus(p, k, f_a)
    digits = power_table(p, k, h).astype(np.int64)
    weights = np.array([p ** i for i in range(k)], dtype=np.int64)
    codes = digits @ weights
    log = np.full(q, -1, dtype=np.int64)
    log[codes] = np.arange(N)
    assert (codes != 0).all() and (log[1:] >= 0).all(), "power table is not a permutation"
    # roots of f_A(x) = x^k + sum f_a[i] x^i among the elements y^e
    e = np.arange(N, dtype=np.int64)
    val = digits[(k * e) % N].copy()
    for i, c in enumerate(f_a):
        if c:
            val += c * digits[(i * e) % N]
    val %= p
    roots = np.nonzero(~val.any(axis=1))[0]
    info = {"my_modulus_low_first": h, "my_modulus_tries": tries,
            "roots_of_call_modulus_as_exponents": [int(r) for r in roots[:12]],
            "number_of_roots": int(len(roots)),
            "roots_primitive": bool(all(gcd(int(r), N) == 1 for r in roots))}
    assert len(roots) == k and info["roots_primitive"]
    signs = []
    for r in roots:
        idx = (2 * int(r) * np.arange(n, dtype=np.int64)) % N
        d = (-digits[idx]) % p
        d[:, 0] = (1 - digits[idx][:, 0]) % p
        dc = d @ weights
        s = np.zeros(n, dtype=np.int8)
        nz = dc != 0
        assert not nz[0] and nz[1:].all()
        s[nz] = np.where(log[dc[nz]] % 2 == 0, 1, -1)
        signs.append(s)
    info["conjugate_roots_give_same_array"] = bool(all(np.array_equal(signs[0], s) for s in signs))
    # Euler criterion spot check of chi = parity of log
    rng = random.Random(7)
    ok = True
    one = [1] + [0] * (k - 1)
    minus_one = [p - 1] + [0] * (k - 1)
    for _ in range(200):
        ee = rng.randrange(N)
        v = ppow([int(c) for c in digits[ee]], (q - 1) // 2, h, p)
        ok = ok and (v == (one if ee % 2 == 0 else minus_one))
    info["euler_criterion_200_samples"] = bool(ok)
    return signs[0], info


def sha(s):
    return hashlib.sha256(np.ascontiguousarray(s, dtype=np.int8).tobytes()).hexdigest()


def call_modulus(order):
    for name in ("new", "old"):
        path = ROOT / "research" / f"paley-195-nsscan-field-checks-{name}.jsonl"
        for line in path.read_text().splitlines():
            rec = json.loads(line)
            if rec["order"] == order:
                return rec["construction_a_prime"]["modulus_low_first"], rec["sign_sha256"]
    raise KeyError(order)


def check_row(sign, side, half, use_flint):
    from flint import arb, ctx

    n = len(sign)
    half = [int(v) for v in half]
    out = {"a0_ok": half[0] == SCALE and len(half) == n // 2 + 1}
    hs = np.array(half[1:], dtype=np.int64)
    out["off_support_entries"] = int(np.count_nonzero((hs != 0) & (sign[1:n // 2 + 1] != side)))
    full = half + half[-2:0:-1]
    assert len(full) == n
    total = sum(full)
    spec = np.fft.rfft(np.array(full, dtype=np.float64)).real
    kmin = int(np.argmin(spec[1:n // 2 + 1])) + 1
    allowance = 64 * 2.0 ** -53 * (n - 1).bit_length() * float(sum(abs(v) for v in full))
    out["float_min_spectrum"] = float(spec[kmin])
    out["float_argmin"] = kmin
    out["float_error_allowance"] = allowance
    out["float_dc_minus_exact_sum"] = float(spec[0] - total)
    out["float_min_minus_allowance_positive"] = bool(spec[kmin] - allowance > 0)
    ctx.prec = 128
    balls = {}
    two_pi_n = 2 * arb.pi() / n
    for kk in sorted({kmin, 1, n // 2, max(1, n // 3)}):
        acc = arb(0)
        # direct cosine sum over the nonzero entries of the half row
        acc += half[0]
        for j in range(1, n // 2 + 1):
            a = half[j]
            if a:
                mult = 1 if 2 * j == n else 2
                acc += mult * a * (two_pi_n * ((j * kk) % n)).cos()
        balls[kk] = [float(acc.lower()), float(spec[kk])]
    out["arb_direct_lower_vs_float"] = balls
    out["arb_lower_at_argmin_positive"] = bool(balls[kmin][0] > 0)
    if use_flint:
        from flint import acb
        ctx.prec = 160
        sp = acb.dft([acb(v) for v in full])
        ml = min(sp[i].real.lower() for i in range(1, n // 2 + 1))
        out["flint_min_lower"] = float(ml)
        out["flint_repair"] = max(0, -int(ml.floor().unique_fmpz()))
    out["bound_if_repair_0"] = f"{Fraction(total, SCALE).numerator}/{Fraction(total, SCALE).denominator}"
    return out, Fraction(total, SCALE)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    use_flint = "--flint" in sys.argv
    for order in args:
        t0 = time.time()
        p, k = (int(t) for t in order.split("^"))
        q = p ** k
        n = (q - 1) // 2
        f_a, sha_checks = call_modulus(order)
        sign, info = rebuild_sign(p, k, f_a)
        rec = {"order": order, "q": q, "n": n, "call_modulus_low_first": f_a, **info,
               "my_sign_sha256": sha(sign), "equals_sha_in_field_checks": sha(sign) == sha_checks,
               "seconds_field": round(time.time() - t0, 1), "witnesses": []}
        j = np.arange(n)
        rec["identities"] = {"symmetric": bool(np.array_equal(sign, sign[(-j) % n])),
                             "count_plus": int((sign == 1).sum()), "count_minus": int((sign == -1).sum()),
                             "expected_plus": (n - 2) // 2, "expected_minus": n // 2}
        tag = order.replace("^", "_")
        for path in sorted(glob.glob(str(ROOT / "research" / f"paley-195-nsscan-witness-{tag}-tau*.npz"))):
            z = np.load(path)
            w = {"file": Path(path).name, "tau": float(z["tau"]),
                 "sha_matches_my_sign": str(z["sign_sha256"]) == sha(sign) and int(z["n"]) == n}
            bounds = {}
            for side, key in ((1, "plus"), (-1, "minus")):
                out, val = check_row(sign, side, z[f"{key}_half"], use_flint)
                stored = Fraction(str(z[f"{key}_lower"]))
                out["stored_equals_sum_over_scale"] = stored == val
                out["stored_le_recomputed"] = stored <= val
                bounds[key] = val
                w[key] = out
            lp, lm = bounds["plus"], bounds["minus"]
            w["theta_plus_enclosure"] = [float(lp), float(Fraction(n) / lm)]
            w["theta_minus_enclosure"] = [float(lm), float(Fraction(n) / lp)]
            s_lo = Fraction(isqrt(n * 10**40), 10**20)
            w["delta_enclosure"] = [float(lp - s_lo - Fraction(1, 10**20)), float(Fraction(n) / lm - s_lo)]
            if k % 2 == 0:
                r = p ** (k // 2)
                w["square_control"] = {"r": r, "r_mod_4": r % 4,
                                       "plus_contains_r_minus_1": bool(lp <= r - 1 <= Fraction(n) / lm),
                                       "minus_contains_(r+1)/2": bool(lm <= Fraction(r + 1, 2) <= Fraction(n) / lp)}
            w["pass"] = bool(w["sha_matches_my_sign"] and all(
                w[key]["a0_ok"] and w[key]["off_support_entries"] == 0
                and w[key]["float_min_minus_allowance_positive"] and w[key]["arb_lower_at_argmin_positive"]
                and w[key]["stored_le_recomputed"] for key in ("plus", "minus")))
            rec["witnesses"].append(w)
        rec["seconds_total"] = round(time.time() - t0, 1)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
