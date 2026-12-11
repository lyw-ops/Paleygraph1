"""R342 line A2: exact checks for the switched Wronskian inequality (Theorem W^s).

Theorem W^s (research/claude-weighted-wronskian-342.md, section 4.1): for Y in F_p,
|Y| = n, a sign function s, integers rho, kappa >= 0 with rho + kappa = n - 2,
rho <= d - 1, d + kappa <= p - 1, the polynomials
    f_j(t) = sum_{y in Y} s_y y^j / omega'(y) (t - y)^(d + kappa),  j = 0..rho,
are linearly independent, their Wronskian W is nonzero of degree at most
(rho + 1)(d + kappa - rho), and at every x in X
    ord_x W >= r_x max(0, kappa + tau_x - rho - 1 + r_x),
r_x = max(0, rho + 1 - delta_x), delta_x the number of y in Y, y != x, with
(x - y)^d != s_x s_y.

All arithmetic is exact (python-flint nmod_poly over F_p); randomness is seeded.
Output: one JSON object per line on stdout; the last line is a summary with
"all_ok".

Row kinds
  poly         genuine polynomial checks: degrees, W != 0, deg W, the order of W
               at every point against the bound, and the jet rank against
               delta_x (rank of the jets of f_0..f_rho modulo (t-x)^{m_x}).
  ineq_exh     the inequality of Theorem W^s for every subset A of F_p and every
               sign vector on A (with 0 in A and s_0 = 1, which loses nothing by
               translation and global sign), all admissible rho; p = 5, 13.
  ineq_rand    the same on seeded random signed sets at p = 17, 29, 101.
  square       control: Y = F_r in F_{r^2} with s = 1, r = 5, 7 (rho = 0, 1).

Replay (about 20 seconds on one core):
  .venv/bin/python -B research/paley-342-wronskian-switched-check.py
"""
import itertools
import json
import random
import sys

from flint import nmod_poly, nmod_mat

ALL_OK = True


def emit(row):
    global ALL_OK
    if row.get("ok") is False:
        ALL_OK = False
    print(json.dumps(row, sort_keys=True))


def chi_table(p):
    d = (p - 1) // 2
    return [0] + [1 if pow(x, d, p) == 1 else -1 for x in range(1, p)]


def switched_polys(Y, s, p, d, rho):
    n = len(Y)
    kappa = n - 2 - rho
    N = d + kappa
    t = nmod_poly([0, 1], p)
    fs = []
    for j in range(rho + 1):
        f = nmod_poly([0], p)
        for a in Y:
            w = 1
            for b in Y:
                if b != a:
                    w = w * (a - b) % p
            c = s[a] * pow(a, j, p) * pow(w, p - 2, p) % p
            f += c * (t - a) ** N
        fs.append(f)
    return fs, kappa, N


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
    M = []
    for f in fs:
        row = [f]
        for _ in range(1, len(fs)):
            row.append(row[-1].derivative())
        M.append(row)
    return det_poly(M, p)


def order_at(g, x, p):
    if g == 0:
        return 10 ** 9
    lin = nmod_poly([(-x) % p, 1], p)
    o = 0
    while True:
        q, r = divmod(g, lin)
        if r != 0:
            return o
        g = q
        o += 1


def jet_rank(fs, x, m, p):
    """Rank over F_p of the Taylor coefficients of order < m at x."""
    if m <= 0:
        return 0
    rows = []
    for f in fs:
        g = f(nmod_poly([x % p, 1], p))  # f(t + x)
        coeffs = [int(g[i]) if i <= g.degree() else 0 for i in range(m)]
        rows.append(coeffs)
    return nmod_mat(rows, p).rank()


def deltas(X, Y, s, chi):
    out = {}
    for x in X:
        out[x] = sum(1 for y in Y if y != x and chi[(x - y) % len(chi)] != s[x] * s[y])
    return out


def lhs_value(X, Y, s, chi, rho, kappa):
    dl = deltas(X, Y, s, chi)
    Yset = set(Y)
    tot = 0
    for x in X:
        r = max(0, rho + 1 - dl[x])
        tau = 0 if x in Yset else 1
        tot += r * max(0, kappa + tau - rho - 1 + r)
    return tot


