"""R341 audit, line A: independent check of the order and degree claims in the
proof of Theorem W (research/claude-weighted-stepanov-341.md, section 4.5).

Independent of the worker checker: own construction of f_s, own Wronskian
(Leibniz expansion over F_p[t] with python-flint), orders via the shift
W(t + x). Exact arithmetic only. Seeded randomness.

For every instance it checks
  (a) deg f_s = d - rho + s (Lemma 1),
  (b) W != 0 and deg W = (rho + 1)(d - rho) (Step 1),
  (c) ord_x W >= r_x * max(0, m_x - rho - 1 + r_x) at every x in X (Step 2),
  (d) the jets of f_0..f_rho modulo (t - x)^{m_x} span a space of dimension
      <= delta_x (Lemma 2),
  (e) the inequality of Theorem W.
Instances: Paley d = (p-1)/2 with X = Y = A (random, greedy near-cliques,
matching-type sets found by search), X != Y with points outside Y, and
exponents d that do not divide p - 1 (the theorem does not assume d | p - 1).
Prints one JSON line per instance class and a summary line.
"""
import itertools
import json
import random
import sys

import flint


def polys(Y, p, d, rho):
    n = len(Y)
    kappa = n - 1 - rho
    N = d + kappa
    one = flint.nmod_poly([1], p)
    fs = []
    wp = []
    for y in Y:
        w = 1
        for z in Y:
            if z != y:
                w = w * (y - z) % p
        wp.append(pow(w, p - 2, p))
    lin = {y: flint.nmod_poly([(-y) % p, 1], p) ** N for y in Y}
    for s in range(rho + 1):
        f = flint.nmod_poly([0], p)
        for y, iw in zip(Y, wp):
            f += lin[y] * (pow(y, s, p) * iw % p)
        if s == rho:
            f -= one * ((-1) ** kappa % p)
        fs.append(f)
    return fs


def wronskian(fs, p):
    k = len(fs)
    D = [[fs[s]] for s in range(k)]
    for s in range(k):
        for j in range(1, k):
            D[s].append(D[s][-1].derivative())
    W = flint.nmod_poly([0], p)
    for perm in itertools.permutations(range(k)):
        inv = sum(1 for i in range(k) for j in range(i + 1, k) if perm[i] > perm[j])
        term = flint.nmod_poly([1], p)
        for s in range(k):
            term = term * D[s][perm[s]]
            if term == 0:
                break
        if inv % 2:
            W -= term
        else:
            W += term
    return W


def order_at(P, x, p):
    if P == 0:
        return None
    Q = P.compose(flint.nmod_poly([x % p, 1], p))
    c = Q.coeffs()
    o = 0
    while int(c[o]) == 0:
        o += 1
    return o


