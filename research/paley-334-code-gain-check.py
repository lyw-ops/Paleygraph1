"""Exact finite check for the R334 near-full matching restriction family.

Setting.  q = r or r^2 with r an odd prime and q = 1 mod 4.  The ambient
Paley graph P_q on F_q has x ~ y iff x - y is a nonzero square (ordinary
orientation) or a nonsquare (reversed orientation).  Words are pairs in
F_q^2; two distinct words are adjacent in the strong square iff each
coordinate is equal or adjacent.  Q is the set of nonzero squares,
n = (q - 1)/2, h(q) = max{j : j(j+1) <= sqrt(q)}.

Family.  C is an independent set of the strong square containing a
matching (both projections injective) of size at least q - h(q).  The
observable is max |C intersect Q^2|.  The R334 candidate predicts n/2.

Method (exhaustive, exact, integer arithmetic only).
  1. A code containing a matching of size >= q - d contains one of size
     exactly q - d.  Translating rows and columns (automorphisms of P_q in
     each coordinate, which preserve independence and matchings) we may
     assume the word (0, 0) lies in that matching.  Scaling columns by
     y -> s y^sigma (s a square, sigma a field automorphism) fixes 0,
     preserves P_q and commutes with translations, so we may assume the
     first used row after 0 (in the processing order) has column 1 or
     a fixed nonsquare nu.
  2. Rows are processed in a fixed order; each row gets an unused column
     or is skipped (at most d skips in all).  For distinct rows and
     columns, two words are adjacent iff both coordinates are adjacent, so
     a column y is forbidden for row x iff y is used or y ~ y' for some
     assigned (x', y') with x' ~ x.  Forward checking prunes when more
     future rows have no admissible column than skips remain.  This
     enumerates every independent matching of size q - d through (0, 0)
     with the column normalization (rows in a fixed greedy order),
     without any appeal to the R334 deduction.
  3. For each such matching M, E is the set of words outside M that are
     nonadjacent to every word of M.  Every independent C containing M is
     M union T with T an independent subset of E.  The objective is
     maximised over every independent T (enumerated exactly) and every
     translate (a, b) of C, which covers all translates removed in step 1.
  4. Each reported maximum is re-verified on an explicit witness by pair
     enumeration.

A deficiency scan at q = 13, 17 records, for information, the first d
beyond h(q) at which the readout exceeds n/2.

Also reported: the number of matchings found, how many have a pair that
is a nonedge in both coordinates (a "defect"), the largest code found,
whether every code found is contained in the graph of a full sign-reversing
permutation, and unrestricted controls alpha(H x H) (ordinary local graph)
and alpha(Hbar x Hbar) at q = 5, 13 by exact branch and bound.

Run: .venv/bin/python -B research/paley-334-code-gain-check.py
Replay: .venv/bin/python -B research/paley-334-code-gain-check.py \
        | cmp - research/paley-334-code-gain-check.jsonl
"""

import json
import sys
from math import isqrt


# ---------------------------------------------------------------- fields

