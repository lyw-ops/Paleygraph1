#!/usr/bin/env python3
"""R341 line B, second audit: the Redei-remainder matrix T(Y) itself.

Objects of research/gpt-direction-theorems-341.md, Sections 4.1 and 4.2:
  R(X, Y) = prod_{a, b in A} (X - a + Y b),  M = m^2,  g = M - m,
  E_i(X, Y) = remainder of (X^p - X) X^i modulo R in X,  0 <= i <= k,
  T_{l, i}(Y) = [X^l] E_i,  g - k + 1 <= l <= M - 1.

Modes
  rank PMAX SETS SEED
      Y = 0 only (univariate, exact mod p): rank of T(0) for every k from 0
      up to M - 2, for all primes p <= PMAX, all admissible m, on the
      progression, a geometric progression and SETS random sets.  Reports
      whether the rank is k + 1 for every k with 2k < g (the claim) and the
      first k at which the rank drops.
  minor PMAX KCAP SETS SEED
      full bivariate computation for primes p <= PMAX: the Y-degree bound of
      every remainder coefficient, a (k+1)-minor P(Y) with P(0) != 0, its
      degree against (k+1)(p - g + 2k - 1), the order of vanishing of P at
      every u in F_p against (k + 1 - j(u))_+, and the nullity of T(u).
  square RMAX
      control at q = r^2 with A inside F_r (so all arithmetic is in F_r):
      remainders of (X^q - X) X^i modulo prod (X - a)^m; rank of the analogue
      of T(0).

All arithmetic is exact modular integer arithmetic.
"""
import json
import random
import sys
import time


def primes_upto(n):
    return [q for q in range(2, n + 1) if all(q % d for d in range(2, int(q ** 0.5) + 1))]


def rank_mod(rows, p):
    """Rank of a matrix (list of rows) over F_p; also returns pivot rows."""
    rows = [r[:] for r in rows]
    nr = len(rows)
    nc = len(rows[0]) if rows else 0
    order = list(range(nr))
    rk = 0
    piv_rows = []
    for c in range(nc):
        pr = None
        for i in range(rk, nr):
            if rows[i][c] % p:
                pr = i
                break
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        order[rk], order[pr] = order[pr], order[rk]
        inv = pow(rows[rk][c], p - 2, p)
        rk_row = [x * inv % p for x in rows[rk]]
        rows[rk] = rk_row
        for i in range(nr):
            if i != rk and rows[i][c]:
                f = rows[i][c]
                ri = rows[i]
                rows[i] = [(x - f * y) % p for x, y in zip(ri, rk_row)]
        piv_rows.append(order[rk])
        rk += 1
    return rk, piv_rows


def poly_from_roots(roots, p):
    P = [1]
    for r in roots:
        Q = [0] * (len(P) + 1)
        for i, c in enumerate(P):
            Q[i + 1] = (Q[i + 1] + c) % p
            Q[i] = (Q[i] - r * c) % p
        P = Q
    return P


def power_remainders(R0, n, top, p):
    """X^e mod R0 for e = 0..top (R0 monic of degree n); list of length-n lists."""
    out = []
    cur = [0] * n
    cur[0] = 1
    out.append(cur)
    for _ in range(top):
        new = [0] + cur
        c = new[n]
        if c:
            new = [(x - c * y) % p for x, y in zip(new, R0)]
        cur = new[:n]
        out.append(cur)
    return out


def remainders_at_zero(A, p, kmax, char_power=None):
    """E_i(X, 0) for i = 0..kmax: remainder of (X^N - X) X^i mod prod (X-a)^m,
    N = p unless char_power is given (square control: N = q = p^2)."""
    m = len(A)
    M = m * m
    N = p if char_power is None else char_power
    R0 = poly_from_roots([a for a in A for _ in range(m)], p)
    if N + kmax <= 200000:
        pw = power_remainders(R0, M, N + kmax, p)
        hi = pw[N:]
        lo = pw
    else:
        raise ValueError("too large")
    E = []
    for i in range(kmax + 1):
        E.append([(x - y) % p for x, y in zip(hi[i], lo[i + 1])])
    return E


def t0_rank_profile(A, p, kmax, char_power=None):
    m = len(A)
    M = m * m
    g = M - m
    E = remainders_at_zero(A, p, kmax, char_power)
    prof = []
    for k in range(kmax + 1):
        lo = max(0, g - k + 1)
        rows = [[E[i][l] for i in range(k + 1)] for l in range(lo, M)]
        rk, _ = rank_mod(rows, p)
        prof.append(rk)
    return prof


