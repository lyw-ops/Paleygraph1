#!/usr/bin/env python3
"""R343 line S: the other models of the report.

Modes
  circ PMIN PMAX     For every prime p = 1 mod 4 in [PMIN, PMAX]: the block of T
                     on X_4 (nonzero fourth powers) is a circulant on the cyclic
                     group X_4, with kernel k(j) = chi(1 - g^(4j)).  Its spectrum
                     is FFT(k)/sqrt p.  Reports lambda_max, lambda_min, the row
                     sum rho and the fourth moment per point.  The kernel and rho
                     are exact integers; the spectrum is binary64.
  interval P [P..]   The interval model: X = (p-5)/4 consecutive points.
                     lambda_max(T_X), e(X), the conclusion of R325 Theorem A on
                     X, the longest run of quadratic residues and the Rayleigh
                     quotient of the truncated modulated Fejer vector built on
                     it.  binary64.
  planted N SEEDS    The coordinator's planted candidate with independent
                     entries on N points (p = 4N + 1 need not be prime here; the
                     pattern is random, not Paley): norm of the block.  binary64.
  qsharp P [P..]     Theorem A on Q with the sharp constant: least eigenvalue of
                     I - T - kappa J/p on functions on Q, kappa =
                     2 (1 + 1/sqrt p) p/(p - 1); the claim is that it is 0.
                     binary64.
  landau PMAX        The primes p = a^2 + b^2 <= PMAX with a odd and
                     -4 <= rho <= 4, rho = (a' - 1)/2 the exact row sum of X_4
                     (so |e(X_4)| <= 4/sqrt p holds literally): lambda_max of the
                     block on X_4 by FFT.  rho exact; spectrum binary64.
  s2check            Lemma S2 of the report in exact integers: every subset Y of
                     F_13 with 4 <= |Y| <= 12 and every sign vector on it, and
                     random signed sets at p = 29, 101, 257.
  chartest PMIN PMAX The character test: for every prime p = 1 mod 4 in the
                     range and every character psi of the group Q, the Rayleigh
                     quotient of 1_D psi for M and of 1_{X_4} psi for the block
                     on X_4, through the exact integer autocorrelation of the
                     set in the cyclic group Q.  Counts exact; quotients
                     binary64.
"""
import json
import math
import sys

import numpy as np


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def chi_table(p):
    t = np.full(p, -1, dtype=np.int8)
    t[0] = 0
    sq = (np.arange(1, p, dtype=np.int64) ** 2) % p
    t[sq] = 1
    return t


