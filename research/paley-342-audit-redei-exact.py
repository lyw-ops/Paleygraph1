#!/usr/bin/env python3
"""R342 line B2 audit: exact checks of the identities and explicit thresholds.

Modes
  identities PMAX       exact integer checks of the inversion identity, the
                        anchored decomposition H(V) = sum_a S(V_a), and the
                        trace identities tr S_A^2 = v(v-1), tr S_A^3 = H(A),
                        (S_A^2)_{ab} = P_ab(A), for all primes p = 1 mod 4 up
                        to PMAX (inversion identity on all triples) and random
                        sets.
  thresholds PMAX       for every prime p = 1 mod 4 up to min(PMAX, 20000) and
                        every 25th such prime above 20000, the bound on
                        ||T_A|| over all A in F_p with |A| <= floor(1.03 sqrt p)
                        that the proof of Sections 4.1, 4.2, 4.4 gives when
                        (1') is evaluated exactly at finite p (integers), for
                        t = floor(0.99 sqrt p) (the report's choice) and for
                        the best admissible t.  Reports the last prime at
                        which the proof does not give 0.995.
  constants             the decimal constants of Sections 4.1 and 4.4.

Integer arithmetic except the last comparison of Section 4.4, which uses
60-digit decimal arithmetic.
"""
import sys
import random
from decimal import Decimal, getcontext
from math import isqrt

getcontext().prec = 60


def primes_1mod4(lo, hi):
    out = []
    for p in range(max(5, lo), hi + 1):
        if p % 4 != 1:
            continue
        if all(p % d for d in range(2, isqrt(p) + 1)):
            out.append(p)
    return out


def legendre_table(p):
    chi = [0] * p
    for x in range(1, p):
        chi[x * x % p] = 1
    for x in range(1, p):
        if chi[x] == 0:
            chi[x] = -1
    return chi


def S_of(V, chi, p):
    return sum(chi[(x - y) % p] for x in V for y in V)


def H_of(V, chi, p):
    return sum(chi[(a - x) * (x - y) * (y - a) % p] for a in V for x in V for y in V)


def identities(pmax, seed=1):
    rng = random.Random(seed)
    nchk = 0
    for p in primes_1mod4(5, pmax):
        chi = legendre_table(p)
        inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]
        assert chi[p - 1] == 1
        # inversion identity on all triples with a = 0 (translation invariance)
        # and a sample of other anchors
        anchors = [0] + [rng.randrange(p) for _ in range(3)]
        for a in anchors:
            for x in range(p):
                if x == a:
                    continue
                ux = inv[(x - a) % p]
                for y in range(p):
                    if y == a:
                        continue
                    uy = inv[(y - a) % p]
                    tau = chi[(a - x) * (x - y) * (y - a) % p]
                    assert chi[(ux - uy) % p] == tau
                    nchk += 1
        # anchored decomposition and traces on random sets
        r = p ** 0.5
        for _ in range(6):
            v = rng.randint(3, max(3, min(p - 1, int(2 * r) + 2)))
            V = rng.sample(range(p), v)
            H = H_of(V, chi, p)
            tot = 0
            for a in V:
                Va = [inv[(x - a) % p] for x in V if x != a]
                assert len(set(Va)) == v - 1
                tot += S_of(Va, chi, p)
            assert tot == H
            # traces of the integer matrix S_A
            S = [[chi[(x - y) % p] for y in V] for x in V]
            S2 = [[sum(S[i][k] * S[k][j] for k in range(v)) for j in range(v)] for i in range(v)]
            assert sum(S2[i][i] for i in range(v)) == v * (v - 1)
            tr3 = sum(S2[i][k] * S[k][i] for i in range(v) for k in range(v))
            assert tr3 == H
            for i in range(v):
                for j in range(v):
                    a, b = V[i], V[j]
                    Pab = sum(chi[(x - a) * (x - b) % p] for x in V)
                    assert S2[i][j] == Pab
            nchk += 1
    print(f"identities: all assertions passed up to p = {pmax}; {nchk} checks")


def best_phi(p, t):
    """max over integers k >= 0 with 2k < g of (k+1)(n - (p - g + k - 1))."""
    n = (p - 1) // 2
    g = t * (t - 1)
    c = n - p + g + 1  # (k+1)(c - k)
    best = 0
    kmax = (g - 1) // 2
    # concave in k; check near the vertex and the ends
    cand = {0, kmax}
    kv = (c - 1) // 2
    for k in (kv - 1, kv, kv + 1, kv + 2):
        if 0 <= k <= kmax:
            cand.add(k)
    for k in cand:
        val = (k + 1) * (c - k)
        if val > best:
            best = val
    return best


def min_minority(L, phi):
    """least integer m0 in [0, L/2] such that every B with B(L-B) >= phi has
    min(B, L-B) >= m0."""
    if phi <= 0:
        return 0
    lo, hi = 0, L // 2
    # find least m with m(L-m) >= phi
    if hi * (L - hi) < phi:
        return None  # impossible: (1') contradicts the existence of the set
    while lo < hi:
        mid = (lo + hi) // 2
        if mid * (L - mid) >= phi:
            hi = mid
        else:
            lo = mid + 1
    return lo