def make_field(q):
    """Return (r, add, mul) on indices 0..q-1 for q = r or r^2."""
    r = next(t for t in range(3, q + 1)
             if all(t % d for d in range(2, t)) and (q == t or q == t * t))
    if q == r:
        add = [[(x + y) % r for y in range(q)] for x in range(q)]
        mul = [[(x * y) % r for y in range(q)] for x in range(q)]
        return r, add, mul
    # F_{r^2} = F_r[i], i^2 = c with c a nonresidue mod r.
    c = next(t for t in range(2, r) if pow(t, (r - 1) // 2, r) == r - 1)
    add = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    for x in range(q):
        a, b = x % r, x // r
        for y in range(q):
            e, f = y % r, y // r
            add[x][y] = (a + e) % r + r * ((b + f) % r)
            mul[x][y] = (a * e + c * b * f) % r + r * ((a * f + b * e) % r)
    return r, add, mul


def field_data(q):
    r, add, mul = make_field(q)
    neg = [next(y for y in range(q) if add[x][y] == 0) for x in range(q)]
    sub = [[add[x][neg[y]] for y in range(q)] for x in range(q)]
    squares = {mul[x][x] for x in range(1, q)}
    assert len(squares) == (q - 1) // 2
    chi = [0] + [1 if x in squares else -1 for x in range(1, q)]
    # Frobenius x -> x^r (identity at primes).
    def power(x, e):
        y = 1
        for _ in range(e):
            y = mul[y][x]
        return y
    frob = [power(x, r) if q != r else x for x in range(q)]
    return dict(r=r, add=add, mul=mul, sub=sub, chi=chi, frob=frob,
                Q=sorted(squares))


def h_of(q):
    j = 0
    while (j + 1) * (j + 2) * (j + 1) * (j + 2) <= q:  # (j+1)(j+2) <= sqrt q
        j += 1
    return j


# ------------------------------------------------------ independence

def make_graph(F, q, orientation):
    sign = 1 if orientation == "ordinary" else -1
    chi, sub = F["chi"], F["sub"]
    adj = [[x != y and chi[sub[x][y]] == sign for y in range(q)]
           for x in range(q)]
    adjmask = [sum(1 << y for y in range(q) if adj[x][y]) for x in range(q)]
    return adj, adjmask


def words_adjacent(adj, w1, w2):
    (x1, y1), (x2, y2) = w1, w2
    if w1 == w2:
        return False
    return (x1 == x2 or adj[x1][x2]) and (y1 == y2 or adj[y1][y2])


def is_independent(adj, C):
    C = list(C)
    return all(not words_adjacent(adj, C[i], C[j])
               for i in range(len(C)) for j in range(i + 1, len(C)))


def restricted_count(F, C):
    Qs = set(F["Q"])
    return sum(1 for (x, y) in C if x in Qs and y in Qs)


def best_translate(F, q, C):
    """max over (a, b) of |(C + (a, b)) intersect Q^2|, with a witness."""
    add, Qs = F["add"], set(F["Q"])
    best, arg = -1, None
    xs = [x for x, _ in C]
    ys = [y for _, y in C]
    for a in range(q):
        rowok = [add[x][a] in Qs for x in xs]
        for b in range(q):
            cnt = 0
            for i, y in enumerate(ys):
                if rowok[i] and add[y][b] in Qs:
                    cnt += 1
            if cnt > best:
                best, arg = cnt, (a, b)
    return best, arg


# --------------------------------------------- matching enumeration

def enumerate_matchings(F, q, adj, adjmask, d):
    """Yield every independent matching of size q - d through (0, 0),
    rows in increasing order, with the column normalization of step 1."""
    full = (1 << q) - 1
    nu = next(y for y in range(1, q) if F["chi"][y] == -1)
    # Processing order: row 0 first, then greedily the row with the most
    # ambient neighbours among rows already placed (ties: smallest label).
    # Any fixed order is valid; this one keeps the forward check strong in
    # both orientations.
    order = [0]
    rest = set(range(1, q))
    while rest:
        nxt = max(sorted(rest),
                  key=lambda z: sum(1 for w in order if adj[z][w]))
        order.append(nxt)
        rest.discard(nxt)
    pos = {x: i for i, x in enumerate(order)}
    rowadj = [[x2 for x2 in range(q) if adj[x][x2]] for x in range(q)]

    def rec(k, used, forb, assigned, skips, normalized):
        if k == q:
            if len(assigned) == q - d:
                yield sorted(assigned)
            return
        x = order[k]
        # forward check: future rows with no admissible column
        dead = 0
        for i in range(k, q):
            if not (full & ~used & ~forb[order[i]]):
                dead += 1
        if dead > d - skips:
            return
        allowed = full & ~used & ~forb[x]
        cand = []
        while allowed:
            low = allowed & -allowed
            y = low.bit_length() - 1
            allowed ^= low
            if not normalized and y not in (1, nu):
                continue
            cand.append(y)
        for y in cand:
            newforb = forb
            am = adjmask[y]
            newforb = list(forb)
            for z in rowadj[x]:
                if pos[z] > k:
                    newforb[z] |= am
            assigned.append((x, y))
            yield from rec(k + 1, used | (1 << y), newforb, assigned,
                           skips, True)
            assigned.pop()
        if skips < d:
            yield from rec(k + 1, used, forb, assigned, skips + 1,
                           normalized)

    forb0 = [0] * q
    for z in rowadj[0]:
        forb0[z] |= adjmask[0]
    yield from rec(1, 1, forb0, [(0, 0)], 0, False)


def independent_subsets(adj, E):
    """All maximal independent subsets of the small word list E."""
    out = []
    E = list(E)
    k = len(E)

    def rec(i, chosen):
        if i == k:
            # maximality check
            for w in E:
                if w not in chosen and all(not words_adjacent(adj, w, v)
                                           for v in chosen):
                    return
            out.append(list(chosen))
            return
        w = E[i]
        if all(not words_adjacent(adj, w, v) for v in chosen):
            chosen.append(w)
            rec(i + 1, chosen)
            chosen.pop()
        rec(i + 1, chosen)

    rec(0, [])
    return out


def sign_reversing_completion(F, q, adj, C):
    """If C lies in the graph of a permutation f of F_q under which every
    distinct pair has exactly one adjacent coordinate, return True.  Tested
    by trying every completion consistent with C (C has <= d missing rows),
    exhaustively."""
    rows = {x: y for x, y in C}
    if len(rows) != len(C) or len(set(rows.values())) != len(C):
        return False
    free_rows = [x for x in range(q) if x not in rows]
    free_cols = [y for y in range(q) if y not in rows.values()]
    from itertools import permutations
    for perm in permutations(free_cols):
        f = dict(rows)
        f.update(zip(free_rows, perm))
        ok = True
        for x1 in range(q):
            for x2 in range(x1 + 1, q):
                if adj[x1][x2] == adj[f[x1]][f[x2]]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def family_max(F, q, orientation, d):
    adj, adjmask = make_graph(F, q, orientation)
    best, witness = -1, None
    n_match = n_defect = 0
    max_code = 0
    repeated_coord = False
    all_in_signrev = True
    for M in enumerate_matchings(F, q, adj, adjmask, d):
        n_match += 1
        assert is_independent(adj, M)
        defects = sum(1 for i in range(len(M)) for j in range(i + 1, len(M))
                      if not adj[M[i][0]][M[j][0]]
                      and not adj[M[i][1]][M[j][1]])
        if defects:
            n_defect += 1
        Mset = set(M)
        E = [(x, y) for x in range(q) for y in range(q)
             if (x, y) not in Mset
             and all(not words_adjacent(adj, (x, y), m) for m in M)]
        for T in independent_subsets(adj, E):
            C = M + T
            max_code = max(max_code, len(C))
            if len({x for x, _ in C}) < len(C) or \
               len({y for _, y in C}) < len(C):
                repeated_coord = True
            if all_in_signrev and not sign_reversing_completion(F, q, adj, C):
                all_in_signrev = False
            val, (a, b) = best_translate(F, q, C)
            if val > best:
                add = F["add"]
                best = val
                witness = sorted((add[x][a], add[y][b]) for x, y in C)
    # exact re-verification of the witness
    assert is_independent(adj, witness)
    mx = max_matching_size(q, witness)
    assert mx >= q - d
    assert restricted_count(F, witness) == best
    return dict(best=best, witness=witness, matchings=n_match,
                matchings_with_defect=n_defect, max_code_size=max_code,
                any_repeated_coordinate=repeated_coord,
                all_codes_in_sign_reversing_permutation=all_in_signrev,
                witness_matching_size=mx)


def max_matching_size(q, C):
    """Maximum bipartite matching between rows and columns of C."""
    nbr = {}
    for x, y in C:
        nbr.setdefault(x, []).append(y)
    match_col = {}

    def try_row(x, seen):
        for y in nbr[x]:
            if y in seen:
                continue
            seen.add(y)
            if y not in match_col or try_row(match_col[y], seen):
                match_col[y] = x
                return True
        return False

    return sum(1 for x in nbr if try_row(x, set()))


# --------------------------------------------- unrestricted controls

def max_independent(vertices, adjfun):
    """Exact maximum independent set by bitset branch and bound."""
    N = len(vertices)
    nb = [0] * N
    for i in range(N):
        for j in range(N):
            if i != j and adjfun(vertices[i], vertices[j]):
                nb[i] |= 1 << j
    best = [0, 0]

    def popcount(m):
        return bin(m).count("1")

    def rec(cand, size, chosen):
        if size > best[0]:
            best[0], best[1] = size, chosen
        if size + popcount(cand) <= best[0]:
            return
        while cand:
            if size + popcount(cand) <= best[0]:
                return
            low = cand & -cand
            i = low.bit_length() - 1
            cand ^= low
            rec(cand & ~nb[i], size + 1, chosen | low)

    rec((1 << N) - 1, 0, 0)
    sol = [vertices[i] for i in range(N) if best[1] >> i & 1]
    return best[0], sol


def unrestricted_local(F, q, orientation):
    adj, _ = make_graph(F, q, orientation)
    V = [(x, y) for x in F["Q"] for y in F["Q"]]
    size, sol = max_independent(V, lambda a, b: words_adjacent(adj, a, b))
    assert is_independent(adj, sol) and len(sol) == size
    return size, sorted(sol)


# ---------------------------------------------------------------- main

def main():
    out = sys.stdout
    for q in (5, 13):
        F = field_data(q)
        for orientation in ("ordinary", "reversed"):
            size, sol = unrestricted_local(F, q, orientation)
            out.write(json.dumps(dict(
                kind="unrestricted_control", q=q, orientation=orientation,
                local_graph=("H" if orientation == "ordinary" else "Hbar"),
                alpha_local_strong_square=size, witness=sol),
                sort_keys=True) + "\n")
    for q in (5, 9, 13, 17, 25, 49):
        F = field_data(q)
        n = (q - 1) // 2
        d = h_of(q)
        for orientation in ("ordinary", "reversed"):
            res = family_max(F, q, orientation, d)
            out.write(json.dumps(dict(
                kind="near_full_matching_family", q=q, h=d, n=n,
                orientation=orientation, predicted=n // 2,
                max_restricted=res["best"],
                matches_prediction=(res["best"] == n // 2),
                matchings_through_origin_normalized=res["matchings"],
                matchings_with_defect=res["matchings_with_defect"],
                max_code_size=res["max_code_size"],
                any_repeated_coordinate=res["any_repeated_coordinate"],
                all_codes_in_sign_reversing_permutation=res[
                    "all_codes_in_sign_reversing_permutation"],
                witness=res["witness"],
                witness_matching_size=res["witness_matching_size"]),
                sort_keys=True) + "\n")
            out.flush()
    # Finite scan beyond the threshold d = h(q): smallest deficiency at
    # which the family readout exceeds n/2 at q = 13, 17 (information only).
    for q, dmax in ((13, 4), (17, 5)):
        F = field_data(q)
        n = (q - 1) // 2
        for orientation in ("ordinary", "reversed"):
            for d in range(1, dmax + 1):
                res = family_max(F, q, orientation, d)
                out.write(json.dumps(dict(
                    kind="deficiency_scan", q=q, d=d, h=h_of(q), n=n,
                    orientation=orientation, max_restricted=res["best"],
                    exceeds_half_n=(res["best"] > n // 2),
                    matchings_through_origin_normalized=res["matchings"],
                    matchings_with_defect=res["matchings_with_defect"],
                    all_codes_in_sign_reversing_permutation=res[
                        "all_codes_in_sign_reversing_permutation"],
                    witness=res["witness"],
                    witness_matching_size=res["witness_matching_size"]),
                    sort_keys=True) + "\n")
                out.flush()


if __name__ == "__main__":
    main()
