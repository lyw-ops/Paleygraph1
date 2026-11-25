"""R203 independent finite audit. Uses field norms, row search, and clique intersections."""
from ast import literal_eval
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path
import subprocess
import sys


FIELDS = {5: (5, 1), 13: (13, 1), 17: (17, 1), 25: (5, 2), 49: (7, 2), 125: (5, 3)}
ROOT = Path(__file__).resolve().parents[1]


def character_matrix(q):
    """Quadratic character over an extension is Legendre of its field norm."""
    p, d = FIELDS[q]
    coords = [tuple(x // p**j % p for j in range(d)) for x in range(q)]
    square = {a*a % p for a in range(1, p)}

    def norm(w):
        if d == 1:
            return w[0] % p
        if d == 2:
            a, b = w
            s = 2 if p == 5 else 1
            return (a*a + s*b*b) % p
        # Determinant of multiplication by a+bT+cT^2 on (1,T,T^2), T^3=-T-1.
        a, b, c = w
        return (a*((a-c)**2 + b*(b+c)) + c*(b*(a-c)+c*(b+c))
                - b*(b*b-c*(a-c))) % p

    def sign(u, v):
        value = norm(tuple(x-y for x, y in zip(u, v)))
        if value == 0:
            return 0
        return 1 if value in square else -1

    return [[sign(u, v) for v in coords] for u in coords]


def orthogonality(A):
    q = len(A)
    # It suffices to check the Gram row at zero by simultaneous additive translation.
    assert all(sum(a*b for a, b in zip(A[0], A[t])) == q*(t == 0)-1 for t in range(q))
    assert all(A[u][v] == A[v][u] and (A[u][v] == 0) == (u == v)
               for u in range(q) for v in range(q))


def audit_words(A, words):
    Q = {x for x, sx in enumerate(A[0]) if sx == 1}
    assert len(set(words)) == len(words)
    assert all(x in Q and y in Q for x, y in words)
    signs = Counter((A[x][z], A[y][t]) for (x, y), (z, t) in combinations(words, 2))
    assert all(min(pair) == -1 for pair in signs)
    deg = [Counter(w[j] for w in words) for j in range(2)]
    T = sum(sum(v*v for v in side.values()) for side in deg)
    form = sum(sum(i*j*A[a][b] for a, i in side.items() for b, j in side.items())
               for side in deg)
    assert T+form+4*signs[-1,-1] == 2*len(words)
    return tuple(max(side.values()) for side in deg), signs[-1,-1]


def one_letter(A, Q, s):
    # Enumerate every clique through a specified vertex by subsets with their
    # last (largest) vertex removed. No greedy coloring or cardinality prune.
    anchor = Q[0]
    candidates = [v for v in Q if A[v][anchor] == s]
    family = [()]
    for v in candidates:
        family += [c+(v,) for c in family if all(A[v][u] == s for u in c)]
    return 1 + max(map(len, family))


def find_large_code(A, Q, target):
    # Select a column pattern independently for each successive row; positions
    # in a row must be pairwise strict nonneighbours. Masks carry the columns
    # banned by selected words from confusable previous rows.
    n = len(Q)
    full = (1 << n)-1
    neg = [sum(1 << j for j, v in enumerate(Q) if A[u][v] == -1) for u in Q]
    patterns = [(0, full, 0)]
    for i in range(n):
        patterns.append((1 << i, neg[i], 1))
        for j in range(i):
            if neg[i] & (1 << j):
                patterns.append(((1 << i)|(1 << j), neg[i]&neg[j], 2))
    patterns.sort(key=lambda p: -p[2])
    visits = 0

    def recurse(i, available, seen, saturated, total):
        nonlocal visits
        visits += 1
        if total >= target:
            return True
        cap = sum(min(2, (mask & ~saturated).bit_count()) for mask in available)
        if cap < target-total:
            return False
        for mask, common, size in patterns:
            # Nonempty code can be dilated separately in both coordinates to
            # contain the anchor at position (0,0).
            if i == 0 and not (mask & 1):
                continue
            if mask & (~available[0] | saturated):
                continue
            new = tuple(available[j-i] & (common if A[Q[i]][Q[j]] == 1 else full)
                        for j in range(i+1, n))
            if recurse(i+1, new, seen|mask, saturated|(seen&mask), total+size):
                return True
        return False

    return recurse(0, (full,)*n, 0, 0, 0), visits


def check_pair_variances(A, Q):
    # Check every correlation of pairs with common endpoint and every possible
    # disjoint-pair correlation on Q. Centered at zero by translation in the
    # full field for the latter, scalar norm of the quartic is invariant.
    q = len(A)
    assert all(sum(A[t][u]*A[t][v] for t in range(q)) == -1 for u,v in combinations(Q,2))
    # By translation a common endpoint can be put at zero. Its squared
    # character deletes only that summand, whatever the other endpoints.
    for u, v in combinations(range(1, q), 2):
        corr = sum(x*y for x, y in zip(A[u][1:], A[v][1:]))
        assert corr == -1 - A[u][0]*A[v][0] and abs(corr) <= 2
    max_fourth = 0
    # Any four distinct roots are sent to 0,1,r,s by an affine change of
    # variable; the quartic leading multiplier is a nonzero fourth power.
    base = [x*y for x, y in zip(A[0], A[1])]
    for u, v in combinations(range(2, q), 2):
        corr = sum(b*x*y for b, x, y in zip(base, A[u], A[v]))
        max_fourth = max(max_fourth, abs(corr))
    assert max_fourth**2 <= 9*q
    return max_fourth


def main():
    # Treat the candidate as an external supplier of witness data only. The
    # field signs, degree totals, upper bounds and optimizations below are separate.
    report = subprocess.check_output([sys.executable, "-B", str(ROOT/"research/paley-203-fibres-check.py")], text=True)
    blocks = report.split("local alpha, omega, fractional product cap ")[1:]
    assert [int(block.split()[0]) for block in blocks] == list(FIELDS)
    for block in blocks:
        q = int(block.split()[0])
        A = character_matrix(q)
        Q = [x for x in range(q) if A[0][x] == 1]
        n = len(Q)
        assert n == (q-1)//2
        orthogonality(A)
        assert all(sum(A[x][v] != -1 for v in Q) == n//2 for x in Q)
        al, om = (one_letter(A,Q,s) for s in [-1,1])
        assert (al,om) == {5:(2,1),13:(3,2),17:(3,2),25:(3,4),49:(4,6),125:(7,6)}[q]
        label = "degree two optimum" if q in (5,13,17) else "degree two, repeated"
        witness_row = next(line for line in block.splitlines() if line.startswith(label))
        words = literal_eval(witness_row[witness_row.index("["):])
        degree, double = audit_words(A, words)
        assert (len(words),double) == {5:(4,2),13:(8,4),17:(10,7),25:(9,12),49:(16,29),125:(33,31)}[q]
        assert degree == (2,2)
        status = ""
        if q in (5,13,17):
            found, visits = find_large_code(A,Q,len(words)+1)
            assert not found
            status = f"no code size {len(words)+1}, {visits} row-search states"
        else:
            last = next(line for line in block.splitlines() if "rectangle" in line)
            symbols = literal_eval(last[last.index("["):])
            rect = list(product(symbols,repeat=2))
            audit_words(A, rect)
            status = f"rectangle={len(rect)}, packing upper={n*al//om}"
            if q != 125:
                assert n*al//om == len(words) == len(rect)
            else:
                assert len(rect) == 49
        variance = check_pair_variances(A,Q)
        print(f"q={q} alpha={al} omega={om} code={len(words)} degrees={degree} double={double} max_abs_quartic={variance} {status}")
    lo = Fraction(8190251981250,1000000000001)
    hi = Fraction(15500000000031,1892493666310)
    assert Fraction(81902,10000) < lo <= hi < Fraction(81903,10000)
    assert 67 <= lo**2 <= hi**2 < 68
    gap = 1 - (Fraction(1,2) + Fraction(1,256) + Fraction(271,552))
    assert gap > 0
    print("125 integer theta ceiling=67; rational fixed-threshold gap=", gap)


if __name__ == "__main__":
    main()
