"""R341 line A: exact checks for the Wronskian Stepanov inequality (Theorem W).

All arithmetic is exact (polynomials over F_p, python-flint nmod_poly); the only
randomness is seeded.  Output: one JSON object per line on stdout.

Row kinds
  wronskian   for a set A in F_p and rho: degrees of the polynomials f_s, degree
              of the Wronskian W, order of W at every point of A, and the
              predicted lower bound r_b (kappa - rho - 1 + r_b).
  bipartite   the same for points X and shifts Y (disjoint sets, tau_x = 1).
  inequality  the inequality of Theorem W checked for every subset of F_p of
              size >= 2 (p = 5, 13, 17) and for seeded random subsets.
  table_m1    Corollary M against the exhaustive maxima M(p) of R327 section 6.
  square      control: A = F_r inside F_{r^2}; the polynomials f_s and W.
  general_d   Theorem W with a general exponent d (good pair: (x-y)^d = 1).
  table_bounds  Corollary M at larger primes against Hanson-Petridis and the
              second moment; the constant of Corollary R for several eps
              (the last column is binary64, everything else is integer).

Replay (about ten seconds, deterministic, 149 lines; the last line is the
summary and must read "all_ok": true):
  .venv/bin/python -B research/paley-341-stepanov-wronskian-check.py
"""
import json
import random

from flint import nmod_poly