def rho_bound(p, t):
    """the proportion bound |S(V)| <= rho v(v-1) for |V| >= t given by (1')."""
    if t < 2 or t * t >= p:
        return Decimal(1)
    L = t * (t - 1)
    phi = best_phi(p, t)
    m0 = min_minority(L, phi)
    if m0 is None:
        return Decimal(0)
    return Decimal(L - 2 * m0) / Decimal(L)


def u_bound(b, d):
    """largest u in [0, sqrt b] with u^3 - (b - u^2)^{3/2} <= d (bisection)."""
    sb = b.sqrt()
    lo, hi = Decimal(0), sb
    f = lambda u: u ** 3 - (max(b - u * u, Decimal(0))).sqrt() ** 3
    if f(hi) <= d:
        return hi
    for _ in range(70):
        mid = (lo + hi) / 2
        if f(mid) <= d:
            lo = mid
        else:
            hi = mid
    return hi


def norm_bound(p, v, t_choice):
    """the bound on ||T_A|| for |A| = v given by Frobenius and, if v >= t+1,
    by (2) and (5)."""
    P = Decimal(p)
    b = Decimal(v * (v - 1)) / P
    frob = b.sqrt()
    if t_choice == "report":
        t = int((Decimal("0.99") * P.sqrt()).to_integral_value(rounding="ROUND_FLOOR"))
        if v - 1 < t:
            return frob, None
    else:
        t = min(v - 1, isqrt(p - 1))
    if frob <= Decimal("0.995"):
        return frob, (t, None)
    rho = rho_bound(p, t)
    d = rho * Decimal(v * (v - 1) * (v - 2)) / (P * P.sqrt())
    return min(frob, u_bound(b, d)), (t, rho)


def primes_list(pmax, dense=20000, step=25):
    ps = primes_1mod4(5, min(pmax, dense))
    if pmax > dense:
        more = [q for q in range(dense + 1, pmax + 1) if q % 4 == 1 and all(q % d for d in range(2, isqrt(q) + 1))]
        ps += more[::step] + ([more[-1]] if more and more[-1] not in more[::step] else [])
    return ps


def thresholds(pmax, dense=20000):
    last_fail = {"report": None, "best": None}
    rows = []
    for p in primes_list(pmax, dense):
        vmax = int((Decimal("1.03") * Decimal(p).sqrt()).to_integral_value(rounding="ROUND_FLOOR"))
        res = {}
        for choice in ("report", "best"):
            worst = Decimal(0)
            wv = None
            for v in range(2, vmax + 1):
                nb, info = norm_bound(p, v, choice)
                if nb > worst:
                    worst, wv = nb, v
            res[choice] = (worst, wv)
            if worst > Decimal("0.995"):
                last_fail[choice] = p
        rows.append((p, res))
    for p, res in rows:
        if p in (101, 401, 1009, 4001, 10009) or p == rows[-1][0] or p in last_fail.values():
            print(p, {k: (float(v[0]), v[1]) for k, v in res.items()})
    print("last prime p = 1 mod 4 <=", pmax, "at which the proof does not give ||T_A|| <= 0.995:", last_fail)
    # report's t: also the asymptotic proportion
    for p in (4001, 10009, 100003, 1000033, 10000009):
        if p % 4 != 1:
            continue
        t = int((Decimal("0.99") * Decimal(p).sqrt()).to_integral_value(rounding="ROUND_FLOOR"))
        print("p", p, "t", t, "rho(report t)", float(rho_bound(p, t)), "rho(best t)", float(rho_bound(p, isqrt(p - 1))))


def constants():
    D = Decimal
    print("0.24*(0.9801-0.5-0.24) =", D("0.24") * (D("0.9801") - D("0.5") - D("0.24")))
    print("vertex value (0.4801/2)^2 =", (D("0.4801") / 2) ** 2)
    print("0.06*0.94*0.9801^2 =", D("0.06") * D("0.94") * D("0.9801") ** 2)
    print("0.995^3 - (1.03^2-0.995^2)^(3/2) =", D("0.995") ** 3 - (D("1.03") ** 2 - D("0.995") ** 2).sqrt() ** 3)
    print("0.88*1.03^3 =", D("0.88") * D("1.03") ** 3)
    # with (1) instead of (1'): budget 2k
    best = max((k / D(1000)) * (D("0.4801") - 2 * k / D(1000)) for k in range(1, 400))
    print("with (1): max_c c(0.4801-2c) =", best)
    # resulting minority proportion x: x(1-x) L^2 = best p^2, L = 0.9801 p
    y = best / D("0.9801") ** 2
    x = (1 - (1 - 4 * y).sqrt()) / 2
    print("  minority proportion from (1) =", x, " rho =", 1 - 2 * x, " rho*1.03^3 =", (1 - 2 * x) * D("1.03") ** 3)
    # largest support scale K for which the report's 0.88 still works at u = 0.995
    for K in ("1.03", "1.035", "1.04"):
        K = D(K)
        print("K", K, "f(0.995) =", D("0.995") ** 3 - (K * K - D("0.995") ** 2).sqrt() ** 3, "0.88K^3 =", D("0.88") * K ** 3)
    # Chebyshev sampling error in Section 4.3 at the edge s = 0.995 r
    print("Chebyshev constant 0.12*0.99^3*1.03/0.005^2 =", D("0.12") * D("0.99") ** 3 * D("1.03") / D("0.005") ** 2)


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "identities":
        identities(int(sys.argv[2]))
    elif mode == "thresholds":
        thresholds(int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 20000)
    elif mode == "constants":
        constants()
