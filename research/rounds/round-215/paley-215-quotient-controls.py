"""Exact R215 controls. Run .venv/bin/python -B research/paley-215-quotient-controls.py."""
from fractions import Fraction
from itertools import combinations
from math import isqrt
import numpy as np
from flint import fmpz_mat, fmpz_poly

TICKS = 10**6


class Field:
    """Odd prime field, or its quadratic extension in basis 1,u with u²=d."""

    def __init__(self, r, extension=False):
        self.r = r
        self.q = r*r if extension else r
        base_sq = {x*x % r for x in range(1, r)}
        self.d = next(x for x in range(2, r) if x not in base_sq)
        self.squares = {self.mul(x, x) for x in range(1, self.q)}
        self.non = sorted(set(range(1, self.q)) - self.squares)
        assert len(self.squares) == len(self.non) == (self.q-1)//2

    def mul(self, x, y):
        r = self.r
        b, a = divmod(x, r)
        e, c = divmod(y, r)
        return (a*c + self.d*b*e) % r + r*((a*e + b*c) % r)

    def sub(self, x, y):
        r = self.r
        return (x % r - y % r) % r + r*((x//r - y//r) % r)

    def chi(self, x):
        return 0 if x == 0 else 1 if x in self.squares else -1

    def clique(self, K):
        return (len(set(K)) == len(K) and set(K) <= self.squares and
                all(self.sub(x, y) in self.squares for x, y in combinations(K, 2)))

    def rows(self, K):
        assert self.clique(K)
        return np.array([[self.chi(self.sub(z, x)) for x in K] for z in self.non],
                        dtype=np.int64)


def eigen_ticks(G, q):
    """Floor(10^6 lambda_j / q) for j=1,2 by exact polynomial signs."""
    poly = (-TICKS*fmpz_mat(G.tolist())).charpoly()
    ticks = []
    for j in (1, 2):
        lo, hi = 0, TICKS+1  # G is a compression of the full-field Gram, norm <= q
        while hi-lo > 1:
            mid = (lo+hi)//2
            coeffs = poly(fmpz_poly([-mid*q, 1])).coeffs()
            signs = [c > 0 for c in coeffs if c]
            negative = sum(x != y for x, y in zip(signs, signs[1:]))
            if negative < j:
                lo = mid
            else:
                hi = mid
        ticks.append(lo)
    return tuple(ticks)


def overlap(F, K, a):
    return len(set(K) & {F.mul(a, x) for x in K})


def check_control(F, K, a, name):
    q, n = F.q, (F.q-1)//2
    assert a in F.squares and a != 1
    M = F.rows(K)
    G = M.T @ M
    target = [F.mul(x, a) for x in K]
    row_index = {z: i for i, z in enumerate(F.non)}
    perm = [row_index[F.mul(a, z)] for z in F.non]
    moved = F.rows(target)
    assert np.array_equal(moved[perm], M)
    # Independent full cubic sums in physical coordinates (off-diagonal).
    for i, j in combinations(range(len(K)), 2):
        x, y = K[i], K[j]
        cubic = sum(F.chi(t)*F.chi(F.sub(t, x))*F.chi(F.sub(t, y)) for t in range(q))
        assert 2*G[i,j] == -2-cubic
    assert np.all(G.diagonal() == n)
    ticks = eigen_ticks(G, q)
    print(name, "q,k,a,m =", (q, len(K), a, overlap(F,K,a)),
          "lambda1,lambda2 ticks =", ticks,
          "indicator/q =", Fraction(int(G.sum()), len(K)*q))
    if name == "prime":
        new = [i for i,x in enumerate(target) if x not in K]
        U = np.column_stack((M, moved[:,new]))
        print("  union s,ticks", U.shape[1], eigen_ticks(U.T @ U,q))
    return G


def prime_controls():
    examples = [(61, [1, 15, 16, 57], 15),
                (73, [1, 3, 9, 70], 72),
                (229, [1, 12, 15, 26, 147, 184, 193], 173),
                (457, [1, 2, 8, 9, 58, 65, 116, 152, 262, 408], 51)]
    F = Field(73)
    K = [1,2,72,71]  # representatives first, then their negatives
    G = check_control(F, K, 72, "invariant prime")
    plus, minus = G[:2,:2]+G[:2,2:], G[:2,:2]-G[:2,2:]
    assert plus.tolist() == [[32,-8],[-8,32]] and minus.tolist() == [[40,0],[0,40]]
    for p, K, a in examples:
        F = Field(p)
        assert 400*len(K)**2 >= 81*p and len(K)*(len(K)+1) <= (p-1)//2
        m = overlap(F, K, a)
        assert m == max(overlap(F,K,b) for b in F.squares if b != 1)
        G = check_control(F, K, a, "prime")
        if p == 61:
            chain = [16,57,1,15]
            assert set(chain) == set(K) and all(F.mul(a,x)==y for x,y in zip(chain,chain[1:]))
            assert F.mul(a,chain[-1]) not in K and not F.clique([F.mul(x,x) for x in K])
        if p == 73:
            u = np.array([1,-1,1,1], dtype=np.int64)
            assert np.array_equal(G, 32*np.eye(4, dtype=np.int64)+4*np.outer(u,u))
            v = np.array([1,0,-1,0], dtype=np.int64)
            assert np.array_equal(G@v, 32*v)
            matched = set(K) & {F.mul(a,x) for x in K}
            assert matched == {3,70} and all(v[K.index(x)] == 0 for x in matched)
        if p == 229:
            chains = [[26,147,12,15], [193,184,1]]
            assert sorted(x for chain in chains for x in chain) == sorted(K)
            assert all(F.mul(a,x) == y for chain in chains for x,y in zip(chain,chain[1:]))
            assert all(F.mul(a,chain[-1]) not in K for chain in chains)
            assert not F.clique([F.mul(x,x) for x in K])


def rooted_cliques(F, k):
    def extend(prefix, options):
        needed = k-len(prefix)
        if not needed:
            yield prefix
            return
        for i, x in enumerate(options[:max(0,len(options)-needed+1)]):
            tail = [y for y in options[i+1:] if F.sub(y,x) in F.squares]
            if len(tail) >= needed-1:
                yield from extend(prefix + [x], tail)
    yield from extend([1], sorted(x for x in F.squares if F.sub(x,1) in F.squares))


def census():
    # Every nonempty clique can be scaled to contain one. Counts are rooted, not orbits.
    for p in (17,29,37,41,53,61,73,89,97):
        F = Field(p)
        count, worst = 0, None
        for k in range(2, isqrt((p-1)//2)+1):
            if 400*k*k < 81*p or k*(k+1) > (p-1)//2:
                continue
            for K in rooted_cliques(F, k):
                if not any(2*overlap(F,K,a) >= k and overlap(F,K,a) >= 2
                           for a in F.squares if a != 1):
                    continue
                rows = F.rows(K)
                tick = eigen_ticks(rows.T @ rows, p)[0]
                count += 1
                worst = tick if worst is None else min(worst, tick)
        print("census p,rooted-count,worst-tick", p, count, worst)


def paired_budget(F, K, a, G):
    n = (F.q-1)//2
    B = n*np.eye(len(K), dtype=np.int64)-G
    product = B @ B.T
    raw = int(product.trace())
    budget = Fraction(raw)
    used = set()
    index = {x:i for i,x in enumerate(K)}
    for i, x in enumerate(K):
        j = index.get(F.mul(a,x))
        if j is None or i in used or j in used:
            continue
        used.update((i,j))
        h, t, c = int(product[i,i]), int(product[j,j]), int(product[i,j])
        if h+t:
            budget -= Fraction(h*t-c*c,h+t)
    return Fraction(raw,n*n), budget/(n*n), len(used)//2


def square_controls():
    for r in (5,7,13,19,29,31,41,43):
        F = Field(r, extension=True)
        K = list(range(1,r))
        G = check_control(F, K, r-1, "full subfield")
        assert np.all(G.sum(axis=0) == 0)
        k = (isqrt(2*r*r-1)-1)//2
        assert k*(k+1) <= (r*r-1)//2 < (k+1)*(k+2)
        check_control(F, K[:k], r-1, "window subfield")
        if r in (29,31):
            H = sorted({x*x % r for x in K})
            assert len(H)*(len(H)+1) <= (F.q-1)//2 and 400*len(H)**2 >= 81*F.q
            assert overlap(F,H,H[1]) == len(H)
            check_control(F, H, H[1], "half subfield")
        if r == 7:
            a = next(x for x in F.squares if F.mul(x,x) == r-1)
            orbit = [1,a,r-1,F.mul(a,r-1)]
            G4 = check_control(F, orbit, a, "order-four signed")
            alt = np.array([1,-1,1,-1], dtype=np.int64)
            assert np.array_equal(G4@alt,16*alt)
            assert eigen_ticks(G4,49)[0] == 16*TICKS//49


def separation_controls():
    for r in (61,71):
        F = Field(r, extension=True)
        k = (isqrt(2*F.q-1)-1)//2
        K = list(range(1,k+1))
        M = F.rows(K)
        G = M.T @ M
        raw, joint, pairs = paired_budget(F,K,r-1,G)
        assert joint < 1 < raw
        print("row-pair q,k,m,pairs", F.q, k, overlap(F,K,r-1), pairs,
              "budget/n^2 ticks", raw*TICKS//1, joint*TICKS//1,
              "Gram ticks", eigen_ticks(G,F.q))


if __name__ == "__main__":
    prime_controls()
    census()
    square_controls()
    separation_controls()