def chi(x, p):
    x %= p
    if x == 0:
        return 0
    return 1 if pow(x, (p - 1) // 2, p) == 1 else -1


def hp_polys(Y, p, rho, expo_d):
    """f_s(t) = sum_{a in Y} a^s (t-a)^(expo_d+kappa) / omega'(a), s = 0..rho,
    with the constant (-1)^kappa subtracted from f_rho; kappa = |Y| - 1 - rho."""
    n = len(Y)
    kappa = n - 1 - rho
    t = nmod_poly([0, 1], p)
    fs = []
    for s in range(rho + 1):
        f = nmod_poly([0], p)
        for a in Y:
            w = 1
            for b in Y:
                if b != a:
                    w = w * (a - b) % p
            c = pow(a, s, p) * pow(w, p - 2, p) % p
            f += c * (t - a) ** (expo_d + kappa)
        if s == rho:
            f -= nmod_poly([(-1) ** kappa % p], p)
        fs.append(f)
    return fs, kappa


def det_poly(M, p):
    k = len(M)
    if k == 1:
        return M[0][0]
    res = nmod_poly([0], p)
    for j in range(k):
        if M[0][j] == 0:
            continue
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = M[0][j] * det_poly(minor, p)
        res = res + term if j % 2 == 0 else res - term
    return res


def wronskian(fs, p):
    k = len(fs)
    M = []
    for f in fs:
        row = [f]
        for _ in range(1, k):
            row.append(row[-1].derivative())
        M.append(row)
    return det_poly(M, p)


def order_at(W, b, p):
    if W == 0:
        return None
    lin = nmod_poly([(-b) % p, 1], p)
    o = 0
    while True:
        q, r = divmod(W, lin)
        if r != 0:
            return o
        W = q
        o += 1


def bad_degrees(X, Y, p, expo_d=None):
    """number of y in Y, y != x, with (x-y)^d != 1 (d = (p-1)/2 by default)."""
    if expo_d is None:
        expo_d = (p - 1) // 2
    return {x: sum(1 for y in Y if y != x and pow((x - y) % p, expo_d, p) != 1)
            for x in X}


def lhs_theorem_w(deltas, n, rho, extra=0):
    """sum_b max(0, r_b (kappa + extra - rho - 1 + r_b)), kappa = n - 1 - rho."""
    kappa = n - 1 - rho
    tot = 0
    for dl in deltas:
        r = max(0, rho + 1 - dl)
        tot += max(0, r * (kappa + extra - rho - 1 + r))
    return tot


def row_wronskian(A, p, rho, label):
    n = len(A)
    d = (p - 1) // 2
    fs, kappa = hp_polys(A, p, rho, d)
    W = wronskian(fs, p)
    dl = bad_degrees(A, A, p)
    pts = []
    ok = W != 0 and W.degree() == (rho + 1) * (d - rho)
    ok = ok and [f.degree() for f in fs] == [d - rho + s for s in range(rho + 1)]
    for b in A:
        r = max(0, rho + 1 - dl[b])
        pred = max(0, r * (kappa - rho - 1 + r))
        o = order_at(W, b, p)
        pts.append([b, dl[b], pred, o])
        ok = ok and o is not None and o >= pred
    return {"kind": "wronskian", "label": label, "p": p, "n": n, "rho": rho,
            "kappa": kappa, "deg_f": [f.degree() for f in fs],
            "deg_W": W.degree(), "deg_W_predicted": (rho + 1) * (d - rho),
            "sum_orders": sum(x[3] for x in pts),
            "sum_predicted": sum(x[2] for x in pts),
            "points_b_delta_pred_order": pts, "ok": ok}


def row_bipartite(X, Y, p, rho, label):
    assert not set(X) & set(Y)
    n = len(Y)
    d = (p - 1) // 2
    fs, kappa = hp_polys(Y, p, rho, d)
    W = wronskian(fs, p)
    dl = bad_degrees(X, Y, p)
    pts = []
    ok = W != 0 and W.degree() == (rho + 1) * (d - rho)
    for x in X:
        r = max(0, rho + 1 - dl[x])
        pred = max(0, r * (kappa + 1 - rho - 1 + r))
        o = order_at(W, x, p)
        pts.append([x, dl[x], pred, o])
        ok = ok and o is not None and o >= pred
    return {"kind": "bipartite", "label": label, "p": p, "points": len(X),
            "shifts": n, "rho": rho, "kappa": kappa, "deg_W": W.degree(),
            "sum_orders": sum(x[3] for x in pts),
            "sum_predicted": sum(x[2] for x in pts), "ok": ok}


def row_general_d(X, Y, p, dd, rho, label):
    """Theorem W for exponent dd; X and Y arbitrary (tau_x = 1 iff x not in Y)."""
    n = len(Y)
    fs, kappa = hp_polys(Y, p, rho, dd)
    W = wronskian(fs, p)
    dl = bad_degrees(X, Y, p, dd)
    ok = W != 0 and W.degree() == (rho + 1) * (dd - rho)
    ok = ok and [f.degree() for f in fs] == [dd - rho + s for s in range(rho + 1)]
    so = sp = 0
    Yset = set(Y)
    for x in X:
        tau = 0 if x in Yset else 1
        r = max(0, rho + 1 - dl[x])
        pred = max(0, r * (kappa + tau - rho - 1 + r))
        o = order_at(W, x, p)
        ok = ok and o is not None and o >= pred
        so += o
        sp += pred
    return {"kind": "general_d", "label": label, "p": p, "d": dd,
            "points": len(X), "shifts": n, "rho": rho, "kappa": kappa,
            "deg_W": W.degree(), "deg_W_predicted": (rho + 1) * (dd - rho),
            "sum_orders": so, "sum_predicted": sp,
            "bound": (rho + 1) * (dd - rho), "ok": ok}


def greedy_good_set(p, dd, size, rng):
    """a set with many pairs (x-y)^dd = 1, built greedily (seeded)."""
    A = [rng.randrange(p)]
    cand = list(range(p))
    rng.shuffle(cand)
    for x in cand:
        if len(A) >= size:
            break
        if x in A:
            continue
        bad = sum(1 for a in A if pow((x - a) % p, dd, p) != 1
                  or pow((a - x) % p, dd, p) != 1)
        if bad <= 1:
            A.append(x)
    return A


def check_inequality_all_subsets(p):
    d = (p - 1) // 2
    sq = [chi(x, p) for x in range(p)]
    checked = 0
    worst = None
    violations = 0
    cor_checked = 0
    cor_violations = 0
    for mask in range(1, 1 << p):
        A = [i for i in range(p) if mask >> i & 1]
        n = len(A)
        if n < 2:
            continue
        deltas = [sum(1 for a in A if a != b and sq[(b - a) % p] == -1) for b in A]
        for rho in range(0, n):
            kappa = n - 1 - rho
            if kappa > d or rho > d or kappa < 1:
                continue
            lhs = lhs_theorem_w(deltas, n, rho)
            rhs = (rho + 1) * (d - rho)
            checked += 1
            if lhs > rhs:
                violations += 1
            slack = rhs - lhs
            if worst is None or slack < worst[0]:
                worst = [slack, A, rho]
        # Corollary R, exact: n^2 (1 - 2 sqrt(eps(1-eps))) <= d + 2n for
        # n <= d + 1 and E <= n^2/2, i.e. L <= 0 or L^2 <= 4 E (n^2 - E),
        # with L = n^2 - d - 2n and E the number of bad ordered pairs.
        E = sum(deltas)
        if n <= d + 1 and 2 * E <= n * n:
            cor_checked += 1
            L = n * n - d - 2 * n
            if L > 0 and L * L > 4 * E * (n * n - E):
                cor_violations += 1
    return {"kind": "inequality", "mode": "all_subsets", "p": p,
            "instances": checked, "violations": violations,
            "min_slack_set_rho": worst,
            "corollary_R_instances": cor_checked,
            "corollary_R_violations": cor_violations,
            "ok": violations == 0 and cor_violations == 0}


def check_inequality_random(p, sizes, trials, seed):
    rng = random.Random(seed)
    d = (p - 1) // 2
    sq = [chi(x, p) for x in range(p)]
    checked = 0
    violations = 0
    worst = None
    for n in sizes:
        for _ in range(trials):
            # near-cliques by greedy growth from a random start, then noise
            A = [rng.randrange(p)]
            cand = list(range(p))
            rng.shuffle(cand)
            budget = rng.choice([0, 0, 1, 2, 3, 5, 8])
            for x in cand:
                if len(A) >= n:
                    break
                if x in A:
                    continue
                bad = sum(1 for a in A if sq[(x - a) % p] == -1)
                if bad <= budget:
                    A.append(x)
            if len(A) < 2:
                continue
            m = len(A)
            deltas = [sum(1 for a in A if a != b and sq[(b - a) % p] == -1) for b in A]
            for rho in range(0, m):
                kappa = m - 1 - rho
                if kappa > d or rho > d or kappa < 1:
                    continue
                lhs = lhs_theorem_w(deltas, m, rho)
                rhs = (rho + 1) * (d - rho)
                checked += 1
                if lhs > rhs:
                    violations += 1
                slack = rhs - lhs
                if worst is None or slack < worst[0]:
                    worst = [slack, sorted(A), rho]
    return {"kind": "inequality", "mode": "seeded_greedy", "p": p, "seed": seed,
            "instances": checked, "violations": violations,
            "min_slack_set_rho": worst, "ok": violations == 0}


M_TABLE = {5: 3, 13: 4, 17: 5, 29: 5, 37: 7, 41: 6, 53: 7, 61: 7, 73: 8, 89: 9,
           97: 8, 101: 10, 109: 8, 113: 9, 137: 9, 149: 10, 157: 9, 173: 9,
           181: 10, 193: 11, 197: 10, 229: 11, 233: 11, 241: 11}


def corollary_m_bound(p):
    """largest n with n rho (n - 2 - rho) <= (rho+1)(d - rho) for all admissible rho."""
    d = (p - 1) // 2
    n = 2
    while True:
        m = n + 1
        ok = True
        for rho in range(1, m - 1):
            if m - 1 - rho > d or rho > d:
                continue
            if m * rho * (m - 2 - rho) > (rho + 1) * (d - rho):
                ok = False
                break
        if not ok:
            return n
        n = m


def row_table():
    rows = []
    ok = True
    for p, M in sorted(M_TABLE.items()):
        B = corollary_m_bound(p)
        rows.append([p, M, B])
        ok = ok and M <= B
    return {"kind": "table_m1", "rows_p_M_bound": rows,
            "tight_at": [p for p, M, B in rows if M == B], "ok": ok}


def is_prime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def isqrt(m):
    from math import isqrt as _i
    return _i(m)


def row_bounds():
    rows = []
    for start in (100, 400, 1000, 4000, 10000, 100000, 1000000):
        p = start + 1
        while not (is_prime(p) and p % 4 == 1):
            p += 1
        d = (p - 1) // 2
        hp = (1 + isqrt(2 * p - 1)) // 2          # floor of K_p
        sm = isqrt(p) + 3                         # second moment, floor
        bm = corollary_m_bound(p)
        best_rho = None
        m = bm + 1
        for rho in range(1, m - 1):
            if m * rho * (m - 2 - rho) > (rho + 1) * (d - rho):
                best_rho = rho
                break
        rows.append({"p": p, "hanson_petridis_clique": hp,
                     "corollary_M": bm, "second_moment": sm,
                     "a_rho_excluding_next_size": best_rho,
                     "formula_sqrt_d_plus_d14_plus_2":
                         round(d ** 0.5 + d ** 0.25 + 2, 3),
                     "formula_ok": bm <= d ** 0.5 + d ** 0.25 + 2})
    eps_rows = []
    for eps in (0.001, 0.01, 0.02, 0.04, 0.05, 0.06, 0.0669):
        g = (eps * (1 - eps)) ** 0.5
        th = 1 - 2 * g
        eps_rows.append({"eps": eps, "theta": round(th, 5),
                         "n_over_sqrt_p_limit": round((1 / (2 * th)) ** 0.5, 5),
                         "second_moment_limit": round(1 / (1 - 2 * eps), 5)})
    return {"kind": "table_bounds", "primes": rows, "rnc_constants": eps_rows,
            "ok": all(r["formula_ok"] for r in rows)}


def row_square(r, rho):
    """A = F_r inside F_{r^2}; all polynomials have coefficients in F_r."""
    q = r * r
    d = (q - 1) // 2
    A = list(range(r))
    fs, kappa = hp_polys(A, r, rho, d)
    W = wronskian(fs, r)
    return {"kind": "square", "r": r, "q": q, "rho": rho, "kappa": kappa,
            "deg_f": [f.degree() for f in fs],
            "deg_f_prime_field_prediction": [d - rho + s for s in range(rho + 1)],
            "W_is_zero": bool(W == 0),
            "deg_W": None if W == 0 else W.degree()}


def main():
    out = []
    genuine = [
        ("pm_p101", 101, [0, 1, 4, 17, 18, 23, 24, 37, 82, 88]),
        ("pm_p97", 97, [0, 1, 2, 3, 33, 34, 35, 36]),
        ("pm_p193_interval", 193, list(range(10))),
        ("m1_p241_interval", 241, list(range(11))),
    ]
    for label, p, A in genuine:
        for rho in range(0, min(5, (len(A) - 1) // 2 + 1)):
            out.append(row_wronskian(A, p, rho, label))
    rng = random.Random(341)
    for p in (101, 197, 229, 401):
        for n in (6, 9, 12):
            A = rng.sample(range(p), n)
            for rho in range(0, min(5, n - 1)):
                out.append(row_wronskian(A, p, rho, "random_seed341"))
    # bipartite: Yip-type restricted sumset pattern is not available as a
    # genuine example at small p, so use random disjoint X, Y (any pattern).
    for p in (101, 197):
        for (N, n) in ((7, 6), (9, 8)):
            pts = rng.sample(range(p), N + n)
            X, Y = pts[:N], pts[N:]
            for rho in range(0, 4):
                out.append(row_bipartite(X, Y, p, rho, "random_seed341"))
    for p in (5, 13, 17):
        out.append(check_inequality_all_subsets(p))
    for p in (101, 229, 401, 1009, 4001):
        out.append(check_inequality_random(p, [8, 12, 16, 24, 40], 60, 341 + p))
    out.append(row_table())
    out.append(row_bounds())
    for (p, dd) in ((61, 20), (73, 24), (101, 25), (97, 32)):
        A = greedy_good_set(p, dd, 7, rng)
        for rho in range(0, min(4, len(A) - 1)):
            out.append(row_general_d(A, A, p, dd, rho, "greedy_symmetric"))
        pts = rng.sample(range(p), 11)
        X, Y = pts[:6], pts[6:]
        for rho in range(0, 4):
            out.append(row_general_d(X, Y, p, dd, rho, "random_bipartite"))
    # equality case of Hanson-Petridis: one point and its full neighbourhood
    for p in (29, 37):
        d = (p - 1) // 2
        Y = [y for y in range(1, p) if chi(-y, p) == 1]
        out.append(row_general_d([0], Y, p, d, 0, "point_and_neighbourhood"))
    for r in (5, 7, 11, 13):
        for rho in (0, 1, 2):
            out.append(row_square(r, rho))
    for row in out:
        print(json.dumps(row))
    summary = {"kind": "summary", "rows": len(out),
               "all_ok": all(r.get("ok", True) for r in out)}
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
