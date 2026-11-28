"""Round 200 audit: independent exact checks for research/gpt-hoffman-strictness-200.md.

Shares no code with research/paley-200-hoffman-check.py or the R194 field module.

Sections (select with arguments; default runs all):
  jacobi    exact reduction of J(omega^a, chi) at every place above p, identity (2),
            J_{a+n} = conj J_a, for small primes
  pattern   brute force of the half-interval sign patterns for every even N <= NMAX:
            class sizes against the bounds 52 / 156 / 78 and containment in E, a+E, -a+E
  sieve     every prime p = 1 mod 4 up to 157^2: fibres of ALL nonconstant eigenvalues of B
            at one large place ell = 1 mod n (ell > 10^12, characteristic different from p),
            float identification of the minimum cluster, criterion (4)
  rank      rank certificates at the large place for small primes and for the residual list
  powers    squares of odd prime powers (both classes mod 4) and odd extensions, with an
            own construction of F_q
  beyond    five primes above the cutoff, same exact fibre computation

Exact parts: integer and modular arithmetic only.  Float parts are labelled "float".
Run:  .venv/bin/python -B research/paley-200-audit-check.py [sections...]
"""

import sys
import time
from collections import Counter, defaultdict
from math import gcd, isqrt, pi, sqrt
from multiprocessing import Pool

import numpy as np

CUTOFF = 157 ** 2
FLOAT_TOL = 1e-9      # float clustering only; above the FFT error, below the observed edge gaps


# ---------------------------------------------------------------- arithmetic

