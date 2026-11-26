#!/usr/bin/env python3
"""Audit quotient multiplicities and Hankel polynomials by resultants and interpolation."""
from collections import Counter
from itertools import combinations
from math import comb, factorial, isqrt, prod


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def remainder(a, b, p):
    r = a.copy()
    inv = pow(b[-1], -1, p)
    while len(r) >= len(b):
        shift = len(r)-len(b)
        coeff = r[-1]*inv % p
        for j, bj in enumerate(b):
            r[shift+j] = (r[shift+j]-coeff*bj) % p
        trim(r)
    return r


def resultant(a, b, p):
    """Euclidean recursion, with the leading-coefficient and swap factors."""
    ans = 1
    while b:
        n, d = len(a)-1, len(b)-1
        if d == 0:
            return ans*pow(b[0], n, p) % p
        r = remainder(a, b, p)
        if not r:
            return 0
        if n*d % 2:
            ans = -ans
        ans = ans*pow(b[-1], n-(len(r)-1), p) % p
        a, b = b, r
    return 0


def interpolate(ys, p):
    """Coefficients in the monomial basis from values at 0,1,... by differences."""
    out = [0]*len(ys)
    basis = [1]
    for j in range(len(out)):
        for i, coeff in enumerate(basis):
            out[i] = (out[i]+ys[0]*coeff) % p
        ys = [(v-u) % p for u, v in zip(ys, ys[1:])]
        if ys:
            scale = pow(j+1, -1, p)
            b = [0] + basis
            for i, coeff in enumerate(basis):
                b[i] -= j*coeff
            basis = [v*scale % p for v in b]
    return trim(out)


def polynomial_at(a, x, p):
    ans = 0
    for v in reversed(a):
        ans = (ans*x+v) % p
    return ans


def norm_product(t, m, p):
    # P_t(w) = Res_X(X^m-t, 1-w(1+X)^m), even if t is not an m-th power.
    first = [(-t) % p]+[0]*(m-1)+[1]
    binoms = [comb(m, i) for i in range(m+1)]
    ys = []
    for w in range(m+1):
        second = [(-w*b) % p for b in binoms]
        second[0] = (second[0]+1) % p
        ys.append(resultant(first, trim(second), p))
    return interpolate(ys, p)


def inverse(poly, depth, p):
    assert poly[0] == 1
    seq = [1]
    for j in range(1, depth+1):
        seq.append(-sum(poly[i]*seq[j-i] for i in range(1, min(len(poly), j+1))) % p)
    return seq


def geometric_product(values, depth, p):
    # Multiply the geometric series, folding one letter at a time.
    seq = [1]+[0]*depth
    for v in values:
        for j in range(1, depth+1):
            seq[j] = (seq[j]+v*seq[j-1]) % p
    return seq


def echelon(matrix, p):
    a = [row.copy() for row in matrix]
    rank, det = 0, 1
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col] % p), None)
        if pivot is None:
            continue
        if pivot != rank:
            a[pivot], a[rank] = a[rank], a[pivot]
            det = -det
        base = a[rank][col] % p
        det = det*base % p
        inv = pow(base, -1, p)
        for row in a[rank+1:]:
            scale = row[col]*inv % p
            for j in range(col, len(row)):
                row[j] = (row[j]-scale*a[rank][j]) % p
        rank += 1
        if rank == len(a):
            break
    return rank, det % p if rank == len(a) == len(a[0]) else 0


def hankel(seq, s, p):
    return echelon([seq[s+i:s+i+4] for i in range(4)], p)[1]


def constant(m, s, p):
    top = 12*prod(factorial(m+s+j-1) for j in range(4))
    bottom = prod(factorial(m-1-j)*factorial(s+j+3) for j in range(4))
    return top*pow(bottom, -1, p) % p


