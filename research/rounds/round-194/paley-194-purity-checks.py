#!/usr/bin/env python3
"""Round 194, call purity-and-prime-power-literature: finite sanity checks.

Evidence label.  Parts S, N, G are EXACT integer computations in Z[zeta_m]
(coordinates in the power basis 1, zeta_m, ..., zeta_m^(phi(m)-1), obtained by
reducing integer polynomials modulo the cyclotomic polynomial Phi_m).  They are
finite checks of statements proved in the report or quoted from the literature;
they are not certificates of any asymptotic statement.  Part F is FLOATING
(numpy FFT) and is a diagnostic only.

Notation.  q = p^k, N = q - 1, g a generator of F_q^x, omega(g) = zeta_N,
chi2 = omega^(N/2) the quadratic character,
    J(a) = J(omega^a, chi2) = sum_{x != 0, 1} omega^a(x) chi2(1 - x).
"Pure" (Evans 1981, Akiyama 1996): J / sqrt(q) is a root of unity.  Exact test
used here: J is pure  <=>  q divides J^2 in Z[zeta_m].  (=>: J^2 = eps^2 q.
<=: J^2/q is then an algebraic integer all of whose conjugates have absolute
value 1, hence a root of unity by Kronecker's theorem.)

  Part S  square orders q = p^2: the set of pure J(a) against Akiyama's
          classification, with the observed sign of J / p.
  Part N  non-square orders q = p^k, k odd: no J(a) is pure (all Frobenius
          orbits of characters); |J|^2 = q is checked exactly on the way.
  Part G  Gauss sums of order 14 over F_{p^3}, p = 2 or 4 mod 7 (Evans 1981,
          Corollaries 4 and 8): G^14 = +-q^7 exactly, although the degree is
          odd; and the Jacobi sum J(psi, chi2), psi of order 7, is not pure.
  Part E  (exploratory) q = p^4, p^6: orders of pure J(a).
  Part F  FLOATING: how close lambda_k = Re J(k) comes to +-sqrt(q).

Usage:  python3 -B research/paley-194-purity-checks.py [--quick] [--extra]
"""
import argparse
import itertools
import json
import math
import sys
import time

import numpy as np


