"""Exact finite check for the R330 restricted ambient-code route.

For q in {5, 9, 13, 17, 25} and both orientations of the ambient Paley
graph P_q (ordinary: x ~ y iff x - y is a nonzero square; reversed:
x ~ y iff x - y is a nonsquare), this script

  * enumerates, by exact branch and bound over bitsets, every independent
    set of size q in the strong square P_q x P_q that contains the word
    (0, 0), and confirms that no independent set of size q + 1 exists
    (also implied by alpha <= theta(P_q)^2 = q);
  * obtains every maximum code as a translate of one of these (every
    maximum code has a translate through (0, 0));
  * reports max |C intersect Q^2| over all maximum codes C, with a witness
    re-verified by pair enumeration;
  * at primes, checks that every maximum code is an affine line
    y = a x + b with a a nonsquare;
  * checks exactly, for every enumerated code, the R330 lemma that every
    Fourier mode (a, b) != (0, 0) with kappa_a kappa_b > 0 vanishes, where
    kappa is the spectrum of K = I + 2A/(1 + sqrt q).

Full enumeration is done for q in {5, 9, 13, 17}.  At q = 25 the number
of maximum codes is too large for this pure-Python enumeration, so the
script instead (i) excludes size 26 by the exact search, and (ii) finds a
maximum code whose restricted count equals the proved upper bound
theta(H)^2 = 9 (ordinary) or theta(Hbar)^2 = 16 (reversed) from
research/square-order-control.md; together these give the exact maximum.
The same witness mode is cross-checked against full enumeration at q = 9.

All arithmetic is integer arithmetic; a cyclotomic sum
sum_u N_u zeta_r^u with integer N_u vanishes iff all N_u are equal.
Run: .venv/bin/python -B research/paley-330-new-route-check.py
"""

import json
import sys
from itertools import product
from pathlib import Path


# ---------------------------------------------------------------- fields

