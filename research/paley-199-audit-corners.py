"""Round 199 audit: joint corners of shifted Jacobi spectra with moving shifts.

For X_k = lambda_k / sqrt(q) on Z/n this script measures, at finite q,
  eps_d(q) = max over d distinct sites h and sign vectors e of
             1 - max_{k good} min_i e_i X_{k+h_i}
(the quantity that statement (3) of the Round 199 note says tends to 0 for fixed d),
exhaustively where affordable and by random plus structured tuples otherwise.
"Robust" means the best good mode is discarded once, which covers the extra
exclusion k != 0 for every translate of the tuple.

It also solves the restricted LP M_3 on all maximal supports at larger orders than
the worker checker, and tests the auditor's explicit inequality derived from
Katz 9.6 (see the audit note).

Run:  .venv/bin/python -B research/paley-199-audit-corners.py [--quick]
Prints only; writes nothing.  All values floating point.
"""

import importlib.util
import itertools
import sys
import time
from math import comb, isqrt, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

_spec = importlib.util.spec_from_file_location(
    "audit199", Path(__file__).with_name("paley-199-audit-check.py"))
audit = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(audit)


def prime_signs(p):
    """s[i] = chi(1 - g^{2i}) on Q = <g^2>, prime field, own log table."""
    assert p % 4 == 1
    fac = [r for r in range(2, isqrt(p - 1) + 2) if (p - 1) % r == 0]
    fac = [r for r in set(fac + [(p - 1) // r for r in fac]) if r > 1
           and all(r % s for s in range(2, isqrt(r) + 1))]
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // r, p) != 1 for r in fac))
    exp = np.empty(p - 1, dtype=np.int64)
    x = 1
    for i in range(p - 1):
        exp[i] = x
        x = x * g % p
    assert x == 1
    log = np.empty(p, dtype=np.int64)
    log[exp] = np.arange(p - 1)
    n = (p - 1) // 2
    y = (1 - exp[0:2 * n:2]) % p
    s = np.where(log[np.where(y == 0, 1, y)] % 2 == 0, 1, -1)
    s[0] = 0
    return n, s


def spectrum(p, k):
    q = p ** k
    if k == 1:
        n, s = prime_signs(p)
    else:
        _, q, n, s = audit.setup(p, k)
    lam = np.fft.fft(s)
    assert np.max(abs(lam.imag)) < 1e-6
    lam = lam.real
    assert abs(lam[0] + 1) < 1e-6 and np.max(abs(lam[1:])) <= sqrt(q) + 1e-6
    return q, n, s, lam / sqrt(q)


def top2(v):
    """largest and second largest entries of v"""
    if len(v) < 2:
        return (v.max() if len(v) else -np.inf), -np.inf
    part = np.partition(v, len(v) - 2)
    return part[-1], part[-2]


def corner(X, sites, signs, robust=True):
    """best (or second best) over good k of min_i e_i X_{k+h_i}; good: k not in -sites."""
    n = len(X)
    idx = np.arange(n)
    val = np.full(n, np.inf)
    for h, e in zip(sites, signs):
        val = np.minimum(val, e * X[(idx + h) % n])
    good = np.ones(n, dtype=bool)
    for h in sites:
        good[(-h) % n] = False
    a, b = top2(val[good])
    return b if robust else a


def eps1(X):
    v = X[1:]
    return max(1 - top2(v)[1], 1 - top2(-v)[1])


def eps2_exhaustive(X, deltas=None):
    n = len(X)
    worst, arg = -np.inf, None
    rng_d = range(1, n) if deltas is None else deltas
    Xr = np.concatenate([X, X])
    for d in rng_d:
        Y = Xr[d:d + n]
        good = np.ones(n, dtype=bool)
        good[0] = False
        good[(-d) % n] = False
        for e1, e2 in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            c = top2(np.minimum(e1 * X, e2 * Y)[good])[1]
            if 1 - c > worst:
                worst, arg = 1 - c, (d, e1, e2)
    return worst, arg


def eps3(X, pairs):
    n = len(X)
    worst, arg = -np.inf, None
    Xr = np.concatenate([X, X])
    pats = list(itertools.product((1, -1), repeat=3))
    for d1, d2 in pairs:
        Y, Z = Xr[d1:d1 + n], Xr[d2:d2 + n]
        good = np.ones(n, dtype=bool)
        good[[0, (-d1) % n, (-d2) % n]] = False
        Xg, Yg, Zg = X[good], Y[good], Z[good]
        for e in pats:
            c = top2(np.minimum(np.minimum(e[0] * Xg, e[1] * Yg), e[2] * Zg))[1]
            if 1 - c > worst:
                worst, arg = 1 - c, (d1, d2) + e
    return worst, arg


def eps_sampled(X, d, count, rng):
    n = len(X)
    worst = -np.inf
    pats = list(itertools.product((1, -1), repeat=d))
    for _ in range(count):
        sites = rng.choice(n, size=d, replace=False)
        for e in pats:
            worst = max(worst, 1 - corner(X, sites, e))
    return worst


def eps_sym3(X):
    """Exhaustive over supports S = -S with |S| <= 3 and signs e_h = e_{-h}.

    Not robust: (1) is exact at every k outside -S, so no extra exclusion is needed.
    Returns the worst 1 - corner over all such (S, e)."""
    n = len(X)
    idx = np.arange(n)
    half = n // 2
    worst, arg = -np.inf, None
    singles = [0, half]
    Xs = {h: X[(idx + h) % n] for h in singles}

    def upd(val, excl, tag):
        nonlocal worst, arg
        good = np.ones(n, dtype=bool)
        good[excl] = False
        c = val[good].max()
        if 1 - c > worst:
            worst, arg = 1 - c, tag

    for h in singles:
        for e in (1, -1):
            upd(e * Xs[h], [(-h) % n], ("single", h, e))
    for e0, e1 in itertools.product((1, -1), repeat=2):
        upd(np.minimum(e0 * Xs[0], e1 * Xs[half]), [0, half], ("singles", e0, e1))
    Xr = np.concatenate([X, X, X])
    for h in range(1, half):
        P = np.stack([Xr[n + h:2 * n + h], Xr[n - h:2 * n - h]])
        for e in (1, -1):
            pair = np.minimum(e * P[0], e * P[1])
            upd(pair, [h, n - h], ("pair", h, e))
            for sgl in singles:
                for e0 in (1, -1):
                    upd(np.minimum(pair, e0 * Xs[sgl]), [h, n - h, (-sgl) % n],
                        ("pair+single", h, sgl, e, e0))
    return worst, arg


def m3_lp(X, q):
    """max mass over supports {single, pair} and {0, n/2}; columns from identity (1)."""
    n = len(X)
    t = sqrt(q)
    idx = np.arange(n)
    half = n // 2
    lam = X * t

    def col(h):
        c = (n * ((idx + h) % n == 0) - 1 - lam[(idx + h) % n]) / (2 * t)
        if (2 * h) % n:
            c = c + (n * ((idx - h) % n == 0) - 1 - lam[(idx - h) % n]) / (2 * t)
        return c

    def solve(cols):
        A = np.array(cols).T
        res = linprog(-A[0], A_ub=-A, b_ub=np.ones(n), bounds=(None, None), method="highs")
        assert res.success, res.message
        assert (1 + A @ res.x).min() > -1e-7
        return 1 - res.fun

    c0, ch = col(0), col(half)
    const = solve([c0])
    m1 = max(const, solve([ch]))
    m2 = solve([c0, ch])
    best_pair, m3 = m2, m2
    for h in range(1, half):
        cp = col(h)
        best_pair = max(best_pair, solve([cp]))
        m3 = max(m3, solve([c0, cp]), solve([ch, cp]))
    m2 = max(m2, best_pair)
    return const, m1, m2, m3


def katz_corner_inequality(X, q, d, N, rng, trials=200):
    """mean over good k of prod ((1+e_i X_{k+h_i})/2)^N  >=  c0^d - d sqrt(N/2)/sqrt(q) - 4d/(q-1)"""
    n = len(X)
    c0 = comb(2 * N, N) / 4 ** N
    rhs = c0 ** d - d * sqrt(N / 2) / sqrt(q) - 4 * d / (q - 1)
    idx = np.arange(n)
    lo = np.inf
    for _ in range(trials):
        sites = rng.choice(n, size=d, replace=False)
        e = rng.choice((-1, 1), size=d)
        good = np.ones(n, dtype=bool)
        P = np.ones(n)
        for h, ei in zip(sites, e):
            good[(-h) % n] = False
            P = P * ((1 + ei * X[(idx + h) % n]) / 2) ** N
        lo = min(lo, P[good].mean())
    return c0 ** d, rhs, lo


def moment_test(X, q, rng, trials=400):
    """Shifted mixed moments against independent arcsine moments.

    Katz 9.6 with r = 2d twists gives, for distinct sites and exponents a_i >= 0,
      | E_k prod X_{k+h_i}^{a_i} - prod E cos^{a_i} |
          <= (sum a_i)/sqrt(q) + 4d/(q-1) + 2d/n
    (last term: the d exceptional modes, where every factor has modulus <= 1).
    Returns the largest observed deviation divided by this bound."""
    n = len(X)
    idx = np.arange(n)

    def cosmoment(a):
        return comb(a, a // 2) / 2 ** a if a % 2 == 0 else 0.0

    worst = 0.0
    for trial in range(trials):
        d = int(rng.integers(1, 5))
        sites = rng.choice(n, size=d, replace=False)
        if trial % 4 == 0 and d >= 2:              # structured: h, -h and the half shift
            sites[1] = (-sites[0]) % n if sites[0] % n and 2 * sites[0] % n else (sites[0] + n // 2) % n
            if len(set(sites.tolist())) < d:
                continue
        exps = rng.integers(1, 5, size=d)
        P = np.ones(n)
        target = 1.0
        for h, a in zip(sites, exps):
            P = P * X[(idx + h) % n] ** int(a)
            target *= cosmoment(int(a))
        bound = exps.sum() / sqrt(q) + 4 * d / (q - 1) + 2 * d / n
        worst = max(worst, abs(P.mean() - target) / bound)
    return worst


def threshold(d, eps):
    """Smallest q (over integer N) for which condition (A) of the audit note holds:
    c0(N)^d > (1-eps/2)^N + d sqrt(N/2)/sqrt(q) + 4d/(q-1)."""
    best = None
    for N in range(1, 200000):
        c0 = 1.0
        # c0 = C(2N,N)/4^N computed stably
        from math import lgamma, exp, log
        c0 = exp(lgamma(2 * N + 1) - 2 * lgamma(N + 1) - 2 * N * log(2))
        gap = c0 ** d - (1 - eps / 2) ** N
        if gap <= 0:
            continue
        q = (d * sqrt(N / 2) / gap) ** 2
        for _ in range(60):                      # absorb the 4d/(q-1) term
            g2 = gap - 4 * d / (q - 1)
            if g2 <= 0:
                q *= 2
                continue
            q = max(q, (d * sqrt(N / 2) / g2) ** 2)
        if best is None or q < best[0]:
            best = (q, N)
        elif q > 4 * best[0] and N > 4 * best[1]:
            break
    return best


def main():
    quick = "--quick" in sys.argv
    rng = np.random.default_rng(1990)
    if "--threshold" in sys.argv:
        print("# condition (A): smallest q and the N attaining it")
        for d, eps in ((1, 0.1), (2, 0.1), (3, 0.1), (3, 0.2), (3, 0.01), (5, 0.1), (10, 0.1), (20, 0.1)):
            q, N = threshold(d, eps)
            print(f"d={d:2d} eps={eps:5.2f}  q >= {q:10.3e}  (N={N}, log q / (d log(d/eps)) = "
                  f"{np.log(q) / (d * np.log(d / eps)):.2f})")
        return
    if "--lp" in sys.argv:
        print("# restricted LP on all maximal supports of size <= 3; excess over (t+1)/2")
        print("q          n   (t+1)/2      const-b        M1-b        M2-b        M3-b    M3/b")
        for p, k in ((101, 1), (197, 1), (401, 1), (19, 2), (1009, 1), (31, 2), (2017, 1), (13, 3),
                     (5, 5), (4001, 1), (10009, 1)):
            q, n, s, X = spectrum(p, k)
            b = (sqrt(q) + 1) / 2
            const, m1, m2, m3 = m3_lp(X, q)
            label = f"{p}^{k}" if k > 1 else f"{p}"
            print(f"{label:8s} {n:5d} {b:9.5f} {const - b:12.3e} {m1 - b:11.3e} {m2 - b:11.3e} "
                  f"{m3 - b:11.3e} {m3 / b:8.5f}", flush=True)
        return
    if "--moments" in sys.argv:
        print("# shifted mixed moments vs independent arcsine: worst deviation / Katz-9.6 bound")
        for p, k in ((101, 1), (5, 3), (19, 2), (1009, 1), (31, 2), (13, 3), (10009, 1),
                     (100049, 1), (1000033, 1)):
            q, n, s, X = spectrum(p, k)
            print(f"q={q:8d} n={n:7d} worst ratio = {moment_test(X, q, rng):.4f}", flush=True)
        return
    fields = [(101, 1), (5, 3), (401, 1), (19, 2), (1009, 1), (31, 2), (2017, 1), (13, 3),
              (43, 2), (4001, 1), (67, 2), (10009, 1), (20021, 1), (100049, 1), (1000033, 1)]
    if quick:
        fields = [(101, 1), (5, 3), (401, 1), (19, 2), (1009, 1)]
    print("q          n      t   eps1    eps2 (mode)        eps3 (mode)        eps4s   eps5s  "
          "eps3sym   bound(M3)/((t+1)/2)   LP: const/ M1/ M2/ M3 over (t+1)/2")
    for p, k in fields:
        t0 = time.time()
        q, n, s, X = spectrum(p, k)
        t = sqrt(q)
        e1 = eps1(X)
        if n <= 6000:
            e2, a2 = eps2_exhaustive(X)
            mode2 = "all"
        else:
            deltas = sorted(set(rng.choice(np.arange(1, n), size=3000, replace=False).tolist()
                                + [1, 2, 3, n // 2, n // 3, n // 4, n - 1]))
            e2, a2 = eps2_exhaustive(X, deltas)
            mode2 = "smp"
        if n <= 260:
            pairs = [(a, b) for a in range(1, n) for b in range(a + 1, n)]
            mode3 = "all"
        else:
            m = 6000 if n <= 60000 else 1500
            pairs = [tuple(sorted(rng.choice(np.arange(1, n), size=2, replace=False).tolist()))
                     for _ in range(m)]
            for dlt in (1, 2, n // 3, n // 4, n // 5, int(rng.integers(1, n // 2))):
                if dlt and 2 * dlt % n and dlt != n // 2:
                    pairs += [(dlt, 2 * dlt % n), (dlt, n - dlt), (dlt, n // 2),
                              (dlt, (dlt + n // 2) % n)]
            pairs = [(a, b) for a, b in pairs if a != b and a % n and b % n]
            # greedy adversary: worst delta for d=2, then worst second shift
            if n <= 6000:
                d1 = a2[0]
                pairs += [(d1, b) for b in range(1, n) if b != d1]
            mode3 = "smp"
        e3, a3 = eps3(X, pairs)
        cnt = 300 if n <= 60000 else 60
        e4 = eps_sampled(X, 4, cnt, rng)
        e5 = eps_sampled(X, 5, cnt // 2, rng)
        if n <= 11000:
            es, as_ = eps_sym3(X)
            denom = 1 - es - 1 / t
            bound = (1 + (t + 1) ** 2 / (2 * t * denom)) / ((t + 1) / 2) if denom > 0 else np.inf
            sym = f"{es:7.4f} {bound:9.4f}"
        else:
            sym = "      -         -"
        if n <= 2100 or (not quick and n <= 5100):
            const, m1, m2, m3 = m3_lp(X, q)
            b = (t + 1) / 2
            lp = f"{const / b:7.4f} {m1 / b:7.4f} {m2 / b:7.4f} {m3 / b:7.4f}"
            if isqrt(q) ** 2 == q:
                assert abs(m3 - b) < 1e-6 and abs(const - b) < 1e-6
        else:
            lp = "      -       -       -       -"
        label = f"{p}^{k}" if k > 1 else f"{p}"
        print(f"{label:9s} {n:6d} {t:7.1f} {e1:6.4f} {e2:7.4f} ({mode2}) {e3:9.4f} ({mode3}) "
              f"{e4:9.4f} {e5:7.4f}  {sym}        {lp}   [{time.time() - t0:.0f}s]", flush=True)

    print("\n# auditor's inequality from Katz 9.6 (mean over good k of the product test)")
    print("q        d   N    c0^d      lower bound   smallest observed mean over 200 random (h,e)")
    for p, k in ((1009, 1), (31, 2), (10009, 1)) if not quick else ((1009, 1),):
        q, n, s, X = spectrum(p, k)
        for d, N in ((1, 4), (2, 3), (3, 2), (2, 8), (4, 2)):
            c, rhs, lo = katz_corner_inequality(X, q, d, N, rng)
            print(f"{q:7d} {d:2d} {N:3d} {c:9.5f} {rhs:12.5f} {lo:12.5f}")
            assert lo >= rhs - 1e-12


if __name__ == "__main__":
    main()