def run_rank(pmax, nsets, seed):
    rng = random.Random(seed)
    t0 = time.time()
    tot = 0
    bad = 0
    for p in primes_upto(pmax):
        if p < 5:
            continue
        m = 2
        while m * m < p:
            M = m * m
            g = M - m
            kmax = M - 2
            sets = [list(range(m))]
            # geometric progression of a primitive root
            for r in range(2, p):
                if len({pow(r, e, p) for e in range(p - 1)}) == p - 1:
                    break
            sets.append(sorted(pow(r, e, p) for e in range(m)))
            for _ in range(nsets):
                sets.append(sorted(rng.sample(range(p), m)))
            first_drop = {}
            claim_ok = True
            for A in sets:
                prof = t0_rank_profile(A, p, kmax)
                tot += 1
                ok = all(prof[k] == k + 1 for k in range(kmax + 1) if 2 * k < g)
                if not ok:
                    claim_ok = False
                    bad += 1
                    print(json.dumps({"p": p, "m": m, "A": A, "claim_fails": True,
                                      "profile": prof}))
                fd = next((k for k in range(kmax + 1) if prof[k] < k + 1), None)
                first_drop[fd] = first_drop.get(fd, 0) + 1
            print(json.dumps({"p": p, "m": m, "g": g, "sets": len(sets),
                              "claim_full_rank_for_2k_lt_g": claim_ok,
                              "largest_claimed_k": (g - 1) // 2,
                              "first_k_with_rank_drop_histogram":
                                  {str(k): v for k, v in sorted(first_drop.items(),
                                                                key=lambda kv: (kv[0] is None, kv[0]))}}))
            m += 1
    print(json.dumps({"summary": "rank", "pmax": pmax, "sets": tot, "claim_failures": bad,
                      "seconds": round(time.time() - t0, 1)}))


# ----------------------------------------------------------- bivariate part