def make_field(q):
    """Return (r, add, mul, neg, tr) on indices 0..q-1 for q = r or r^2."""
    for r in range(2, q + 1):
        if q == r or q == r * r:
            if all(r % d for d in range(2, r)):
                break
    if q == r:
        add = [[(x + y) % r for y in range(q)] for x in range(q)]
        mul = [[(x * y) % r for y in range(q)] for x in range(q)]
        tr = list(range(q))
        return r, add, mul, tr
    # F_{r^2} = F_r[i], i^2 = c with c a nonresidue mod r.
    c = next(t for t in range(2, r) if pow(t, (r - 1) // 2, r) == r - 1)

    def split(x):
        return x % r, x // r

    def join(a, b):
        return (a % r) + r * (b % r)

    add = [[0] * q for _ in range(q)]
    mul = [[0] * q for _ in range(q)]
    for x in range(q):
        a, b = split(x)
        for y in range(q):
            e, f = split(y)
            add[x][y] = join(a + e, b + f)
            mul[x][y] = join(a * e + c * b * f, a * f + b * e)
    # Trace to F_r: Tr(a + b i) = 2a.
    tr = [(2 * (x % r)) % r for x in range(q)]
    return r, add, mul, tr


def field_data(q):
    r, add, mul, tr = make_field(q)
    neg = [next(y for y in range(q) if add[x][y] == 0) for x in range(q)]
    sub = [[add[x][neg[y]] for y in range(q)] for x in range(q)]
    squares = {mul[x][x] for x in range(1, q)}
    assert len(squares) == (q - 1) // 2
    chi = [0] + [1 if x in squares else -1 for x in range(1, q)]
    return dict(r=r, add=add, mul=mul, neg=neg, sub=sub, tr=tr,
                Q=sorted(squares), chi=chi)


# ------------------------------------------------------- strong square

def build(F, q, orientation):
    chi, sub = F["chi"], F["sub"]
    sign = 1 if orientation == "ordinary" else -1
    # adj1[x][y]: x ~ y in the ambient Paley graph of this orientation.
    adj1 = [[x != y and chi[sub[x][y]] == sign for y in range(q)]
            for x in range(q)]
    close = [[x == y or adj1[x][y] for y in range(q)] for x in range(q)]
    N = q * q
    # conflict[w]: bitset of words w' != w adjacent to w in P_q x P_q.
    conflict = [0] * N
    for x1, y1 in product(range(q), repeat=2):
        w = x1 * q + y1
        bits = 0
        for x2 in range(q):
            if not close[x1][x2]:
                continue
            for y2 in range(q):
                if close[y1][y2]:
                    bits |= 1 << (x2 * q + y2)
        conflict[w] = bits & ~(1 << w)
    return adj1, conflict


def max_cliques_partition_bound_data(F, q, adj1):
    """Greedy clique partitions of F_q (one per translate) for bounds."""
    parts = []
    for shift in range(q):
        order = [F["add"][shift][x] for x in range(q)]
        left = list(order)
        cover = []
        while left:
            K = [left.pop(0)]
            for v in list(left):
                if all(adj1[v][u] for u in K):
                    K.append(v)
                    left.remove(v)
            cover.append(K)
        parts.append(cover)
    return parts


def alpha_table(q, adj1):
    """alpha of P_q restricted to every subset of F_q, as a bytearray."""
    tab = bytearray(1 << q)
    nonnbr_below = []
    for b in range(q):
        m = 0
        for u in range(b):
            if not adj1[b][u]:
                m |= 1 << u
        nonnbr_below.append(m)
    for b in range(q):
        base = 1 << b
        M = nonnbr_below[b]
        for S in range(base):
            a1 = tab[S]
            a2 = 1 + tab[S & M]
            tab[base + S] = a1 if a1 > a2 else a2
    return tab


class Search:
    def __init__(self, q, conflict, parts, atab):
        self.q = q
        self.conflict = conflict
        self.atab = atab
        N = q * q
        rowmask = [0] * q
        colmask = [0] * q
        for x in range(q):
            for y in range(q):
                rowmask[x] |= 1 << (x * q + y)
                colmask[y] |= 1 << (x * q + y)
        self.rowmask, self.colmask = rowmask, colmask
        # Bound groups: for a clique K in the first coordinate, words above
        # K have distinct, pairwise nonadjacent second coordinates; and
        # symmetrically.  Each partition gives sum over K of alpha(cols).
        self.groups = []
        for cover in parts:
            rows = [sum(rowmask[x] for x in K) for K in cover]
            cols = [sum(colmask[y] for y in K) for K in cover]
            self.groups.append((rows, cols))
        self.N = N
        self.found = []

    def proj_cols(self, R):
        q = self.q
        out = 0
        while R:
            low = R & -R
            w = low.bit_length() - 1
            out |= 1 << (w % q)
            R ^= low
        return out

    def proj_rows(self, R):
        q = self.q
        out = 0
        while R:
            low = R & -R
            w = low.bit_length() - 1
            out |= 1 << (w // q)
            R ^= low
        return out

    def bound(self, R):
        best = self.N
        atab = self.atab
        for rows, cols in self.groups:
            s = 0
            for M in rows:
                part = R & M
                if part:
                    s += atab[self.proj_cols(part)]
            if s < best:
                best = s
            s = 0
            for M in cols:
                part = R & M
                if part:
                    s += atab[self.proj_rows(part)]
            if s < best:
                best = s
        return best

    def run(self, target, start_word=0, limit=None):
        """All independent sets of size target containing start_word."""
        self.found = []
        self.target = target
        self.limit = limit
        R = ((1 << self.N) - 1) & ~self.conflict[start_word] & ~(1 << start_word)
        self.nodes = 0
        self._rec([start_word], R)
        return self.found

    def _rec(self, chosen, R):
        self.nodes += 1
        k = len(chosen)
        if k == self.target:
            self.found.append(sorted(chosen))
            return
        if bin(R).count("1") < self.target - k:
            return
        if k + self.bound(R) < self.target:
            return
        if self.limit is not None and len(self.found) >= self.limit:
            return
        # Branch on the row (first coordinate) with fewest candidates:
        # either one of its candidates is chosen as the row's lowest chosen
        # word, or the row is empty from here on.
        q = self.q
        best_row, best_cnt = None, None
        for x in range(q):
            c = bin(R & self.rowmask[x]).count("1")
            if c and (best_cnt is None or c < best_cnt):
                best_row, best_cnt = x, c
        if best_row is None:
            return
        rowbits = R & self.rowmask[best_row]
        rest = R
        while rowbits:
            low = rowbits & -rowbits
            w = low.bit_length() - 1
            rowbits ^= low
            self._rec(chosen + [w], rest & ~self.conflict[w] & ~low)
            rest &= ~low
        self._rec(chosen, R & ~self.rowmask[best_row])


# ------------------------------------------------------------- checks

def verify_independent(code, q, adj1):
    close = lambda a, b: a == b or adj1[a][b]
    for i in range(len(code)):
        for j in range(i + 1, len(code)):
            (a1, b1), (a2, b2) = code[i], code[j]
            if (a1, b1) == (a2, b2):
                return False
            if close(a1, a2) and close(b1, b2):
                return False
    return True


def kappa_positive(F, q, orientation):
    """Set of a != 0 with kappa_a > 0 (exact; kappa_a is 0 or positive)."""
    r, tr, mul, chi = F["r"], F["tr"], F["mul"], F["chi"]
    pos = set()
    for a in range(1, q):
        if q == r:
            # Gauss period: lambda_a = (-1 + chi(a) sqrt p)/2 (p = 1 mod 4).
            lam_sign = chi[a]  # sign of lambda_a + 1/2
        else:
            counts = [0] * r
            for s in F["Q"]:
                counts[tr[mul[a][s]]] += 1
            assert len(set(counts[1:])) == 1
            lam = counts[0] - counts[1]          # exact integer value
            assert lam in ((-1 + r) // 2, (-1 - r) // 2)
            lam_sign = 1 if lam > 0 else -1
        if orientation == "ordinary":
            positive = lam_sign == 1             # 1 + lambda/(...) > 0
        else:
            positive = lam_sign == -1            # complement: -1 - lambda
        if positive:
            pos.add(a)
    return pos


def mode_vanishes(code, F, a, b):
    r, tr, add, mul = F["r"], F["tr"], F["add"], F["mul"]
    counts = [0] * r
    for (x, y) in code:
        counts[tr[add[mul[a][x]][mul[b][y]]]] += 1
    return len(set(counts)) == 1


def line_form(code, F, q):
    """Return (a, b) if code is {(x, a x + b)}, else None."""
    xs = sorted(x for x, _ in code)
    if xs != list(range(q)):
        return None
    f = dict(code)
    b = f[0]
    a = F["sub"][f[1]][b]
    for x in range(q):
        if f[x] != F["add"][F["mul"][a][x]][b]:
            return None
    return a, b


def witness_at_bound(q, F, S, conflict, m_target):
    """Find a size-q independent set with exactly m_target words in Q^2.

    First choose m_target pairwise compatible words of Q^2 in increasing
    index order, then complete with words outside Q^2 by the exact search.
    Returns (code as word indices, nodes) or (None, nodes).
    """
    N = q * q
    Qmask = 0
    for x in F["Q"]:
        for y in F["Q"]:
            Qmask |= 1 << (x * q + y)
    found = [None]
    nodes = [0]

    def rec(chosen, R, avail):
        nodes[0] += 1
        if found[0] is not None:
            return
        if len(chosen) == m_target:
            S.nodes, S.found, S.target, S.limit = 0, [], q, 1
            S._rec(list(chosen), R & ~Qmask)
            nodes[0] += S.nodes
            if S.found:
                found[0] = S.found[0]
            return
        if len(chosen) + S.bound(R) < q:
            return
        cand = R & avail
        if bin(cand).count("1") < m_target - len(chosen):
            return
        while cand and found[0] is None:
            low = cand & -cand
            w = low.bit_length() - 1
            cand ^= low
            rec(chosen + [w], R & ~conflict[w] & ~low, cand)

    rec([], (1 << N) - 1, Qmask)
    return found[0], nodes[0]


def square_witness_record(q, F, orientation, adj1, conflict, S):
    """q = r^2: a code attaining the proved theta bound for m(C)."""
    r = F["r"]
    Qset = set(F["Q"])
    bound = ((r + 1) // 2) ** 2 if orientation == "ordinary" \
        else (r - 1) ** 2
    code, nodes = witness_at_bound(q, F, S, conflict, bound)
    assert code is not None
    words = [(w // q, w % q) for w in code]
    assert len(set(words)) == q and verify_independent(words, q, adj1)
    m = sum(1 for x, y in words if x in Qset and y in Qset)
    assert m == bound
    pos = kappa_positive(F, q, orientation)
    posz = pos | {0}
    lemma_ok = all(mode_vanishes(words, F, a, b)
                   for a in posz for b in posz if (a, b) != (0, 0))
    return dict(
        method="witness attaining the proved bound m <= theta(H)^2 "
               "(ordinary, theta(H) = (r+1)/2) or theta(Hbar)^2 "
               "(reversed, theta(Hbar) = r-1); research/square-order-"
               "control.md",
        theta_bound=bound, max_restricted_count=bound,
        witness=[list(w) for w in sorted(words)],
        witness_restricted=[list(w) for w in sorted(words)
                            if w[0] in Qset and w[1] in Qset],
        witness_search_nodes=nodes,
        positive_class_size=len(pos),
        lemma_positive_modes_vanish_on_witness=lemma_ok,
        line_count_q_minus_1_over_4=(q - 1) // 4,
    )


FULL_ENUMERATION = (5, 9, 13, 17)


def main():
    qs = [int(t) for t in sys.argv[1:]] or [5, 9, 13, 17, 25]
    out_path = Path(__file__).with_suffix(".jsonl")
    records = []
    for q in qs:
        F = field_data(q)
        Qset = set(F["Q"])
        is_prime = F["r"] == q
        for orientation in ("ordinary", "reversed"):
            adj1, conflict = build(F, q, orientation)
            parts = max_cliques_partition_bound_data(F, q, adj1)
            atab = alpha_table(q, adj1)
            S = Search(q, conflict, parts, atab)
            over = S.run(q + 1, limit=1)
            nodes_over = S.nodes
            if q not in FULL_ENUMERATION:
                assert not is_prime and not over
                rec = dict(q=q, prime=False, orientation=orientation,
                           alpha_strong_square=q,
                           size_q_plus_1_sets_found=0,
                           search_nodes_q_plus_1=nodes_over,
                           full_enumeration=False)
                rec.update(square_witness_record(q, F, orientation, adj1,
                                                 conflict, S))
                records.append(rec)
                print(json.dumps({k: rec[k] for k in (
                    "q", "orientation", "alpha_strong_square",
                    "max_restricted_count", "theta_bound",
                    "lemma_positive_modes_vanish_on_witness")}),
                    flush=True)
                continue
            sets0 = S.run(q)
            nodes = S.nodes
            words = lambda s: [(w // q, w % q) for w in s]
            codes0 = [words(s) for s in sets0]
            for c in codes0:
                assert verify_independent(c, q, adj1)
            # All maximum codes are translates of codes through the origin.
            allcodes = set()
            for c in codes0:
                for t1, t2 in product(range(q), repeat=2):
                    allcodes.add(tuple(sorted(
                        (F["add"][x][t1], F["add"][y][t2]) for x, y in c)))
            best, witness = -1, None
            hist = {}
            for c in allcodes:
                m = sum(1 for x, y in c if x in Qset and y in Qset)
                hist[m] = hist.get(m, 0) + 1
                if m > best:
                    best, witness = m, c
            assert verify_independent(list(witness), q, adj1)
            # R330 lemma: all modes with kappa_a kappa_b > 0 vanish.
            pos = kappa_positive(F, q, orientation)
            posz = pos | {0}
            lemma_ok = all(
                mode_vanishes(list(c), F, a, b)
                for c in codes0 for a in posz for b in posz
                if (a, b) != (0, 0))
            rec = dict(
                q=q, prime=is_prime, orientation=orientation,
                full_enumeration=True,
                alpha_strong_square=q if (codes0 and not over) else None,
                size_q_plus_1_sets_found=len(over),
                search_nodes_q_plus_1=nodes_over,
                max_codes_through_origin=len(codes0),
                max_codes_total=len(allcodes),
                search_nodes=nodes,
                max_restricted_count=best,
                restricted_count_histogram={str(k): hist[k]
                                            for k in sorted(hist)},
                witness=[list(w) for w in witness],
                witness_restricted=[list(w) for w in witness
                                    if w[0] in Qset and w[1] in Qset],
                positive_class_size=len(pos),
                lemma_positive_modes_vanish=lemma_ok,
            )
            if is_prime:
                forms = [line_form(list(c), F, q) for c in allcodes]
                rec["all_max_codes_are_lines"] = all(f is not None
                                                     for f in forms)
                rec["all_slopes_nonsquare"] = all(
                    f is not None and F["chi"][f[0]] == -1 for f in forms)
                rec["number_of_lines"] = len(allcodes)
                rec["predicted_lines"] = q * (q - 1) // 2
                rec["predicted_max"] = (q - 1) // 4
            else:
                r = F["r"]
                rec["theta_bound"] = ((r + 1) // 2) ** 2 \
                    if orientation == "ordinary" else (r - 1) ** 2
                rec["line_count_q_minus_1_over_4"] = (q - 1) // 4
                # Cross-check the witness mode used at q = 25.
                wrec = square_witness_record(q, F, orientation, adj1,
                                             conflict, S)
                rec["witness_mode_crosscheck"] = (
                    wrec["max_restricted_count"] == best)
            records.append(rec)
            print(json.dumps({k: rec[k] for k in (
                "q", "orientation", "alpha_strong_square",
                "max_codes_total", "max_restricted_count",
                "restricted_count_histogram",
                "lemma_positive_modes_vanish")}), flush=True)
    if sorted(qs) == [5, 9, 13, 17, 25]:
        with open(out_path, "w") as fh:
            for rec in records:
                fh.write(json.dumps(rec, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