def poly_rows():
    rng = random.Random(342001)
    cases = []
    # Mobius images of cliques: exact signed cliques (s_x = chi(x)).
    for p in (101, 149):
        chi = chi_table(p)
        # greedy clique containing 0
        C = [0]
        for v in range(1, p):
            if all(chi[(v - c) % p] == 1 for c in C):
                C.append(v)
        Cn = [c for c in C if c != 0]
        Y = [pow(c, p - 2, p) for c in Cn]
        s = {y: chi[y] for y in Y}
        cases.append(("mobius_clique", p, Y, list(Y), s))
    # random signed sets, points X = Y and X = Y plus outside points
    for p in (61, 101, 197):
        chi = chi_table(p)
        for n in (6, 9):
            Y = rng.sample(range(p), n)
            s = {}
            for x in range(p):
                s[x] = rng.choice((1, -1))
            X = list(Y) + rng.sample([z for z in range(p) if z not in Y], 4)
            cases.append(("random_signed", p, Y, X, s))
    # greedy switched near-cliques: add points minimising switched-bad degree
    for p in (101, 229):
        chi = chi_table(p)
        Y = [0]
        s = {0: 1}
        while len(Y) < 10:
            best = None
            for v in range(p):
                if v in Y:
                    continue
                for sv in (1, -1):
                    bad = sum(1 for y in Y if chi[(v - y) % p] != sv * s[y])
                    if best is None or bad < best[0]:
                        best = (bad, v, sv)
            Y.append(best[1])
            s[best[1]] = best[2]
        for x in range(p):
            s.setdefault(x, 1)
        cases.append(("greedy_switched", p, Y, list(Y), s))
    for name, p, Y, X, s in cases:
        chi = chi_table(p)
        d = (p - 1) // 2
        n = len(Y)
        for rho in range(0, min(n - 2, 4) + 1):
            fs, kappa, N = switched_polys(Y, s, p, d, rho)
            if d + kappa > p - 1 or rho > d - 1:
                continue
            # linear independence: rank of coefficient matrix
            rows = [[int(f[i]) if i <= f.degree() else 0 for i in range(N + 1)] for f in fs]
            indep = nmod_mat(rows, p).rank() == rho + 1
            W = wronskian(fs, p)
            degW = W.degree()
            dl = deltas(X, Y, s, chi)
            Yset = set(Y)
            ok = indep and W != 0 and degW <= (rho + 1) * (N - rho)
            ordsum = 0
            boundsum = 0
            rank_ok = True
            for x in X:
                tau = 0 if x in Yset else 1
                m = kappa + tau
                r = max(0, rho + 1 - dl[x])
                bnd = r * max(0, kappa + tau - rho - 1 + r)
                o = order_at(W, x, p)
                ordsum += o
                boundsum += bnd
                if o < bnd:
                    ok = False
                if jet_rank(fs, x, m, p) > dl[x]:
                    rank_ok = False
            ok = ok and rank_ok and boundsum <= (rho + 1) * (N - rho)
            emit({"kind": "poly", "case": name, "p": p, "n": n, "rho": rho,
                  "kappa": kappa, "independent": indep, "W_nonzero": W != 0,
                  "degW": degW, "degW_bound": (rho + 1) * (N - rho),
                  "order_sum": ordsum, "bound_sum": boundsum,
                  "jet_rank_ok": rank_ok, "ok": ok})


def ineq_exhaustive(p):
    chi = chi_table(p)
    d = (p - 1) // 2
    viol = 0
    inst = 0
    tight = 0
    others = list(range(1, p))
    for k in range(1, p):
        for rest in itertools.combinations(others, k):
            Y = (0,) + rest
            n = len(Y)
            for signs in itertools.product((1, -1), repeat=k):
                s = {0: 1}
                for y, sg in zip(rest, signs):
                    s[y] = sg
                dl = [sum(1 for y in Y if y != x and chi[(x - y) % p] != s[x] * s[y]) for x in Y]
                for rho in range(0, n - 1):
                    kappa = n - 2 - rho
                    if d + kappa > p - 1 or rho > d - 1:
                        continue
                    lhs = 0
                    for dx in dl:
                        r = max(0, rho + 1 - dx)
                        lhs += r * max(0, kappa - rho - 1 + r)
                    rhs = (rho + 1) * (d + kappa - rho)
                    inst += 1
                    if lhs > rhs:
                        viol += 1
                    elif lhs == rhs:
                        tight += 1
    emit({"kind": "ineq_exh", "p": p, "instances": inst, "violations": viol,
          "equalities": tight, "ok": viol == 0})


def ineq_random(p, trials, seed):
    rng = random.Random(seed)
    chi = chi_table(p)
    d = (p - 1) // 2
    viol = 0
    inst = 0
    worst = 0.0
    for _ in range(trials):
        n = rng.randint(2, min(p - 1, 2 * int(p ** 0.5) + 4))
        Y = rng.sample(range(p), n)
        s = {y: rng.choice((1, -1)) for y in Y}
        dl = [sum(1 for y in Y if y != x and chi[(x - y) % p] != s[x] * s[y]) for x in Y]
        for rho in range(0, n - 1):
            kappa = n - 2 - rho
            if d + kappa > p - 1 or rho > d - 1:
                continue
            lhs = sum(max(0, rho + 1 - dx) * max(0, kappa - rho - 1 + max(0, rho + 1 - dx)) for dx in dl)
            rhs = (rho + 1) * (d + kappa - rho)
            inst += 1
            worst = max(worst, lhs / rhs)
            if lhs > rhs:
                viol += 1
    emit({"kind": "ineq_rand", "p": p, "instances": inst, "violations": viol,
          "max_ratio": round(worst, 6), "ok": viol == 0})


def square_rows():
    # F_{r^2} = F_r[i]/(i^2 - g), elements as pairs; Y = F_r, s = 1.
    # The polynomials f_j have coefficients in F_r (Y in F_r), so compute over F_r
    # with exponent N = d + kappa, d = (r^2-1)/2; report whether all f_j vanish.
    for r in (5, 7):
        d = (r * r - 1) // 2
        Y = list(range(r))
        n = r
        for rho in (0, 1):
            kappa = n - 2 - rho
            N = d + kappa
            t = nmod_poly([0, 1], r)
            zero = True
            for j in range(rho + 1):
                f = nmod_poly([0], r)
                for a in Y:
                    w = 1
                    for b in Y:
                        if b != a:
                            w = w * (a - b) % r
                    f += (pow(a, j, r) * pow(w, r - 2, r) % r) * (t - a) ** N
                if f != 0:
                    zero = False
            emit({"kind": "square", "r": r, "rho": rho, "N": N,
                  "N_at_least_char": N >= r, "all_f_zero": zero,
                  "lhs_rho0_if_clique": n * max(0, kappa), "ok": True})


def main():
    poly_rows()
    ineq_exhaustive(5)
    ineq_exhaustive(13)
    ineq_random(17, 4000, 342017)
    ineq_random(29, 4000, 342029)
    ineq_random(101, 2000, 342101)
    square_rows()
    print(json.dumps({"kind": "summary", "all_ok": ALL_OK}))


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    main()