def is_prime(m):
    """Deterministic Miller-Rabin, valid below 3.3e24."""
    if m < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41)
    for s in small:
        if m % s == 0:
            return m == s
    d, r = m - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in small:
        x = pow(a, d, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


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


def primitive_root(p):
    fs = prime_factors(p - 1)
    g = p - 2                      # search downward: differs from the usual smallest root
    while any(pow(g, (p - 1) // f, p) == 1 for f in fs):
        g -= 1
    return g


def big_place(n, lower=10 ** 12):
    """Prime ell = 1 mod n above `lower` and an element of exact order n modulo ell."""
    ell = lower - lower % n + 1
    while ell <= lower or not is_prime(ell):
        ell += n
    fs = prime_factors(n)
    base = 2
    while True:
        z = pow(base, (ell - 1) // n, ell)
        if all(pow(z, n // f, ell) != 1 for f in fs):
            assert pow(z, n, ell) == 1
            return ell, z
        base += 1


def prime_minus_set(p):
    """Indices k in Z/n with chi(1 - h^k) = -1, h = g^2, by Euler's criterion."""
    n = (p - 1) // 2
    g = primitive_root(p)
    h = g * g % p
    minus, x = [], 1
    for k in range(n):
        if k:
            e = pow((1 - x) % p, n, p)
            assert e in (1, p - 1)
            if e == p - 1:
                minus.append(k)
        x = x * h % p
    assert x == 1
    return n, g, minus


def checks_on_minus(n, minus):
    assert len(minus) == n // 2
    mset = set(minus)
    assert mset == {(-k) % n for k in minus}
    return mset


def eigen_residues(n, minus, ell, z):
    """b_j mod ell for j = 0..n-1 (exact reduction at zeta_n -> z)."""
    zp = [1] * n
    for i in range(1, n):
        zp[i] = zp[i - 1] * z % ell
    zp = np.array(zp, dtype=np.int64)
    mk = np.array(minus, dtype=np.int64)
    out = np.empty(n, dtype=np.int64)
    step = max(1, 20_000_000 // max(1, len(mk)))
    for lo in range(0, n, step):
        j = np.arange(lo, min(n, lo + step), dtype=np.int64)
        idx = (j[:, None] * mk[None, :]) % n
        out[lo:lo + len(j)] = zp[idx].sum(axis=1) % ell     # < 6200 * 2e12 < 2^63
    return out


def float_eigen(n, minus):
    ind = np.zeros(n)
    ind[minus] = 1.0
    return np.fft.fft(ind).real


def rank_mod(rows, ell):
    rows = [list(r) for r in rows]
    r = 0
    ncols = len(rows[0]) if rows else 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % ell), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, ell)
        rows[r] = [x * inv % ell for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % ell:
                f = rows[i][c]
                rows[i] = [(x - f * y) % ell for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def fibres_of(res, n):
    fib = defaultdict(list)
    for j in range(1, n):
        fib[int(res[j])].append(j)
    return fib


def fibre_ranks(n, minus, ell, z, fib):
    zp = [1] * n
    for i in range(1, n):
        zp[i] = zp[i - 1] * z % ell
    bad = []
    for F in fib.values():
        cols = [0] + F
        mat = [[zp[k * a % n] for a in cols] for k in minus]
        rk = rank_mod(mat, ell)
        if rk != len(cols):
            bad.append((F, rk))
    return bad


# ---------------------------------------------------------------- jacobi

def section_jacobi():
    print("== jacobi: exact reduction at every place, identity (2), J_{a+n} = conj J_a")
    for p in (13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 113, 137, 149, 157, 173, 181, 193, 197):
        N, n = p - 1, (p - 1) // 2
        g = primitive_root(p)
        log = {}
        x = 1
        for e in range(N):
            log[x] = e
            x = x * g % p
        # exponent pairs (log x, log(1-x)) for x != 0, 1
        pairs = [(log[x], log[(1 - x) % p]) for x in range(2, p)]
        units = [t for t in range(1, N) if gcd(t, N) == 1]
        gpow = [pow(g, e, p) for e in range(N)]
        zeta = np.exp(2j * pi * np.arange(N) / N)
        nminus, g2, minus = prime_minus_set(p)
        assert g2 == g
        checks_on_minus(n, minus)
        b = float_eigen(n, minus)
        J = np.zeros(N, dtype=complex)
        count = 0
        for a in range(N):
            if a in (0, n):
                continue
            # J_a as an element of the group ring Z[C_N]: coefficient vector c
            c = [0] * N
            for lx, l1 in pairs:
                c[(a * lx + n * l1) % N] += 1
            J[a] = sum(ci * zeta[i] for i, ci in enumerate(c) if ci)
            assert abs(abs(J[a]) - sqrt(p)) < 1e-9
            for t in units:
                image = sum(ci * gpow[t * i % N] for i, ci in enumerate(c) if ci) % p
                k = t * a % N
                direct = sum(pow(x, k, p) * pow(1 - x, n, p) for x in range(p)) % p
                assert image == direct, (p, a, t)
                assert (image == 0) == (k < n), (p, a, t)
                if k > n:      # closed form of the surviving term
                    binom = 1
                    for i in range(1, N - k + 1):
                        binom = binom * (n - i + 1) * pow(i, -1, p) % p
                    assert image == (-binom * (-1) ** (N - k)) % p
                count += 1
        for a in range(1, n):
            assert abs(J[a + n] - np.conj(J[a])) < 1e-9
            assert abs(J[(-a) % N] - np.conj(J[a])) < 1e-9
            assert abs(b[a] + 0.5 * (1 + J[a].real)) < 1e-9          # identity (2), float
        assert abs(b[0] - n / 2) < 1e-9
        # the note's single place: sum_{x in Q} x^a (1-x)^n = n (-1)^(n-a) binom(n,a) mod p
        Q = sorted({x * x % p for x in range(1, p)})
        binom = 1
        for a in range(1, n):
            binom = binom * (n - a + 1) * pow(a, -1, p) % p
            direct = sum(pow(x, a, p) * pow(1 - x, n, p) for x in Q) % p
            assert direct == n * (-1) ** (n - a) * binom % p, (p, a)
        print(f"p={p}: {count} (a,t) pairs: image of J_a at zeta->g^t equals sum x^k(1-x)^n,"
              f" zero iff k<n; (2) and conjugacy hold (float 1e-9)")


# ---------------------------------------------------------------- pattern

def mobius_phi(d):
    fs = prime_factors(d)
    m = d
    sq = False
    for f in fs:
        if d % (f * f) == 0:
            sq = True
        m = m // f * (f - 1)
    return (0 if sq else (-1) ** len(fs)), m


def section_pattern(nmax=2400):
    print(f"== pattern: half-interval sign patterns, every even N <= {nmax}")
    D = {1, 2, 3, 5, 6, 7, 10, 14}
    worst_same, worst_eig, worst_E = (0, None), (0, None), (0, None)
    worst_prime = (0, None)
    big = []
    for N in range(4, nmax + 1, 2):
        n = N // 2
        units = np.array([t for t in range(1, N) if gcd(t, N) == 1], dtype=np.int64)
        a = np.arange(N, dtype=np.int64)
        pat = ((a[:, None] * units[None, :]) % N) < n      # True iff the place divides J_a
        keys = [np.packbits(row).tobytes() for row in pat]
        classes = defaultdict(list)
        for x in range(N):
            if x not in (0, n):
                classes[keys[x]].append(x)
        order = lambda h: N // gcd(h, N)
        E = {h for h in range(N) if order(2 * h % N) in D}
        assert len(E) <= 52
        if len(E) > worst_E[0]:
            worst_E = (len(E), N)
        # Ramanujan average R(h) = mu(d)/phi(d), exact check on a few h (float)
        for h in (0, 1, 2, n, 3 % N, 6 % N):
            mu, ph = mobius_phi(order(h))
            R = np.cos(2 * pi * ((units * h) % N) / N).mean()
            assert abs(R - mu / ph) < 1e-9, (N, h)
        max_same = max(len(c) for c in classes.values())
        # eigenvalue classes: b ~ a iff pattern(b) = pattern(a) or pattern(-b) = pattern(a)
        seen, max_eig = set(), 0
        for x in range(N):
            if x in (0, n) or x in seen:
                continue
            cls = set(classes[keys[x]]) | {(-y) % N for y in classes[keys[x]]}
            # pattern(-x) is the complement of pattern(x); the relation is as stated in the note
            cls2 = set(cls)
            for y in list(cls):
                cls2 |= set(classes[keys[y]]) | {(-w) % N for w in classes[keys[y]]}
            assert cls2 == cls
            seen |= cls
            max_eig = max(max_eig, len(cls))
            # containment claimed in the note
            if all(y in E for y in cls):
                assert len(cls) <= 52
            else:
                a0 = next(y for y in cls if y not in E)
                allowed = E | {(a0 + e) % N for e in E} | {(-a0 + e) % N for e in E}
                assert cls <= allowed, (N, a0)
            # inequality (3) for every coinciding pair, exact Ramanujan values
            if len(cls) > 4 or N <= 200:
                def R(h):
                    mu, ph = mobius_phi(order(h % N))
                    return mu / ph
                for y in classes[keys[x]]:
                    rhs = (2 * R(x - y) - 2 * R(x + y) + R(2 * x) + R(2 * y)
                           - 0.5 * R(2 * (x - y)) - 0.5 * R(2 * (x + y)))
                    assert rhs >= 1 - 1e-12, (N, x, y, rhs)
        assert max_eig <= 156
        if max_same > worst_same[0]:
            worst_same = (max_same, N)
        if max_eig > worst_eig[0]:
            worst_eig = (max_eig, N)
        if is_prime(N + 1) and N % 4 == 0 and max_eig > worst_prime[0]:
            worst_prime = (max_eig, N + 1)
        if max_eig > 4:
            big.append((N, max_eig, is_prime(N + 1) and N % 4 == 0))
    print(f"largest class of equal patterns: {worst_same[0]} at N={worst_same[1]}")
    print(f"largest eigenvalue class of lifts (bound 156): {worst_eig[0]} at N={worst_eig[1]}"
          f"  -> multiplicity bound {worst_eig[0] // 2} (note: 78)")
    print(f"largest |E| (bound 52): {worst_E[0]} at N={worst_E[1]}")
    print(f"largest eigenvalue class over N=p-1, p=1 mod 4 prime: {worst_prime[0]} at p={worst_prime[1]}")
    print("number of even N by largest class of lifts:", dict(sorted(Counter(sz for _, sz, _ in big).items())),
          f"(all other N: at most 4 lifts, i.e. one pair +-j)")
    print("N = p-1 with p = 1 mod 4 prime and a class of more than 4 lifts, first 30:",
          [(N + 1, sz) for N, sz, pr in big if pr][:30])
    six = [N for N, sz, _ in big if sz == 6]
    eight = [N for N, sz, _ in big if sz == 8]
    print("classes of 6 lifts occur exactly for N = 12 mod 24 with 5 not dividing N:",
          six == [N for N in range(4, nmax + 1, 2) if N % 24 == 12 and N % 5])
    # orders (in Z/N) of the lifts in the exceptional classes
    orders = Counter()
    for N in (12, 20, 24, 60, 72, 120, 240, 420):
        n = N // 2
        units = np.array([t for t in range(1, N) if gcd(t, N) == 1], dtype=np.int64)
        pat = ((np.arange(N, dtype=np.int64)[:, None] * units[None, :]) % N) < n
        keys = [np.packbits(row).tobytes() for row in pat]
        cl = defaultdict(set)
        for x in range(N):
            if x not in (0, n):
                key = min(keys[x], keys[(-x) % N])
                cl[key].add(x)
        for c in cl.values():
            if len(c) > 4:
                orders[tuple(sorted({N // gcd(x, N) for x in c}))] += 1
    print("orders of the lifts in classes of more than 4 lifts (sample of N):", dict(orders))
    print("classes of 8 lifts occur exactly for N divisible by 20 or by 24:",
          eight == [N for N in range(4, nmax + 1, 2) if N % 24 == 0 or N % 20 == 0])


# ---------------------------------------------------------------- sieve

def sieve_one(p):
    n, g, minus = prime_minus_set(p)
    checks_on_minus(n, minus)
    ell, z = big_place(n)
    res = eigen_residues(n, minus, ell, z)
    assert int(res[0]) == (n // 2) % ell
    fib = fibres_of(res, n)
    sizes = Counter(len(F) for F in fib.values())
    mu = max(sizes)
    b = float_eigen(n, minus)
    bmin = b[1:].min()
    # Distinct eigenvalues near the edge can be closer than 1e-6 (arcsine edge: p=4013 has
    # two pairs 4.0e-7 apart).  FLOAT_TOL sits between the FFT error and those gaps; the
    # exact statement is the fibre partition, not this cluster.
    cluster = [j for j in range(1, n) if b[j] < bmin + FLOAT_TOL]
    # the float cluster must sit inside one exact fibre
    assert len({int(res[j]) for j in cluster}) == 1
    srt = np.sort(b[1:])
    nxt = srt[len(cluster)] if len(cluster) < n - 1 else float("nan")
    # float multiplicity pattern over the whole spectrum
    gaps = np.diff(srt)
    fl_sizes = Counter(np.diff(np.flatnonzero(np.concatenate(([True], gaps > FLOAT_TOL, [True])))).tolist())
    # float: mass bound  H - theta_+ >= n/(m+L) * (1 - (K+1) L/(m+L)) * e_K,  e_K = (K+1)-th
    # smallest of b_j + L over j != 0 (auditor's remark A1; K = |M| is the note's argument)
    L = -bmin
    m = n / 2
    K = np.arange(n - 1)
    bound = n / (m + L) * (1 - (K + 1) * L / (m + L)) * (srt - srt[0])
    kbest = int(np.argmax(bound))
    return dict(p=p, n=n, ell=ell, mu=mu, sizes=dict(sizes), M=len(cluster), L=float(L),
                gap=float(nxt - bmin), fl_sizes=dict(fl_sizes),
                fibreM=len(fib[int(res[cluster[0]])]),
                G=float(bound[kbest]), Kbest=kbest,
                G_M=float(bound[len(cluster)]) if len(cluster) < n - 1 else 0.0,
                min_spacing=float(gaps[gaps > FLOAT_TOL].min()) if (gaps > FLOAT_TOL).any() else float("nan"))


def section_sieve(workers=10):
    print(f"== sieve: all primes p = 1 mod 4, 5 <= p <= {CUTOFF}, one place ell > 10^12")
    primes = [p for p in range(5, CUTOFF + 1, 4) if is_prime(p)]
    t0 = time.time()
    with Pool(workers) as pool:
        rows = pool.map(sieve_one, primes, chunksize=4)
    print(f"{len(primes)} primes, {time.time() - t0:.0f}s")
    assert len(primes) == 1356
    fail_mu = [r["p"] for r in rows if (2 * r["mu"] + 1) ** 2 >= r["p"]]
    fail_M = [r["p"] for r in rows if (2 * r["fibreM"] + 1) ** 2 >= r["p"]]
    print("criterion (4) fails with mu = largest exact fibre over ALL eigenvalues:", fail_mu)
    print("criterion (4) fails with the exact fibre containing the minimum:", fail_M)
    print("largest fibre size mu(p), histogram over primes:", dict(Counter(r["mu"] for r in rows)))
    print("float size of the minimum cluster |M|, histogram:", dict(Counter(r["M"] for r in rows)))
    print("size of the exact fibre containing the minimum, histogram:", dict(Counter(r["fibreM"] for r in rows)))
    odd = [(r["p"], r["sizes"]) for r in rows if set(r["sizes"]) - {1, 2}]
    print(f"primes with an exact fibre of size other than 1, 2: {len(odd)}; first 12:", odd[:12])
    for name, test in (("p = 1 mod 24", lambda p: p % 24 == 1), ("p = 13 mod 24", lambda p: p % 24 == 13),
                       ("p = 5 mod 12", lambda p: p % 12 == 5)):
        sel = [r for r in rows if test(r["p"])]
        print(f"  {name}: {len(sel)} primes, largest fibre histogram", dict(Counter(r["mu"] for r in sel)),
              "; number of 4-fibres histogram", dict(Counter(r["sizes"].get(4, 0) for r in sel)),
              "; number of 3-fibres histogram", dict(Counter(r["sizes"].get(3, 0) for r in sel)))
    mism = [(r["p"], r["sizes"], r["fl_sizes"]) for r in rows if r["sizes"] != r["fl_sizes"]]
    print(f"primes where float clusters (tolerance {FLOAT_TOL}) differ from exact fibres:", mism)
    rows_gap = [r for r in rows if r["gap"] == r["gap"]]
    mg = min(rows_gap, key=lambda r: r["gap"])
    print("float gap between lambda_min and the next eigenvalue, times p^1.5: min, median, max over p >= 1000:",
          [round(float(x), 4) for x in np.quantile([r["gap"] * r["p"] ** 1.5 for r in rows_gap if r["p"] >= 1000], [0, 0.5, 1])])
    print(f"smallest float gap between lambda_min and the next eigenvalue: {mg['gap']:.3e} at p={mg['p']}")
    ms = min((r for r in rows if r["min_spacing"] == r["min_spacing"]), key=lambda r: r["min_spacing"])
    print(f"smallest float spacing between distinct eigenvalues: {ms['min_spacing']:.3e} at p={ms['p']}")
    worst = max(rows, key=lambda r: (2 * r["L"] - 1) / sqrt(r["p"]))
    print(f"float max of (2L-1)/sqrt(p): {(2 * worst['L'] - 1) / sqrt(worst['p']):.9f} at p={worst['p']}")
    print("float mass bound (A1): rows p, K=|M| bound G_M, best K, best bound G, G*sqrt(p), G/sqrt(p)")
    for r in rows:
        if r["p"] in (13, 17, 29, 37, 61, 73, 101, 149, 157, 401, 1009, 1997, 4013, 5009, 10009, 20021, 24593):
            print(f"  p={r['p']}: G_M={r['G_M']:.3e} Kbest={r['Kbest']} G={r['G']:.3e}"
                  f" G*sqrt(p)={r['G'] * sqrt(r['p']):.3f} G/sqrt(p)={r['G'] / sqrt(r['p']):.3e}")
    pos = [r for r in rows if r["p"] >= 29]
    print("  primes >= 29 with G <= 0:", [r["p"] for r in pos if r["G"] <= 0])
    print("  primes >= 29 with G_M <= 0:", [r["p"] for r in pos if r["G_M"] <= 0])
    lo = min(pos, key=lambda r: r["G"] * sqrt(r["p"]))
    hi = max(pos, key=lambda r: r["G"] * sqrt(r["p"]))
    print(f"  G*sqrt(p) over primes >= 29: min {lo['G'] * sqrt(lo['p']):.3f} at p={lo['p']},"
          f" max {hi['G'] * sqrt(hi['p']):.3f} at p={hi['p']}")
    top = [r for r in rows if r["p"] > 20000]
    print(f"  p > 20000: G between {min(r['G'] for r in top):.3e} and {max(r['G'] for r in top):.3e};"
          f" G_M between {min(r['G_M'] for r in top):.3e} and {max(r['G_M'] for r in top):.3e}")
    return rows


def section_beyond():
    print("== beyond: spot check above the analytic cutoff (not needed by the proof)")
    for start in (CUTOFF, 40000, 60000, 80000, 100000):
        p = start + 1
        while not (p % 4 == 1 and is_prime(p)):
            p += 1
        r = sieve_one(p)
        print(f"p={p}: exact fibre sizes {dict(sorted(r['sizes'].items()))}, float |M|={r['M']},"
              f" fibre of the minimum {r['fibreM']}, (2*mu+1)^2 < p: {(2 * r['mu'] + 1) ** 2 < p},"
              f" float gap to next eigenvalue {r['gap']:.3e}, mass bound G={r['G']:.3e}")
        assert r["mu"] <= 78 and (2 * r["mu"] + 1) ** 2 < p


# ---------------------------------------------------------------- rank

def section_rank():
    print("== rank: every fibre with the constant column, large place, all primes p = 1 mod 4 up to 400")
    for p in [q for q in range(5, 401, 4) if is_prime(q)]:
        n, g, minus = prime_minus_set(p)
        checks_on_minus(n, minus)
        for lower in (10 ** 12, 3 * 10 ** 12):
            ell, z = big_place(n, lower)
            res = eigen_residues(n, minus, ell, z)
            fib = fibres_of(res, n)
            bad = fibre_ranks(n, minus, ell, z, fib)
            sizes = dict(sorted(Counter(len(F) for F in fib.values()).items()))
            if lower == 10 ** 12:
                first = (sizes, sorted(map(tuple, fib.values())))
            else:
                assert first == (sizes, sorted(map(tuple, fib.values()))), "fibres differ between places"
            if p == 5:
                assert bad == [([1], 1)]
            else:
                assert not bad, (p, bad)
        print(f"p={p} n={n} fibre sizes {sizes} (same partition at two places): all blocks full column rank"
              if p > 5 else f"p=5: single block [1], rank 1 of 2 (equality case)")


# ---------------------------------------------------------------- powers

class Field:
    """F_{p^k} as F_p[x]/(f); elements are integers base p; own construction."""

    def __init__(self, p, k):
        self.p, self.k, self.q = p, k, p ** k
        q = self.q
        fs = prime_factors(q - 1)
        for code in range(q - 1, 0, -1):          # monic f = x^k + (digits of code), searched downward
            f = [(code // p ** i) % p for i in range(k)]
            if f[0] == 0:
                continue
            self.f = f
            for gcode in range(p, q) if k > 1 else range(2, p):
                gen = self.digits(gcode)
                # exact order test, then full enumeration below proves the ring is a field
                if all(self.power(gen, (q - 1) // r) != self.one() for r in fs) \
                        and self.power(gen, q - 1) == self.one():
                    exp, log, cur = [], {}, self.one()
                    for e in range(q - 1):
                        c = self.code(cur)
                        if c in log:
                            break
                        log[c] = e
                        exp.append(c)
                        cur = self.mul(cur, gen)
                    if len(exp) == q - 1 and cur == self.one():
                        self.exp, self.log, self.gen = exp, log, gen
                        return
                    break                          # ring not a field for this f
        raise RuntimeError("no field found")

    def one(self):
        return [1] + [0] * (self.k - 1)

    def digits(self, c):
        return [(c // self.p ** i) % self.p for i in range(self.k)]

    def code(self, v):
        return sum(d * self.p ** i for i, d in enumerate(v))

    def mul(self, a, b):
        p, k = self.p, self.k
        prod = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    prod[i + j] = (prod[i + j] + x * y) % p
        for d in range(2 * k - 2, k - 1, -1):
            t = prod[d]
            if t:
                prod[d] = 0
                for j in range(k):
                    prod[d - k + j] = (prod[d - k + j] - t * self.f[j]) % p
        return prod[:k]

    def power(self, a, e):
        r = self.one()
        while e:
            if e & 1:
                r = self.mul(r, a)
            a = self.mul(a, a)
            e >>= 1
        return r

    def minus_set(self):
        """k in Z/n with chi(1 - g^(2k)) = -1; chi by parity of the discrete logarithm."""
        q, p = self.q, self.p
        n = (q - 1) // 2
        minus = []
        for k in range(1, n):
            v = self.digits(self.exp[2 * k])
            w = [(-d) % p for d in v]
            w[0] = (1 - v[0]) % p
            if self.log[self.code(w)] % 2:
                minus.append(k)
        return n, minus


def section_powers():
    print("== powers: squares r^2 (both classes of r mod 4) and odd extensions; own field construction")
    for (p, k) in [(3, 2), (5, 2), (7, 2), (3, 4), (11, 2), (13, 2), (17, 2), (19, 2), (23, 2), (5, 4), (3, 6), (29, 2), (31, 2)]:
        F = Field(p, k)
        q = F.q
        r = isqrt(q)
        n, minus = F.minus_set()
        mset = checks_on_minus(n, minus)
        # subfield F_r^* = powers of g^(r+1) = (g^2)^((r+1)/2)
        sub = list(range(0, n, (r + 1) // 2))
        assert len(sub) == r - 1 and not (set(sub) & mset)        # exact: support in {1} u D_+
        b = float_eigen(n, minus)
        L = -b[1:].min()
        H = n * L / (n / 2 + L)
        M = [j for j in range(1, n) if b[j] < -L + 1e-7]
        ann = list(range(r - 1, n, r - 1))                         # characters trivial on F_r^*
        # exact: at a large place, b_j = -(r+1)/2 on the annihilator
        ell, z = big_place(n)
        res = eigen_residues(n, minus, ell, z)
        target = (-(r + 1) * pow(2, -1, ell)) % ell
        assert all(int(res[j]) == target for j in ann)
        fibM = [j for j in range(1, n) if int(res[j]) == target]
        bad = fibre_ranks(n, minus, ell, z, fibres_of(res, n))
        deficient = [(len(Fb), rk) for Fb, rk in bad]
        print(f"q={p}^{k}={q} r={r} (r mod 4 = {r % 4}) n={n}: subfield row exact, T=r-1={r - 1};"
              f" float L={L:.9f} vs (r+1)/2={(r + 1) / 2}; float H={H:.9f};"
              f" |M| float={len(M)}, exact fibre of -(r+1)/2 has {len(fibM)},"
              f" annihilator has {len(ann)}, contained: {set(ann) <= set(M)};"
              f" rank-deficient blocks (size, rank): {deficient}")
        assert abs(L - (r + 1) / 2) < 1e-8 and set(ann) <= set(M) and set(M) == set(fibM)
        assert any(set(ann) <= set(Fb) for Fb, _ in bad)
    for (p, k) in [(5, 3), (13, 3), (5, 5), (17, 3)]:
        F = Field(p, k)
        q = F.q
        n, minus = F.minus_set()
        checks_on_minus(n, minus)
        b = float_eigen(n, minus)
        L = -b[1:].min()
        H = n * L / (n / 2 + L)
        M = [j for j in range(1, n) if b[j] < -L + 1e-7]
        ell, z = big_place(n)
        res = eigen_residues(n, minus, ell, z)
        fib = fibres_of(res, n)
        sizes = dict(sorted(Counter(len(Fb) for Fb in fib.values()).items()))
        # Frobenius: multiplication by p on Z/n permutes each fibre
        assert all({(p * j) % n for j in Fb} == set(Fb) for Fb in fib.values())
        mu = max(sizes)
        t0 = time.time()
        if n <= 1200:
            bad = fibre_ranks(n, minus, ell, z, fib)
        else:   # only the fibre of the minimum (the full sweep is cubic in pure Python)
            Fm = fib[int(res[M[0]])]
            bad = fibre_ranks(n, minus, ell, z, {0: Fm})
        dom = (2 * mu + 1) ** 2 < q
        print(f"q={p}^{k}={q} n={n}: exact fibre sizes {sizes}; |M| float={len(M)};"
              f" float L={L:.6f}, (1+sqrt q)/2={(1 + sqrt(q)) / 2:.6f}, float H={H:.6f};"
              f" rank-deficient blocks: {bad}; criterion (4) with mu={mu}: {dom}"
              f" ({'all fibres' if n <= 1200 else 'minimum fibre only'}, {time.time() - t0:.0f}s)")
        assert not bad


if __name__ == "__main__":
    want = sys.argv[1:] or ["jacobi", "pattern", "sieve", "rank", "powers", "beyond"]
    for name in want:
        t0 = time.time()
        globals()["section_" + name]()
        print(f"[{name} done in {time.time() - t0:.0f}s]\n", flush=True)