def primitive_root(p):
    fs = []
    m = p - 1
    q = 2
    while q * q <= m:
        if m % q == 0:
            fs.append(q)
            while m % q == 0:
                m //= q
        q += 1
    if m > 1:
        fs.append(m)
    g = 2
    while True:
        if all(pow(g, (p - 1) // f, p) != 1 for f in fs):
            return g
        g += 1


def powers(base, count, p):
    """[base^0, ..., base^(count-1)] mod p by doubling (exact, int64; p < 2^31)."""
    out = np.ones(1, dtype=np.int64)
    step = base % p
    while len(out) < count:
        out = np.concatenate([out, out * pow(step, len(out), p) % p])
    return out[:count]


def two_squares_odd(p):
    a = 1
    while a * a < p:
        b2 = p - a * a
        b = math.isqrt(b2)
        if b * b == b2 and b % 2 == 0:
            return a
        a += 2
    return None


def circ_mode(pmin, pmax):
    rows = []
    for p in range(pmin + ((1 - pmin) % 4), pmax + 1, 4):
        if not is_prime(p):
            continue
        chi = chi_table(p).astype(np.int64)
        g = primitive_root(p)
        n = (p - 1) // 4
        X = powers(pow(g, 4, p), n, p)
        k = chi[(1 - X) % p]                # k[0] = chi(0) = 0
        assert np.array_equal(k[1:], k[1:][::-1])      # k(j) = k(-j), exact
        rho = int(k.sum())
        a = two_squares_odd(p)
        assert abs(2 * rho + 1) == a                    # Lemma Q (c), exact
        ev = np.fft.fft(k.astype(np.float64)).real / math.sqrt(p)
        rows.append((p, float(ev.max()), float(ev.min()), rho,
                     float(np.mean(ev ** 4)), float(np.mean(ev ** 2))))
    ps = np.array([r[0] for r in rows])
    lmax = np.array([r[1] for r in rows])
    lmin = np.array([r[2] for r in rows])
    m4 = np.array([r[4] for r in rows])
    bands = []
    edges = [pmin, 100, 300, 1000, 3000, 10000, 30000, 100000, 300000, 1000000, 3000000]
    edges = [e for e in edges if pmin <= e <= pmax] + [pmax + 1]
    for lo, hi in zip(edges[:-1], edges[1:]):
        sel = (ps >= lo) & (ps < hi)
        if not sel.any():
            continue
        i = int(np.argmin(np.where(sel, lmax, 9)))
        bands.append({"p_from": int(lo), "p_below": int(hi), "primes": int(sel.sum()),
                      "min_lambda_max": float(lmax[sel].min()), "at_p": int(ps[i]),
                      "median_lambda_max": float(np.median(lmax[sel])),
                      "median_(1-lambda_max)*p": float(np.median((1 - lmax[sel]) * ps[sel])),
                      "max_lambda_min": float(lmin[sel].max()),
                      "mean_m4": float(m4[sel].mean())})
    print(json.dumps({"mode": "circ", "pmin": pmin, "pmax": pmax, "primes_1_mod_4": len(rows),
                      "exact_checks": "kernel symmetric; |2 rho + 1| = odd part a of p = a^2 + b^2",
                      "reference_m4_independent_angles": 9 / 64, "bands": bands}))


def interval_mode(p):
    chi = chi_table(p)
    r = math.sqrt(p)
    n = (p - 5) // 4
    X = np.arange(n) - n // 2                      # centred interval
    S = chi[(X[:, None] - X[None, :]) % p].astype(np.float64)
    T = S / r
    w, v = np.linalg.eigh(T)
    top = v[:, -1]
    u = np.ones(n) / math.sqrt(n)
    e_u = float(u @ T @ u)
    Tu = T @ u
    amin = float(np.linalg.eigvalsh(np.eye(n) - T - 1.5 * np.ones((n, n)) / p)[0])
    # longest run of consecutive quadratic residues in 1..p-1
    best, start, cur = 0, 0, 0
    for a in range(1, p):
        if chi[a] == 1:
            cur += 1
            if cur > best:
                best, start = cur, a - cur + 1
        else:
            cur = 0
    L = (best + 1) // 2                            # uses 2L-1 <= best residues
    b = start + L - 1
    j = np.arange(-(L - 1), L)
    assert all(chi[(b + int(t)) % p] == 1 for t in j)
    x = np.arange(p)
    xc = np.where(x > p // 2, x - p, x)
    g = (np.exp(2j * np.pi * np.outer(xc, (b + j)) / p) * (1 - np.abs(j) / L)).sum(axis=1)
    # T g = g on the whole field (check), then truncate to X
    Tfull_g = np.array([(chi[(xx - x) % p] * g).sum() / r for xx in X])
    resid = float(np.max(np.abs(Tfull_g - g[X % p])))
    h = g[X % p]
    rq = float(np.real(np.vdot(h, T @ h)) / np.real(np.vdot(h, h)))
    tail = 1 - float(np.real(np.vdot(h, h)) / np.real(np.vdot(g, g)))
    spread = float(np.max(np.abs(h)) ** 2 / np.real(np.vdot(h, h)) * n)
    print(json.dumps({
        "mode": "interval", "p": p, "size_X": n,
        "lambda_max_T_X": float(w[-1]), "lambda_min_T_X": float(w[0]),
        "top_eigvec_sup_sq_times_n": float(np.max(top ** 2) * n),
        "e_X": e_u, "four_over_r": 4 / r, "abs_e_le_4_over_r": bool(abs(e_u) <= 4 / r),
        "norm_Tu_sq": float(Tu @ Tu), "le_1_16_plus_2_over_r": bool(Tu @ Tu <= 1 / 16 + 2 / r),
        "thmA_min_eig_on_X": amin, "thmA_conclusion_holds_on_X": bool(amin >= -1e-9),
        "longest_residue_run": best, "run_start": start, "L": L,
        "fejer_fixed_point_residual_on_X": resid,
        "fejer_truncated_rayleigh": rq, "fejer_tail_fraction": tail,
        "fejer_proved_lower_bound_1_minus_3tau": 1 - 3 * tail,
        "fejer_sup_sq_times_n": spread}))


def planted_mode(n, seeds):
    p = 4 * n + 1
    r = math.sqrt(p)
    out = []
    for seed in range(seeds):
        rng = np.random.default_rng(seed)
        s = np.ones(n)
        s[: n // 2] = -1
        rng.shuffle(s)
        prob = 0.5 + 2 * np.outer(s, s) / r
        U = rng.random((n, n))
        E = np.where(U < prob, 1.0, -1.0)
        E = np.triu(E, 1)
        E = E + E.T
        T = E / r
        w = np.linalg.eigvalsh(T)
        sh = s / math.sqrt(n)
        out.append({"seed": seed, "lambda_max": float(w[-1]), "second": float(w[-2]),
                    "lambda_min": float(w[0]), "rayleigh_of_s": float(sh @ T @ sh),
                    "norm_T_s_sq": float((T @ sh) @ (T @ sh))})
    print(json.dumps({"mode": "planted", "n": n, "p_parameter": p,
                      "predicted_norm_T_s_sq": 16 * (n - 1) ** 2 / p ** 2 + (n - 1) * (1 - 16 / p) / p,
                      "predicted_outlier_theta_plus_1_over_4theta": 1.25,
                      "runs": out}))


def qsharp_mode(p):
    chi = chi_table(p)
    r = math.sqrt(p)
    Q = np.array([x for x in range(1, p) if chi[x] == 1], dtype=np.int64)
    n = len(Q)
    T = chi[(Q[:, None] - Q[None, :]) % p].astype(np.float64) / r
    kappa = 2 * (1 + 1 / r) * p / (p - 1)
    w = np.linalg.eigvalsh(np.eye(n) - T - kappa * np.ones((n, n)) / p)
    kappa_minus = 2 * (1 - 1 / r) * p / (p - 1)
    w2 = np.linalg.eigvalsh(np.eye(n) + T - kappa_minus * np.ones((n, n)) / p)
    ev = np.linalg.eigvalsh(T)
    print(json.dumps({"mode": "qsharp", "p": p, "size_Q": n, "kappa": kappa,
                      "min_eig_I_minus_T_minus_kappa_J_over_p": float(w[0]),
                      "kappa_minus": kappa_minus,
                      "min_eig_I_plus_T_minus_kappa_minus_J_over_p": float(w2[0]),
                      "lambda_max_T_Q": float(ev[-1]), "lambda_min_T_Q": float(ev[0])}))


def landau_mode(pmax):
    rows = []
    seen = set()
    for a in (1, 3, 5, 7, 9):
        b = 2
        while a * a + b * b <= pmax:
            p = a * a + b * b
            b += 2
            if p in seen or p < 13 or not is_prime(p):
                continue
            seen.add(p)
            chi = chi_table(p).astype(np.int64)
            g = primitive_root(p)
            n = (p - 1) // 4
            X = powers(pow(g, 4, p), n, p)
            k = chi[(1 - X) % p]
            rho = int(k.sum())
            assert abs(2 * rho + 1) == a
            if abs(rho) > 4:
                continue
            ev = np.fft.fft(k.astype(np.float64)).real / math.sqrt(p)
            rows.append((p, a, rho, float(ev.max()), float(ev.min())))
    rows.sort()
    ps = np.array([r[0] for r in rows])
    lmax = np.array([r[3] for r in rows])
    bands = []
    for lo, hi in ((13, 1000), (1000, 10000), (10000, 100000), (100000, 1000000),
                   (1000000, pmax + 1)):
        sel = (ps >= lo) & (ps < hi)
        if not sel.any():
            continue
        i = int(np.argmin(np.where(sel, lmax, 9)))
        bands.append({"p_from": lo, "p_below": hi, "primes": int(sel.sum()),
                      "min_lambda_max": float(lmax[sel].min()), "at_p": int(ps[i]),
                      "median_lambda_max": float(np.median(lmax[sel]))})
    print(json.dumps({"mode": "landau", "pmax": pmax, "primes": len(rows),
                      "condition": "p = a^2 + b^2 prime, a in {1,3,5,7,9}, |rho| <= 4 (exact)",
                      "first": [r[0] for r in rows[:25]], "bands": bands}))


def chartest_mode(pmin, pmax):
    rows = []
    for p in range(pmin + ((1 - pmin) % 4), pmax + 1, 4):
        if not is_prime(p):
            continue
        chi = chi_table(p).astype(np.int64)
        g = primitive_root(p)
        n = (p - 1) // 2
        Qel = powers(pow(g, 2, p), n, p)               # Q in the order g^(2j)
        w = chi[(1 - Qel) % p]                          # w(j) = chi(1 - g^(2j)), w(0) = 0
        out = {}
        for name, ind in (("D", (w == 1).astype(np.int64)),
                          ("X4", (np.arange(n) % 2 == 0).astype(np.int64))):
            size = int(ind.sum())
            F = np.fft.fft(ind.astype(np.float64))
            N = np.rint(np.fft.ifft(np.abs(F) ** 2).real).astype(np.int64)   # autocorrelation
            assert N[0] == size and int(N.sum()) == size * size              # exact sanity
            form = np.fft.fft((N * w).astype(np.float64)).real / math.sqrt(p)
            rq = form / size
            out[name] = (float(rq.max()), float(rq.min()))
        lam = np.fft.fft(w.astype(np.float64)).real / math.sqrt(p)           # spectrum of T_Q
        rows.append((p, out["D"][0], out["D"][1], out["X4"][0], out["X4"][1], float(lam.max())))
    ps = np.array([r[0] for r in rows])
    dmax = np.array([r[1] for r in rows])
    xmax = np.array([r[3] for r in rows])
    bands = []
    for lo, hi in ((pmin, 300), (300, 1000), (1000, 3000), (3000, 10000), (10000, 100000),
                   (100000, pmax + 1)):
        sel = (ps >= lo) & (ps < hi)
        if not sel.any():
            continue
        bands.append({"p_from": int(lo), "p_below": int(hi), "primes": int(sel.sum()),
                      "max_over_p_of_max_psi_RQ_1D_psi": float(dmax[sel].max()),
                      "min_over_p_of_max_psi_RQ_1D_psi": float(dmax[sel].min()),
                      "min_over_p_of_max_psi_RQ_1X4_psi": float(xmax[sel].min()),
                      "median_max_psi_RQ_1X4_psi": float(np.median(xmax[sel]))})
    print(json.dumps({"mode": "chartest", "pmin": pmin, "pmax": pmax, "primes": len(rows),
                      "bands": bands}))


def s2_holds(chi, p, Y, sgn):
    """Lemma S2 for the set Y (array) with signs sgn (array of +-1); exact."""
    n = len(Y)
    S = chi[(Y[:, None] - Y[None, :]) % p]
    g = S @ sgn
    pos = (sgn * g) > 0
    if n % 2 == 0:
        return int(((g[pos] ** 2) - 1).sum()) <= (n - 2) * (p + 3)
    return int((g[pos] ** 2).sum()) <= (n - 1) * (p + 1)


def s2check_mode():
    import itertools
    out = []
    p = 13
    chi = chi_table(p).astype(np.int64)
    cases = 0
    bad = 0
    tight = 0
    for n in range(4, p):
        for Y in itertools.combinations(range(p), n):
            Ya = np.array(Y, dtype=np.int64)
            S = chi[(Ya[:, None] - Ya[None, :]) % p]
            for bits in range(1 << (n - 1)):                 # first sign fixed to +1
                sgn = np.array([1] + [1 if (bits >> i) & 1 else -1 for i in range(n - 1)],
                               dtype=np.int64)
                g = S @ sgn
                pos = (sgn * g) > 0
                if n % 2 == 0:
                    lhs, rhs = int(((g[pos] ** 2) - 1).sum()), (n - 2) * (p + 3)
                else:
                    lhs, rhs = int((g[pos] ** 2).sum()), (n - 1) * (p + 1)
                cases += 1
                bad += lhs > rhs
                tight += lhs == rhs
    out.append({"p": 13, "exhaustive_cases": cases, "violations": int(bad), "equalities": int(tight)})
    rng = np.random.default_rng(343)
    for p in (29, 101, 257):
        chi = chi_table(p).astype(np.int64)
        cases = 0
        bad = 0
        for _ in range(20000 if p < 200 else 4000):
            n = int(rng.integers(4, p))
            Y = rng.choice(p, size=n, replace=False).astype(np.int64)
            sgn = rng.choice(np.array([-1, 1], dtype=np.int64), size=n)
            cases += 1
            bad += not s2_holds(chi, p, Y, sgn)
        out.append({"p": p, "random_cases": cases, "violations": int(bad)})
    print(json.dumps({"mode": "s2check", "rows": out}))


def main():
    mode = sys.argv[1]
    if mode == "circ":
        circ_mode(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "interval":
        for a in sys.argv[2:]:
            interval_mode(int(a))
    elif mode == "planted":
        planted_mode(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "qsharp":
        for a in sys.argv[2:]:
            qsharp_mode(int(a))
    elif mode == "s2check":
        s2check_mode()
    elif mode == "landau":
        landau_mode(int(sys.argv[2]))
    elif mode == "chartest":
        chartest_mode(int(sys.argv[2]), int(sys.argv[3]))
    else:
        raise SystemExit("unknown mode")


if __name__ == "__main__":
    main()