def setup(p, m):
    assert p % 8 == 5 and all(p%i for i in range(2, isqrt(p)+1))
    N, rem = divmod(p-1, m)
    assert not rem and N % 2 == 0 and m % 4 == 2
    U = [x for x in range(1, p) if pow(x, m, p) == 1]
    L = [x for x in U if pow(x, m//2, p) == 1]
    Q = {x*x % p for x in range(1, p)}
    assert len(U) == m and set(U) <= Q and len(L)*2 == m
    clique = all((x-y) % p in Q for x in L for y in L if x != y)
    cosets = {}
    for c in range(1, p):
        cosets.setdefault(pow(c, m, p), []).append(c)
    assert len(cosets) == N and all(len(v) == m for v in cosets.values())
    s = max(N-m, 0)+4
    return U, Q, cosets, s, clique


def kernel(values, N, s, p):
    count = Counter(values)
    excess = len(values)-len(count)
    assert all(pow(x, N, p) == 1 for x in count)
    assert excess <= 3 and N-len(count) < s and s+6 < N
    # Multiply by the duplicate factors by removing the corresponding
    # geometric factors: the remaining sequence is 1/product over the support.
    seq = geometric_product(values, s+6, p)
    reduced = seq[:]
    for x, v in count.items():
        for _ in range(v-1):
            for j in reversed(range(1, len(reduced))):
                reduced[j] = (reduced[j]-x*reduced[j-1]) % p
    assert reduced == geometric_product(count, s+6, p)
    assert not any(reduced[s:]) and hankel(seq, s, p) == 0


def nonclique(p, m):
    U, Q, cosets, s, clique = setup(p, m)
    N = len(cosets)
    depth = s+6
    assert not clique and min(m, N) > 10 and depth < N
    degree_bound = 4*(s+3)
    assert degree_bound < p
    # Interpolate each inverse coefficient from resultant samples, and test on
    # the whole field, including t outside the image of the m-th power map.
    rows = [inverse(norm_product(t, m, p), depth, p) for t in range(p)]
    coeffs = [interpolate([rows[t][j] for t in range(j+1)], p) for j in range(depth+1)]
    determinants = [hankel(row, s, p) for row in rows]
    det_poly = interpolate(determinants[:degree_bound+1], p)
    assert all(polynomial_at(det_poly, t, p) == val for t, val in enumerate(determinants))
    for t, row in enumerate(rows):
        assert all(polynomial_at(poly, t, p) == v for poly, v in zip(coeffs, row))
    assert determinants[0] == constant(m, s, p) != 0
    for t, orbit in cosets.items():
        c = orbit[0]
        values = [pow(1+c*a, m, p) for a in U]
        assert rows[t] == geometric_product(values, depth, p)
        if c not in Q and m-len(set(values)) <= 3:
            kernel(values, N, s, p)
    print("nonclique p,m,N", p, m, N, "degree,constant,roots",
          len(det_poly)-1, determinants[0], determinants.count(0))
    if m <= N:
        alphabet = sorted(cosets)
        for e in range(4):
            # Exercise concentration into a single letter (including multiplicity 4).
            kernel(alphabet[:m-e]+[alphabet[0]]*e, N, s, p)
        print("synthetic excesses 0..3 passed")


def clique_energy(p, m):
    U, Q, cosets, s, clique = setup(p, m)
    assert clique
    N = len(cosets)
    r = Counter((x-y) % p for x in U for y in U)
    assert {z: v for z, v in r.items() if z and z not in Q} == {2*u % p: 1 for u in U}
    assert sum(r[z] for z in Q) == m*(m-2)
    good = excess = pairs = num = 0
    quotient_data = {}
    for t, orbit in cosets.items():
        c = orbit[0]
        if c in Q:
            continue
        assert not Q.intersection(orbit)
        num += 1
        # Direct ordered-pair counts for every represented z, checked against
        # coset counts including the number of represented values exactly.
        hist = Counter((x+c*y) % p for x in U for y in U)
        values = [pow(1+c*a, m, p) for a in U]
        freq = Counter(values)
        assert 0 not in hist and len(hist) == m*len(freq)
        assert all(freq[pow(z, m, p)] == n for z, n in hist.items())
        A, B = r[2*c % p], r[2*pow(c, -1, p) % p]
        energy = sum(n*n for n in hist.values())
        collision_pairs = sum(comb(n, 2) for n in freq.values())
        e = m-len(freq)
        assert energy == m*m + m*(A+B) and 2*collision_pairs == A+B
        assert e <= collision_pairs
        quotient_data[t] = (A, B, e)
        pairs += collision_pairs
        excess += e
        if e <= 3:
            if min(m, N) > 10:
                kernel(values, N, s, p)
            good += 1
    for t, (A, B, e) in quotient_data.items():
        assert quotient_data[pow(t, -1, p)] == (B, A, e)
    assert num == N//2 and excess <= pairs == m-2
    assert good >= N//2-(m-2)//4
    d0 = None
    if min(m, N) > 10:
        d0 = hankel(geometric_product([1]*m, s+6, p), s, p)
        assert d0 == constant(m, s, p) != 0 and good <= 4*(s+3)
    print("clique p,m,N", p, m, N, "excess,good,constant", excess, good, d0)


def rectangular_controls(p, g, h):
    """Test the referee's multi-coset rank lemma on all normalized specializations."""
    Q = {x*x % p for x in range(1, p)}
    roots = {pow(x, g, p) for x in Q}
    u, N = h*g, (p-1)//g
    d = 4*h
    start = max(N-h*u, 0)+d+1
    length = d+h
    depth = start+length-1
    assert len(roots) == N//2 and depth < N and start-1+h*u < p and h*u > d
    cases = singular_first = 0
    for others in combinations(sorted(roots-{1}), h-1):
        letters = (1,) + others
        row = geometric_product(letters*u, depth, p)
        matrix = [[row[i-j] for j in range(d+1)] for i in range(start, depth+1)]
        assert echelon(matrix, p)[0] == d+1
        if echelon(matrix[:d+1], p)[0] < d+1:
            if singular_first == 0:
                print("singular first minor at p,g,h", p, g, h, "letters", letters)
            singular_first += 1
        cases += 1
    print("rectangular p,g,h", p, g, h, "configurations,first minor singular",
          cases, singular_first)


def two_coset_energy():
    """A doubled clique with two cosets of order six and no larger stabilizer."""
    p, g = 853, 6
    Q = {x*x % p for x in range(1, p)}
    G = {x for x in Q if pow(x, g, p) == 1}
    reps = (1, 56)
    U = {b*a % p for b in reps for a in G}
    u = len(U)
    assert u == 12 and {b for b in U if {b*x % p for x in U} == U} == G
    K = [x for x in U if x < p-x]
    for block in [K, [x*x % p for x in K]]:
        assert all((x-y) % p in Q for x in block for y in block if x != y)
    r = Counter((x-y) % p for x in U for y in U)
    assert {z: v for z, v in r.items() if z and z not in Q} == {2*x % p: 1 for x in U}
    cosets = {}
    for c in range(1, p):
        if c not in Q:
            cosets.setdefault(pow(c, g, p), c)
    total_pairs = total_excess = 0
    for c in cosets.values():
        sums = Counter((x+c*y) % p for x in U for y in U)
        letters = Counter(pow(a+c*b*v, g, p) for a in reps for b in reps for v in G)
        assert len(sums) == g*len(letters) and 0 not in sums
        assert all(letters[pow(z, g, p)] == v for z, v in sums.items())
        pairs = sum(comb(v, 2) for v in letters.values())
        inv = pow(c, -1, p)
        extra = sum(r[2*c*x % p]+r[2*inv*x % p] for x in U)
        assert extra == 2*g*pairs == sum(v*v for v in sums.values())-u*u
        total_pairs += pairs
        total_excess += sum(letters.values())-len(letters)
    assert len(cosets) == (p-1)//(2*g)
    assert total_excess <= total_pairs and total_pairs*g*g == u*(u*u-2*u)
    print("actual two-coset p,g,h", p, g, len(reps), "NS,excess,pairs",
          len(cosets), total_excess, total_pairs)


if __name__ == '__main__':
    for p, m in [(197, 14), (397, 18), (397, 22), (677, 26)]:
        nonclique(p, m)
    for p, m in [(37, 6), (541, 10), (2269, 18), (10253, 22)]:
        clique_energy(p, m)
    two_coset_energy()
    for p, g, h in [(541, 10, 2), (397, 6, 3)]:
        rectangular_controls(p, g, h)