def ymul(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    out = [v % p for v in out]
    while out and out[-1] == 0:
        out.pop()
    return out


def yadd(a, b, p, sign=1):
    n = max(len(a), len(b))
    out = [0] * n
    for i, x in enumerate(a):
        out[i] = x
    for i, y in enumerate(b):
        out[i] = (out[i] + sign * y) % p
    while out and out[-1] == 0:
        out.pop()
    return out


def redei(A, p):
    """R(X, Y) as a list over X-degree of Y-polynomials (lists)."""
    R = [[1]]
    for a in A:
        for b in A:
            # multiply by (X + (b Y - a))
            lin = [(-a) % p, b % p]
            new = [[] for _ in range(len(R) + 1)]
            for d, c in enumerate(R):
                new[d + 1] = yadd(new[d + 1], c, p)
                new[d] = yadd(new[d], ymul(c, lin, p), p)
            R = new
    return R


def bivariate_remainders(A, p, kmax):
    m = len(A)
    M = m * m
    R = redei(A, p)
    assert R[M] == [1]
    # total degree of every monomial of R is at most M
    assert all(len(R[d]) - 1 <= M - d for d in range(M + 1))
    pw = []
    cur = [[] for _ in range(M)]
    cur[0] = [1]
    pw.append(cur)
    for _ in range(p + kmax):
        new = [[]] + cur
        top = new[M]
        if top:
            for d in range(M):
                new[d] = yadd(new[d], ymul(top, R[d], p), p, sign=-1)
        cur = new[:M]
        pw.append(cur)
    E = []
    for i in range(kmax + 1):
        E.append([yadd(pw[p + i][d], pw[i + 1][d], p, sign=-1) for d in range(M)])
    return E


def yeval(a, u, p):
    v = 0
    for c in reversed(a):
        v = (v * u + c) % p
    return v


def poly_det(rows, p):
    """Determinant of a square matrix of Y-polynomials, by expansion along
    columns with memoization on the set of used rows."""
    n = len(rows)
    memo = {}

    def rec(col, used):
        if col == n:
            return [1]
        key = used
        if key in memo:
            return memo[key]
        tot = []
        sign = 1
        for r in range(n):
            if used >> r & 1:
                continue
            if rows[r][col]:
                sub = rec(col + 1, used | (1 << r))
                tot = yadd(tot, ymul(rows[r][col], sub, p), p, sign=sign)
            sign = -sign
        memo[key] = tot
        return tot

    return rec(0, 0)


def root_order(P, u, p):
    """Order of vanishing of P at Y = u (P nonzero)."""
    P = P[:]
    o = 0
    while P:
        # synthetic division by (Y - u)
        q = [0] * (len(P) - 1)
        rem = 0
        for i in range(len(P) - 1, -1, -1):
            rem = (rem * u + P[i]) % p
            if i > 0:
                q[i - 1] = rem
        if rem:
            break
        o += 1
        P = q
    return o


def jprofile(A, p):
    M = len(A) ** 2
    return [M - len({(a - u * b) % p for a in A for b in A}) for u in range(p)]


def run_minor(pmax, kcap, nsets, seed):
    rng = random.Random(seed)
    t0 = time.time()
    cases = 0
    fails = 0
    for p in primes_upto(pmax):
        if p < 5:
            continue
        m = 2
        while m * m < p:
            M = m * m
            g = M - m
            kmax = min(kcap, (g - 1) // 2)
            sets = [list(range(m))]
            for _ in range(nsets):
                sets.append(sorted(rng.sample(range(p), m)))
            for A in sets:
                js = jprofile(A, p)
                E = bivariate_remainders(A, p, kmax)
                # (i) total degree bound: deg_Y [X^l] E_i <= p + i - l
                deg_ok = all(len(E[i][l]) - 1 <= p + i - l
                             for i in range(kmax + 1) for l in range(M))
                max_excess = max(len(E[i][l]) - 1 - (p + i - l)
                                 for i in range(kmax + 1) for l in range(M))
                for k in range(kmax + 1):
                    rows_idx = list(range(g - k + 1, M))
                    T0 = [[yeval(E[i][l], 0, p) for i in range(k + 1)] for l in rows_idx]
                    rk, piv = rank_mod(T0, p)
                    rec = {"p": p, "m": m, "k": k, "A": A, "rank_T0": rk,
                           "deg_bound_ok": deg_ok, "max_degree_excess": max_excess}
                    cases += 1
                    if rk < k + 1:
                        rec["FAIL"] = "rank"
                        fails += 1
                        print(json.dumps(rec))
                        continue
                    sel = sorted(piv)
                    sel_rows = [rows_idx[t] for t in sel]
                    Tsel = [[E[i][l] for i in range(k + 1)] for l in sel_rows]
                    P = poly_det(Tsel, p)
                    degP = len(P) - 1
                    budget = (k + 1) * (p - g + 2 * k - 1)
                    refined = sum(p + i for i in range(k + 1)) - sum(sel_rows)
                    need = [max(0, k + 1 - j) for j in js]
                    orders = [root_order(P, u, p) for u in range(p)]
                    # nullity of the full-row matrix T(u) (rows g-k+1..M-1)
                    null = []
                    for u in range(p):
                        Tu = [[yeval(E[i][l], u, p) for i in range(k + 1)] for l in rows_idx]
                        null.append(k + 1 - rank_mod(Tu, p)[0])
                    ok = (P and yeval(P, 0, p) != 0 and degP <= budget and degP <= refined
                          and all(o >= nd for o, nd in zip(orders, need))
                          and all(nl >= nd for nl, nd in zip(null, need))
                          and sum(need) <= degP and deg_ok)
                    rec.update({"rows": sel_rows, "deg_P": degP, "budget": budget,
                                "refined_budget": refined, "lhs_of_1": sum(need),
                                "sum_root_orders_in_Fp": sum(orders),
                                "nullity_equals_need_everywhere": null == need,
                                "orders_equal_need_everywhere": orders == need,
                                "ok": bool(ok)})
                    if not ok:
                        rec["FAIL"] = "minor"
                        fails += 1
                    print(json.dumps(rec))
            m += 1
    print(json.dumps({"summary": "minor", "pmax": pmax, "kcap": kcap, "cases": cases,
                      "failures": fails, "seconds": round(time.time() - t0, 1)}))


def run_square(rmax):
    """A inside F_r, q = r^2: analogue of T(0) with X^q - X.  The coefficients
    stay in F_r, so the rank over F_q equals the rank over F_r."""
    for r in primes_upto(rmax):
        if r < 5:
            continue
        q = r * r
        for m in sorted({r - 1, r - 2, (r + 1) // 2}):
            if m < 2:
                continue
            A = list(range(m))
            M = m * m
            g = M - m
            kmax = (g - 1) // 2
            prof = t0_rank_profile(A, r, kmax, char_power=q)
            deficient = [k for k in range(kmax + 1) if prof[k] < k + 1]
            # control: the same set, same m, at a prime p near q
            p = next(x for x in range(q, 2 * q) if all(x % d for d in range(2, int(x ** 0.5) + 1)))
            profp = t0_rank_profile(A, p, kmax)
            print(json.dumps({"r": r, "q": q, "m": m, "g": g, "kmax": kmax,
                              "ks_with_rank_deficiency": len(deficient),
                              "first_deficient_k": deficient[0] if deficient else None,
                              "rank_at_k0": prof[0],
                              "max_deficiency": max(k + 1 - prof[k] for k in range(kmax + 1)),
                              "control_prime": p,
                              "control_prime_full_rank_all_k":
                                  all(profp[k] == k + 1 for k in range(kmax + 1))}))


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "rank":
        run_rank(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    elif mode == "minor":
        run_minor(int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif mode == "square":
        run_square(int(sys.argv[2]))
    else:
        raise SystemExit("unknown mode")