# ----------------------------------------------------------------- arithmetic
def factorize(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def divisors(n):
    ds = [1]
    for pr, e in factorize(n).items():
        ds = [d * pr ** i for d in ds for i in range(e + 1)]
    return sorted(ds)


def mobius(n):
    f = factorize(n)
    return 0 if any(e > 1 for e in f.values()) else (-1) ** len(f)


def cyclotomic(m):
    """Phi_m as a list of Python ints, low degree first (exact)."""
    num, den = [1], [1]
    for d in divisors(m):
        mu = mobius(m // d)
        if mu == 0:
            continue
        fac = [-1] + [0] * (d - 1) + [1]          # x^d - 1
        tgt = num if mu == 1 else den
        new = [0] * (len(tgt) + d)
        for i, a in enumerate(tgt):
            new[i] -= a
            new[i + d] += a
        if mu == 1:
            num = new
        else:
            den = new
    # exact division num / den (den monic)
    num = num[:]
    dd = len(den) - 1
    quo = [0] * (len(num) - dd)
    for i in range(len(num) - 1, dd - 1, -1):
        c = num[i]
        quo[i - dd] = c
        if c:
            for j, b in enumerate(den):
                num[i - dd + j] -= c * b
    assert not any(num), "cyclotomic division not exact"
    return quo


_RED = {}


def reduction_matrix(m):
    """R[t] = coordinates of x^t mod Phi_m, t = 0..m-1 (int64, exact)."""
    if m in _RED:
        return _RED[m]
    phi_poly = cyclotomic(m)
    deg = len(phi_poly) - 1
    low = np.array(phi_poly[:deg], dtype=np.int64)
    R = np.zeros((m, deg), dtype=np.int64)
    row = np.zeros(deg, dtype=np.int64)
    row[0] = 1
    for t in range(m):
        R[t] = row
        top = row[deg - 1]
        row = np.concatenate(([0], row[:deg - 1])) - top * low
    assert np.abs(R).max() < 2 ** 20
    _RED[m] = R
    return R


# ---------------------------------------------------------------------- field
def build_field(p, k):
    """F_{p^k} = F_p[x]/(f) with x a generator.  Returns (L, modulus) where
    L[j] = log_g(1 - g^j) for 1 <= j <= N-1 and L[0] = -1."""
    q, N = p ** k, p ** k - 1
    one = (1,) + (0,) * (k - 1)
    for mod in itertools.product(range(p), repeat=k):   # f = x^k + sum mod[i] x^i
        if mod[0] == 0:
            continue
        neg = tuple((-c) % p for c in mod)
        els, e, ok = [], one, True
        for _ in range(N):
            els.append(e)
            top = e[k - 1]
            e = tuple(((e[i - 1] if i else 0) + top * neg[i]) % p for i in range(k))
            if e == one and len(els) < N:
                ok = False
                break
        if not ok or e != one:
            continue
        digs = np.array(els, dtype=np.int64)
        weights = p ** np.arange(k, dtype=np.int64)
        codes = digs @ weights
        log = np.full(q, -1, dtype=np.int64)
        log[codes] = np.arange(N)
        assert (log[1:] >= 0).all()                     # x generates F_q^x
        om = (-digs) % p
        om[:, 0] = (om[:, 0] + 1) % p
        L = log[om @ weights]
        assert L[0] == -1 and (L[1:] >= 0).all()
        return L, mod
    raise RuntimeError("no primitive modulus found")


def orbit_reps(N, p, skip):
    seen = np.zeros(N, dtype=bool)
    reps = []
    for a in range(1, N):
        if seen[a] or a in skip:
            continue
        b = a
        while not seen[b]:
            seen[b] = True
            b = (b * p) % N
        reps.append(a)
    return reps


def cyc_conv(u, v, m):
    full = np.convolve(u, v)
    s = full[:m].copy()
    s[:m - 1] += full[m:]
    return s


def jacobi_quadratic(a, N, c):
    """Group-ring vector d (length m) with J(omega^a, chi2) = sum d_i zeta_m^i."""
    g = math.gcd(a, N)
    m = N // g
    d = np.zeros(m, dtype=np.int64)
    np.add.at(d, ((a // g) * np.arange(N, dtype=np.int64)) % m, c)
    return m, d


def analyse(a, N, q, c):
    m, d = jacobi_quadratic(a, N, c)
    R = reduction_matrix(m)
    coords = d @ R
    drev = np.concatenate((d[:1], d[:0:-1]))
    norm = cyc_conv(d, drev, m) @ R
    norm_ok = bool(norm[0] == q and not norm[1:].any())
    sq = cyc_conv(d, d, m) @ R
    pure = bool(not (sq % q).any())
    return m, coords, norm_ok, pure


# -------------------------------------------------------------- Part S and E
def akiyama_case(n, p):
    cs = []
    if (p + 1) % n == 0:
        cs.append(1)
    if (2 * (p - 1)) % n == 0 and ((2 * (p - 1)) // n) % 2 == 1:
        cs.append(2)
    if n == 24 and p % 24 in (17, 19):
        cs.append(3)
    if n == 60 and p % 60 in (41, 49):
        cs.append(4)
    return cs


def part_square(p):
    q, N = p * p, p * p - 1
    L, mod = build_field(p, 2)
    c = np.where(L < 0, 0, 1 - 2 * (L % 2)).astype(np.int64)
    signs, bad, npure, nreal = {}, [], 0, 0
    reps = orbit_reps(N, p, {N // 2})
    for a in reps:
        m, coords, norm_ok, pure = analyse(a, N, q, c)
        assert norm_ok
        cases = akiyama_case(m, p)
        if pure != bool(cases):
            bad.append((a, m, pure, cases))
        if pure:
            npure += 1
            real = not coords[1:].any() and abs(int(coords[0])) == p
            nreal += real
            key = ",".join(map(str, cases)) or "none"
            sg = (int(coords[0]) // p) if real else 0
            signs.setdefault(key, set()).add(sg)
    return {"part": "S", "q": q, "p": p, "modulus": list(mod), "orbits": len(reps),
            "pure_orbits": npure, "pure_and_equal_pm_p": nreal,
            "classification_mismatches": bad,
            "sign_of_J_over_p_by_akiyama_case": {k: sorted(v) for k, v in signs.items()},
            "akiyama_case2_predicted_sign": (-1) ** ((p + 1) // 2),
            "norm_identity": "ok", "evidence": "exact"}


def part_even(p, k):
    q, N = p ** k, p ** k - 1
    r = p ** (k // 2)
    L, mod = build_field(p, k)
    c = np.where(L < 0, 0, 1 - 2 * (L % 2)).astype(np.int64)
    orders = {}
    for a in orbit_reps(N, p, {N // 2}):
        m, coords, norm_ok, pure = analyse(a, N, q, c)
        assert norm_ok
        if pure:
            real = not coords[1:].any()
            orders.setdefault(m, set()).add(int(coords[0]) // r if real else 0)
    def tag(n):
        t = []
        if any(pow(p, i, n) == n - 1 for i in range(1, 2 * k + 1)):
            t.append("S")                     # -1 in <p> mod n (Stickelberger)
        if (2 * (r - 1)) % n == 0 and ((2 * (r - 1)) // n) % 2 == 1:
            t.append("A2")                    # Akiyama case 2 with p replaced by sqrt(q)
        if (n == 24 and p % 24 in (17, 19)) or (n == 60 and p % 60 in (41, 49)):
            t.append("X")                     # exceptional orders, lifted
        return "+".join(t) or "?"
    return {"part": "E", "q": q, "p": p, "k": k, "modulus": list(mod),
            "pure_orders": {str(n): {"sign_of_J_over_sqrt_q": sorted(s), "tag": tag(n)}
                            for n, s in sorted(orders.items())},
            "evidence": "exact, exploratory"}


# -------------------------------------------------------------------- Part N
def part_nonsquare(p, k, max_order=None):
    q, N = p ** k, p ** k - 1
    L, mod = build_field(p, k)
    c = np.where(L < 0, 0, 1 - 2 * (L % 2)).astype(np.int64)
    reps = orbit_reps(N, p, {N // 2})
    tested = pure_count = 0
    for a in reps:
        if max_order and N // math.gcd(a, N) > max_order:
            continue
        m, coords, norm_ok, pure = analyse(a, N, q, c)
        assert norm_ok
        tested += 1
        pure_count += pure
    return {"part": "N", "q": q, "p": p, "k": k, "modulus": list(mod),
            "frobenius_orbits_of_characters": len(reps), "orbits_tested": tested,
            "restricted_to_order_at_most": max_order, "pure_found": pure_count,
            "norm_identity": "ok", "evidence": "exact"}


# -------------------------------------------------------------------- Part G
def small_mul(u, v, m, R):
    w = [0] * m
    for i, a in enumerate(u):
        if a:
            for j, b in enumerate(v):
                if b:
                    w[(i + j) % m] += a * b
    out = [0] * R.shape[1]
    for t, a in enumerate(w):
        if a:
            for i in range(R.shape[1]):
                out[i] += a * int(R[t, i])
    return out


def part_gauss(p, e=14):
    k = 3
    q, N = p ** k, p ** k - 1
    assert N % e == 0 and p % 7 in (2, 4) and math.gcd(7, p - 1) == 1
    L, mod = build_field(p, k)
    R = reduction_matrix(e)
    deg = R.shape[1]
    j = np.arange(1, N, dtype=np.int64)
    Lj = L[1:]

    def J(u, v):          # J(chi^u, chi^v), chi = omega^(N/e), as coordinates
        d = np.bincount((u * j + v * Lj) % e, minlength=e)
        return [int(x) for x in (d.astype(np.int64) @ R)]

    unit = [1] + [0] * (deg - 1)
    # Evans (4): G(chi)^e = chi(-1) q prod_{v=1}^{e-2} J(chi, chi^v)
    prod = unit
    for v in range(1, e - 1):
        prod = small_mul(prod + [0] * (e - deg), J(1, v) + [0] * (e - deg), e, R)
    chi_m1 = -1 if (N // 2) % e == e // 2 else 1
    assert (N // 2) % e in (0, e // 2)
    G14 = [chi_m1 * q * x for x in prod]
    predicted = (1 if p % 4 == 1 else -1) * q ** 7     # Evans Cor. 8: G = -(-i_p)^3 sqrt q
    gauss_pure = (G14[0] in (q ** 7, -q ** 7)) and not any(G14[1:])
    # Jacobi sum J(psi, chi2), psi = chi^2 of order 7, chi2 = chi^7
    Jq = J(2, 7)
    Jq2 = small_mul(Jq + [0] * (e - deg), Jq + [0] * (e - deg), e, R)
    jac_pure = all(x % q == 0 for x in Jq2)
    # J(psi, chi2)^7 against G(psi)^7 = q prod_{v=1}^{5} J(psi, psi^v)  (Evans (4), e = 7)
    lhs = unit
    for _ in range(7):
        lhs = small_mul(lhs + [0] * (e - deg), Jq + [0] * (e - deg), e, R)
    rhs = unit
    for v in range(1, 6):
        rhs = small_mul(rhs + [0] * (e - deg), J(2, 2 * v) + [0] * (e - deg), e, R)
    rhs = [q * x for x in rhs]
    return {"part": "G", "q": q, "p": p, "k": k, "e": e, "modulus": list(mod),
            "G14_equals_plus_or_minus_q7": gauss_pure,
            "G14_sign": (1 if G14[0] > 0 else -1) if gauss_pure else None,
            "G14_equals_evans_cor8_prediction": G14 == [predicted] + [0] * (deg - 1),
            "J_psi7_chi2_coordinates_in_Z[zeta_14]": Jq,
            "J_psi7_chi2_pure": jac_pure,
            "J_psi7_chi2_to_7th_equals_G_psi7_to_7th": lhs == rhs,
            "evidence": "exact"}


# -------------------------------------------------------------------- Part F
def part_float(p, k):
    q, N = p ** k, p ** k - 1
    n = N // 2
    L, mod = build_field(p, k)
    c = np.where(L < 0, 0, 1 - 2 * (L % 2)).astype(np.float64)
    lam = np.fft.fft(c[0::2]).real[1:] / math.sqrt(q)      # k = 1..n-1
    return {"part": "F", "q": q, "p": p, "k": k, "n": n,
            "max_lambda_over_sqrt_q": float(lam.max()),
            "min_lambda_over_sqrt_q": float(lam.min()),
            "one_minus_max_abs": float(1 - np.abs(lam).max()),
            "count_abs_above_0.99": int((np.abs(lam) > 0.99).sum()),
            "count_abs_above_0.999": int((np.abs(lam) > 0.999).sum()),
            "count_within_1e-9_of_plus_1": int((np.abs(lam - 1) < 1e-9).sum()),
            "evidence": "FLOATING diagnostic"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--quick", action="store_true", help="small cases only")
    ap.add_argument("--extra", action="store_true", help="add q = 17^3 (slow)")
    args = ap.parse_args()
    t0 = time.time()

    def emit(rec):
        rec["seconds"] = round(time.time() - t0, 1)
        print(json.dumps(rec), flush=True)

    for p in ([7, 13, 17, 19] if args.quick else [7, 13, 17, 19, 41]):
        emit(part_square(p))
    for p, k in ([(5, 3)] if args.quick else [(5, 3), (13, 3), (5, 5)] + ([(17, 3)] if args.extra else [])):
        emit(part_nonsquare(p, k))
    if not args.quick:
        emit(part_nonsquare(37, 3, max_order=400))
    for p in ([23] if args.quick else [23, 37]):
        emit(part_gauss(p))
    for p, k in ([(3, 4)] if args.quick else [(3, 4), (5, 4), (3, 6), (7, 4)]):
        emit(part_even(p, k))
    for p, k in [(13, 2), (17, 2), (47, 2), (5, 3), (13, 3), (5, 5), (17, 3)][: 4 if args.quick else None]:
        emit(part_float(p, k))


if __name__ == "__main__":
    main()