def rank_mod(rows, p):
    rows = [list(r) for r in rows]
    rk = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(rows)):
            if rows[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        iv = pow(rows[rk][c], p - 2, p)
        rows[rk] = [v * iv % p for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def check(X, Y, p, d, rho):
    n = len(Y)
    kappa = n - 1 - rho
    assert 0 <= rho <= d and kappa >= 0 and d + kappa <= p - 1
    fs = polys(Y, p, d, rho)
    res = {"deg_ok": [f.degree() for f in fs] == [d - rho + s for s in range(rho + 1)]}
    W = wronskian(fs, p)
    degW = (rho + 1) * (d - rho)
    res["W_ok"] = (W != 0) and W.degree() == degW
    Yset = set(Y)
    lhs = 0
    tot_order = 0
    order_ok = True
    jet_ok = True
    tight = 0
    for x in X:
        delta = sum(1 for y in Y if y != x and pow((x - y) % p, d, p) != 1)
        tau = 0 if x in Yset else 1
        m = kappa + tau
        r = max(0, rho + 1 - delta)
        pred = r * max(0, m - rho - 1 + r)
        lhs += pred
        o = order_at(W, x, p) if W != 0 else None
        if o is None or o < pred:
            order_ok = False
        else:
            tot_order += o
            if o == pred:
                tight += 1
        # jets mod (t - x)^m
        if m > 0:
            rows = []
            for f in fs:
                c = f.compose(flint.nmod_poly([x % p, 1], p)).coeffs()
                c = [int(v) for v in c] + [0] * m
                rows.append(c[:m])
            if rank_mod(rows, p) > delta:
                jet_ok = False
    res["order_ok"] = order_ok
    res["jet_ok"] = jet_ok
    res["ineq_ok"] = lhs <= degW
    res["lhs"] = lhs
    res["degW"] = degW
    res["sum_orders"] = tot_order
    res["tight_points"] = tight
    res["ok"] = all(res[k] for k in ("deg_ok", "W_ok", "order_ok", "jet_ok", "ineq_ok"))
    return res


def is_qr(x, p):
    return pow(x % p, (p - 1) // 2, p) == 1


def greedy_near_clique(p, size, eps, rng):
    """Greedy: add the point creating fewest bad pairs, random ties."""
    A = [0]
    while len(A) < size:
        best = None
        cand = list(range(p))
        rng.shuffle(cand)
        for c in cand:
            if c in A:
                continue
            b = sum(1 for a in A if not is_qr(c - a, p))
            if best is None or b < best[0]:
                best = (b, c)
        A.append(best[1])
    return A


def matching_set(p, size, rng, tries=200):
    """Search for a set whose bad graph has max degree <= 1 (M1 sets)."""
    best = []
    for _ in range(tries):
        A = [rng.randrange(p)]
        cand = list(range(p))
        rng.shuffle(cand)
        deg = {A[0]: 0}
        for c in cand:
            if c in deg:
                continue
            bad = [a for a in A if not is_qr(c - a, p)]
            if len(bad) <= 1 and all(deg[a] == 0 for a in bad):
                A.append(c)
                deg[c] = len(bad)
                for a in bad:
                    deg[a] += 1
            if len(A) >= size:
                break
        if len(A) > len(best):
            best = A
    return best


def main():
    rng = random.Random(341001)
    out = []
    summary_ok = True
    stats = {}

    def run(label, X, Y, p, d, rho):
        nonlocal summary_ok
        r = check(X, Y, p, d, rho)
        st = stats.setdefault(label, {"instances": 0, "ok": 0, "tight_eq": 0, "all_tight_points": 0, "points": 0})
        st["instances"] += 1
        st["ok"] += int(r["ok"])
        st["tight_eq"] += int(r["lhs"] == r["degW"])
        st["all_tight_points"] += r["tight_points"]
        st["points"] += len(X)
        if not r["ok"]:
            summary_ok = False
            out.append({"FAIL": label, "p": p, "d": d, "rho": rho, "X": X, "Y": Y, **r})

    # 1. Paley case, X = Y = A, random sets
    for p in (29, 37, 41, 53, 61, 101, 109, 149):
        d = (p - 1) // 2
        for _ in range(4):
            n = rng.randrange(3, min(14, d + 1))
            A = rng.sample(range(p), n)
            for rho in range(0, min(n - 1, 5) + 1):
                if n - 1 - rho <= d:
                    run("paley_random", A, A, p, d, rho)
    # 2. Paley case, greedy near-cliques (few bad pairs; the relevant regime)
    for p in (101, 197, 229, 241, 257):
        d = (p - 1) // 2
        for size in (8, 11, 14):
            A = greedy_near_clique(p, size, 0.05, rng)
            for rho in range(0, 5):
                if rho <= size - 1:
                    run("paley_greedy", A, A, p, d, rho)
    # 3. M1 sets found by search
    for p in (101, 149, 197, 241):
        d = (p - 1) // 2
        A = matching_set(p, 40, rng)
        for rho in range(0, 5):
            run("paley_m1_search", A, A, p, d, rho)
    # 4. Bipartite: X arbitrary (points outside Y), Paley d
    for p in (53, 101, 157):
        d = (p - 1) // 2
        for _ in range(4):
            n = rng.randrange(3, 11)
            Y = rng.sample(range(p), n)
            X = rng.sample(range(p), rng.randrange(3, 20))
            for rho in range(0, min(n - 1, 4) + 1):
                run("bipartite", X, Y, p, d, rho)
    # 5. General exponent d, including d not dividing p - 1
    for p in (31, 43, 59, 67, 97):
        for _ in range(4):
            d = rng.randrange(2, p - 10)
            n = rng.randrange(2, min(10, p - d))
            Y = rng.sample(range(p), n)
            X = sorted(set(rng.sample(range(p), rng.randrange(2, 15))) | set(Y[:2]))
            for rho in range(0, min(n - 1, 4, d) + 1):
                if d + (n - 1 - rho) <= p - 1:
                    run("general_d", X, Y, p, d, rho)
    # 6. Extremal: full neighbourhood of a point, and small exact cliques
    for p in (29, 37, 41):
        d = (p - 1) // 2
        Y = [y for y in range(1, p) if is_qr(y, p)][:d]
        for rho in (0, 1):
            if (len(Y) - 1 - rho) + d <= p - 1:
                run("extremal_nbhd", [0], Y, p, d, rho)
    for k, v in stats.items():
        out.append({"class": k, **v})
    out.append({"kind": "summary", "all_ok": summary_ok})
    for r in out:
        print(json.dumps(r, sort_keys=True))
    return 0 if summary_ok else 1


if __name__ == "__main__":
    sys.exit(main())
