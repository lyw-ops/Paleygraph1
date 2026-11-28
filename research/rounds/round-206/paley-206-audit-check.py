"""Independent R206 audit. Run with the packet venv, Python -B, without -O.

Only literals for the claimed witnesses are read from the earlier checkers.
Field arithmetic, dense arrays, endpoint separation, profile certificates and
weighted product graph search are constructed here.
"""
import ast
import sys
from functools import cache
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
from fractions import Fraction

import numpy as np
from flint import arb, ctx, fmpq_mat
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
ctx.prec = 140


def literal(file, name):
    tree = ast.parse((HERE / file).read_text())
    node, = (a for a in ast.walk(tree) if isinstance(a, ast.Assign)
             and len(a.targets) == 1 and getattr(a.targets[0], 'id', None) == name)
    return ast.literal_eval(node.value)


def members(bits):
    while bits:
        bit = bits & -bits
        yield bit.bit_length() - 1
        bits ^= bit


def mask(vertices):
    return sum(1 << int(i) for i in vertices)


class Field:
    def __init__(self, q):
        self.p, self.mod = {25: (5, (2, 0)), 49: (7, (1, 0)),
                            125: (5, (1, 1, 0))}.get(q, (q, (0,)))
        p, deg = self.p, len(self.mod)
        self.digits = [tuple(v // p**i % p for i in range(deg)) for v in range(q)]
        # The quadratic and cubic moduli have no base-field root.
        if deg > 1:
            assert all((u**deg + sum(c*u**i for i,c in enumerate(self.mod))) % p
                       for u in range(p))
        self.squares = {self.mul(x, x) for x in range(1, q)}
        self.n = (q - 1) // 2
        for g in range(1, q):
            powers = [1]
            x = g
            while x != 1:
                powers.append(x)
                x = self.mul(x, g)
            if len(powers) == q-1:
                break
        self.labels = powers[::2]
        assert set(self.labels) == self.squares and len(self.labels) == self.n
        self.adj = [mask(j for j,y in enumerate(self.labels) if self.sub(x,y) in self.squares)
                    for x in self.labels]
        assert all(a.bit_count() == self.n//2-1 for a in self.adj)

    def encode(self, coefficients):
        return sum((a % self.p)*self.p**i for i,a in enumerate(coefficients))

    def sub(self, x, y):
        return self.encode(a-b for a,b in zip(self.digits[x], self.digits[y]))

    def mul(self, x, y):
        d = len(self.mod)
        c = [0]*(2*d-1)
        for i,a in enumerate(self.digits[x]):
            for j,b in enumerate(self.digits[y]):
                c[i+j] += a*b
        for k in reversed(range(d, len(c))):
            for j,v in enumerate(self.mod):
                c[k-d+j] -= c[k]*v
        return self.encode(c[:d])


def row(field, weights, origin):
    n = field.n
    group = {1, n-1}
    while not all(t*field.p % n in group for t in group):
        group |= {t*field.p % n for t in group}
    representative = [min(t*x % n for t in group) for x in range(n)]
    keys = set()
    mat = np.zeros((n,n), dtype=np.int64)
    mat[0,0] = origin
    for i,j in product(range(1,n), repeat=2):
        if (field.adj[0] >> i) & (field.adj[0] >> j) & 1:
            continue
        pair = tuple(sorted((representative[i], representative[j])))
        keys.add(pair)
    packed = dict(zip(sorted(keys), weights, strict=True))
    for i,j in product(range(1,n), repeat=2):
        mat[i,j] = packed.get(tuple(sorted((representative[i],representative[j]))), 0)
    assert np.array_equal(mat,mat.T)
    return mat


def all_one_cliques(adj):
    # Increasing vertex lists, without pivots. Maximality can subsequently be
    # tested against *all* vertices, including previously skipped ones.
    def extend(taken, remaining):
        yield taken
        while remaining:
            bit = remaining & -remaining
            remaining ^= bit
            yield from extend(taken | bit, remaining & adj[bit.bit_length()-1])
    return extend(0,(1 << len(adj))-1)


def product_graph(adj, cells):
    n = len(adj)
    rows = [0]*n
    cols = [0]*n
    for h,(i,j) in enumerate(cells):
        rows[i] |= 1 << h
        cols[j] |= 1 << h
    rows_n = [sum(rows[i] for i in members(a)) for a in adj]
    cols_n = [sum(cols[j] for j in members(a)) for a in adj]
    return [((rows[i] | cols[j] | (rows_n[i] & cols_n[j])) ^ (1 << h))
            for h,(i,j) in enumerate(cells)]


def direct_clique(field, mat, threshold):
    # A weighted independent-set cover bounds any clique's weight. Peel
    # layers until another layer would exceed the budget. A violation must
    # then contain at least one of the still-positive residual vertices.
    cells = sorted(zip(*np.where(mat > 0)), key=lambda ij: -mat[ij])
    cells = [(int(i),int(j)) for i,j in cells]
    weights = [int(mat[i,j]) for i,j in cells]
    adj = product_graph(field.adj, cells)
    nodes = 0

    def uncovered(available, budget):
        nonlocal nodes
        nodes += 1
        residual = {}
        left = available
        while left:
            candidates = left
            independent = []
            while candidates:
                bit = candidates & -candidates
                v = bit.bit_length()-1
                independent.append(v)
                candidates &= ~(bit | adj[v])
            cost = min(residual.get(v,weights[v]) for v in independent)
            if cost > budget:
                break
            budget -= cost
            for v in independent:
                rem = residual.get(v,weights[v]) - cost
                if rem:
                    residual[v] = rem
                else:
                    left ^= 1 << v
        return left

    # Use the cover to identify branching vertices only; child budgets use
    # original weights, not the residual weights from the cover.
    def violates(available, budget):
        if budget < 0:
            return True
        left = uncovered(available, budget)
        for v in members(left):
            available ^= 1 << v
            if violates(available & adj[v], budget-weights[v]):
                return True
        return False

    # Anchor the earliest occupied cell in this order; no quotient here.
    later = (1 << len(cells)) - 1
    for h,(i,j) in enumerate(cells):
        later ^= 1 << h
        assert not violates(later & adj[h],threshold-weights[h]), (i,j,threshold)
    print('direct graph upper',threshold,'positive roots',len(cells),'cover nodes',nodes,flush=True)


def cross(mat, adj):
    n = len(adj)
    def weight(i,j):
        return (int(mat[i,j]) + sum(int(mat[t,j]) for t in members(adj[i]))
                + sum(int(mat[i,t]) for t in members(adj[j])))
    return max((weight(i,j),i,j) for i,j in product(range(n), repeat=2))


def clique125():
    field = Field(125)
    d,w = literal('paley-206-clique-check.py','WEIGHTS')[125]
    a = row(field,w,d)
    # Independent expansion compared cellwise to the source Program in this audit.
    assert sha256(a.astype('<i8').tobytes()).hexdigest() == (
        '96f962def1be20637d9da07c280534bf714d091173ec05d1138da19612312617')
    a[0,0] = 0
    worst,i,j = cross(a,field.adj)
    assert worst == 991565
    print('125 attaining cross',i,j,'numerator',worst,flush=True)
    direct_clique(field,a,worst)


def maximal_sets(adj):
    full = (1 << len(adj))-1

    def visit(chosen, common, later):
        if not common:
            yield chosen
        candidates = common & later
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            yield from visit(chosen | bit, common & adj[bit.bit_length()-1], candidates)

    return visit(0,full,full)


def profile_test(field, mat, den):
    # Full-coordinate hull: no orbit averaging of columns or of independent
    # sets. Cache identical full target vectors only after constructing them.
    adj = field.adj
    n = field.n
    full = (1 << n)-1
    opposite = [full ^ a ^ (1 << i) for i,a in enumerate(adj)]
    independent = list(maximal_sets(opposite))
    indicators = np.array([[int(s >> i & 1) for s in independent] for i in range(n)])
    design = np.block([[indicators,-np.eye(n,dtype=int)],
                       [np.ones((1,len(independent)),int),np.zeros((1,n),int)]])
    targets = {tuple(map(int,mat[list(members(c))].sum(axis=0))) + (den,)
               for c in maximal_sets(adj)}
    assert np.array_equal(mat,mat.T) and mat.min() >= 0
    for t in sorted(targets):
        proposed = linprog(np.zeros(design.shape[1]), A_eq=design, b_eq=np.array(t)/den,
                           bounds=(0,None),method='highs-ds')
        assert proposed.success
        support = np.flatnonzero(proposed.x > 1e-11)
        basis = fmpq_mat(design[:,support].tolist())
        target = fmpq_mat([[x] for x in t])
        trans = basis.transpose()
        coeff = (trans*basis).solve(trans*target)
        assert all(x >= 0 for x in coeff.entries()) and basis*coeff == target
    print('STAB full coordinates, maximal independent sets',len(independent),
          'distinct full profiles',len(targets),flush=True)


def cosine_grid(n, scale, upper=False):
    scaled = [(arb(2*t)/n).cos_pi()*scale for t in range(n)]
    values = [x.upper().ceil() if upper else x.lower().floor() for x in scaled]
    return np.array([int(x.unique_fmpz()) for x in values],dtype=np.int64)


def rational_psd(field, mat, den, k):
    n = field.n
    assert np.array_equal(mat, mat[np.ix_((-np.arange(n))%n,(-np.arange(n))%n)])
    assert mat[0,0] == den and np.count_nonzero(mat[0]) == np.count_nonzero(mat[:,0]) == 1
    assert all(mat[i,j] == 0 for i in members(field.adj[0]) for j in members(field.adj[0]))
    assert mat.min() >= 0 and mat.sum() == den*k
    for m in (mat.sum(axis=0),mat.sum(axis=1)):
        assert m.max() <= den and k*int(m.min()) >= max(0,(2*k-n)*den)
        if k == n:
            assert (m == den).all()
    scale = 10**10
    c = cosine_grid(n,scale)
    i,j = np.indices((n,n))
    assert (scale+1)*int(mat.sum()) < 2**63
    minimum = den*scale*k
    skipped = 0
    for u,v in product(range(n),repeat=2):
        if k == n and ((u == 0) != (v == 0)):
            skipped += 1
            continue
        lower = int((mat*c[(u*i+v*j)%n]).sum())
        assert lower >= 0,(u,v,lower)
        minimum = min(minimum,lower)
    print('all Fourier lower bounds >=',Fraction(minimum,den*scale),
          'apart from',skipped,'exact axial zeros',flush=True)


def quadratic_test(field):
    coeff = [(0,1),(2,-1),(3,-2),(0,0),(-2,2),(-2,2),(4,-2)]
    a = row(field,[x for x,y in coeff],4)
    b = row(field,[y for x,y in coeff],0)
    assert (a.sum(axis=0)==4).all() and (b.sum(axis=0)==0).all()
    def positive(x,y):
        if x*y >= 0:
            return x+y >= 0
        return x*x >= 2*y*y if x > 0 else 2*y*y >= x*x
    c = [(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)]
    zeros = 0
    for u,v in product(range(8),repeat=2):
        x=y=0
        for i,j in product(range(8),repeat=2):
            h,s = c[(u*i+v*j)%8]
            x += int(a[i,j])*h + 2*int(b[i,j])*s
            y += int(a[i,j])*s + int(b[i,j])*h
        assert positive(x,y)
        zeros += (x,y) == (0,0)
    print('17 quadratic PSD, exact zero modes',zeros,flush=True)
    assert 1414213**2 < 2*10**12 < 1414214**2
    for numerator in [1414213,1414214]:
        profile_test(field,a*1000000+b*numerator,4000000)


def endpoint(field, use_psd):
    # One variable per allowed cell. No symmetry reduction or shared Fourier
    # assembly. Each row is a necessary inequality at exactly k=n.
    n = field.n
    a = np.array([[int(m >> j & 1) for j in range(n)] for m in field.adj])
    cells = [(i,j) for i,j in product(range(1,n),repeat=2) if not a[0,i]*a[0,j]]
    u,v = np.array(cells).T
    rows = []
    rhs = []
    def add(r,b):
        rows.append(r)
        rhs.append(b)
    for t in range(1,n):
        for coord in (u,v):
            eq = (coord == t).astype(int)
            add(eq,1)
            add(-eq,-1)
    for i,j in product(range(n),repeat=2):
        r = ((u==i)*a[j,v] + (v==j)*a[i,u] + ((u==i)&(v==j)).astype(int))
        origin = int(i==j==0) + int(i==0)*a[j,0] + int(j==0)*a[i,0]
        add(r,1-origin)
    if use_psd:
        scale = 1000
        hi = cosine_grid(n,scale,upper=True)
        for i,j in product(range(n),repeat=2):
            add(-hi[(i*u+j*v)%n],scale)
    A = np.array(rows,dtype=np.int64)
    b = np.array(rhs,dtype=np.int64)
    # A Farkas multiplier with a rigorous box correction for rounding.
    size = len(b)
    proposal = linprog(b,A_ub=-A.T,b_ub=np.zeros(len(cells)),
                       A_eq=np.ones((1,size)),b_eq=[1],method='highs-ds')
    if proposal.success and proposal.fun < -1e-8:
        y = [max(0,round(10**10*float(z))) for z in proposal.x]
        assert max(y)*size*int(abs(A).max()) < 2**63
        lhs = np.array(y) @ A
        gap = sum(min(int(t),0) for t in lhs) - sum(z*int(t) for z,t in zip(y,b))
        assert gap > 0
        print('full-cell Farkas',n,'PSD',use_psd,'variables',len(cells),
              'nonzero multipliers',sum(t>0 for t in y),'gap',Fraction(gap,10**10),flush=True)
        return True
    # Test whether Fourier positivity actually matters to the order-17 endpoint.
    assert n == 8 and not use_psd
    sol = linprog(np.zeros(len(cells)),A_ub=A,b_ub=b,method='highs-ds')
    assert sol.success
    x = [Fraction(float(t)).limit_denominator(100000) for t in sol.x]
    assert all(0 <= t <= 1 for t in x)
    assert all(sum(int(v)*t for v,t in zip(r,x)) <= b0 for r,b0 in zip(rows,rhs))
    sym = row(field,[3,1,0,0,2,2,2],8)
    assert (sym.sum(axis=0)==8).all() and cross(sym,field.adj)[0] == 8
    twice_cos = [(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)]
    mode = tuple(sum(int(sym[i,j])*twice_cos[(3*i+4*j)%8][h]
                     for i,j in product(range(8),repeat=2)) for h in (0,1))
    assert mode == (16,-16)
    print('17 exact full-size cross witness without PSD; mode (3,4) = 1-sqrt(2)',flush=True)
    return False


def matching_controls(q, field):
    n = field.n
    if q == 125:
        ns = min(set(range(1,q))-field.squares)
        words = []
        for x in field.squares:
            y = field.sub(field.mul(ns,x),field.sub(0,1))
            if y in field.squares:
                words.append((x,y))
        words.append((min(field.squares-{x for x,y in words}),1))
    else:
        words = literal('paley-204-audit-matching.py','WITNESSES')[q]
    k = len(words)
    assert k == {17:7,29:12,25:9,49:16,125:32}[q]
    for proj in zip(*words):
        assert len(set(proj)) == k and set(proj) <= field.squares
    for (i,j),(u,v) in combinations(words,2):
        assert not (field.sub(i,u) in field.squares and field.sub(j,v) in field.squares)
    if q in (25,49):
        r = field.p
        sub = set(range(1,r))
        assert sub <= field.squares and all(field.sub(x,y) in sub for x,y in combinations(sub,2))
        parts = {frozenset(field.mul(x,u) for u in sub) for x in field.squares}
        assert set.union(*map(set,parts)) == field.squares and len(parts)*(r-1) == n
        assert len(parts)**2 == k
        print('square integral witness = product clique cover',q,k,flush=True)
    if q == 29:
        # Exclude 13 by anchoring a word at (0,0), then coloring the
        # compatibility graph. Every color class contributes at most one.
        cells = list(product(range(n),repeat=2))
        full = (1 << len(cells))-1
        compat = [full ^ g ^ (1 << h) for h,g in enumerate(product_graph(field.adj,cells))]
        def large(pool,goal):
            if not goal:
                return True
            color = 0
            colored = []
            left = pool
            while left:
                color += 1
                avail = left
                while avail:
                    bit = avail & -avail
                    h = bit.bit_length()-1
                    left ^= bit
                    avail &= ~(bit|compat[h])
                    colored.append((color,h))
            for col,h in reversed(colored):
                if col < goal:
                    break
                pool ^= 1 << h
                if large(pool & compat[h],goal-1):
                    return True
            return False
        assert not large(compat[0],12)
        print('29 excluded integral 13 after anchoring',flush=True)


def finite(q):
    field = Field(q)
    matching_controls(q,field)
    if q in (25,49):
        return
    if q in (17,29):
        assert endpoint(field,q==17)
        if q==17:
            assert not endpoint(field,False)
            quadratic_test(field)
        cells = list(product(range(field.n),repeat=2))
        graph = product_graph(field.adj,cells)
        cliques = list(maximal_sets(graph))
        assert len(cliques) == {17:416,29:18648}[q]
        print('full graph maximal cliques',q,len(cliques),flush=True)
        if q==17:
            return
    den,w = literal('paley-206-clique-check.py','WEIGHTS')[q]
    mat = row(field,w,den)
    rational_psd(field,mat,den,14 if q==29 else 52)
    profile_test(field,mat,den)
    if q==29:
        den,w = literal('paley-206-clique-check.py','weights')
        mat = row(field,w,den)
        rational_psd(field,mat,den,13)
        profile_test(field,mat,den)
        checked_max = max(sum(int(mat.flat[h]) for h in members(c)) for c in cliques)
        assert checked_max == den
        print('29 joint maximum clique mass',Fraction(checked_max,den),flush=True)
    else:
        clique125()


def subsets(space):
    part = space
    while part:
        yield part
        part = (part-1) & space
    yield 0


def shape_stress():
    # Test all labeled simple H with at most four vertices. For fixed used
    # rows, connected components of the nonedge graph must be monochromatic.
    # This evaluates arms without the biclique recursion.
    graphs = 0
    for n in range(1,5):
        pairs = list(combinations(range(n),2))
        for flags in range(1 << len(pairs)):
            adj = [0]*n
            for k,(i,j) in enumerate(pairs):
                if flags >> k & 1:
                    adj[i] |= 1 << j
                    adj[j] |= 1 << i
            full = (1 << n)-1
            weight = [[(11*min(i,j)+7*max(i,j)+3*flags)%13 for j in range(n)]
                      for i in range(n)]
            def common(s):
                a = full
                for i in members(s):
                    a &= adj[i]
                return a

            @cache
            def arm(allowed, columns):
                best = 0
                for used in subsets(allowed):
                    left = used
                    value = 0
                    while left:
                        frontier = left & -left
                        component = 0
                        while frontier:
                            bit = frontier & -frontier
                            frontier ^= bit
                            component |= bit
                            frontier |= left & ~component & ~adj[bit.bit_length()-1]
                        left &= ~component
                        value += max((sum(weight[i][j] for i in members(component))
                                      for j in members(columns)),default=0)
                    best = max(best,value)
                return best

            @cache
            def split(allowed, columns):
                best = max((sum(weight[i][j] for i in members(allowed))
                            for j in members(columns)),default=0)
                for x in subsets(allowed):
                    y = allowed & common(x)
                    if x and y and (allowed & common(y)) == x:
                        best = max(best,split(x,columns)+split(y,columns))
                return best

            cores = list(all_one_cliques(adj))
            best = 0
            for c,d in product(cores,repeat=2):
                u,v = common(c),common(d)
                assert arm(u,d) == split(u,d)
                center = sum(weight[i][j] for i in members(c) for j in members(d))
                best = max(best,center+arm(u,d)+arm(v,c))
            cells = list(product(range(n),repeat=2))
            direct = max(sum(weight[h//n][h%n] for h in members(s))
                         for s in maximal_sets(product_graph(adj,cells)))
            assert best == direct
            graphs += 1
            arm.cache_clear()
            split.cache_clear()
    print('shape / arm / direct product stress tests, labeled graphs',graphs,flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O; this verifier uses assertions')
    shape_stress()
    for q in map(int,sys.argv[1:] or (17,29,25,49,125)):
        finite(q)
