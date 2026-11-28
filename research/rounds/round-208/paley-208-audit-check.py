"""Independent R208 finite audit. Run with python -B research/paley-208-audit-check.py.

No project module or saved field row, clique list, spectrum, or LP solution is loaded.
SciPy and NumPy propose values. The bounds use integer characteristic polynomials
and rational arithmetic, with Arb only for enclosing elementary cosines.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, floor

import numpy as np
from flint import arb, ctx, fmpz, fmpz_mat, fmpz_poly, fq_default_ctx
from scipy.optimize import linprog


TICKS = 10**10
LP_DEN = 10**14
COS_DEN = 10**32


def build_graph(p, degree):
    q = p**degree
    n = (q - 1) // 2
    field = fq_default_ctx(p, degree, "u")
    elements = [field(list(a)) for a in product(range(p), repeat=degree)]
    factors = [int(r) for r, _ in fmpz(q - 1).factor()]
    generators = (x for x in elements if not x.is_zero() and
                  all(x**((q - 1)//r) != field.one() for r in factors))
    if q == 49:
        # A root of the lexicographically first primitive polynomial in R194's
        # convention. Only the displayed completion at 49 depends on this coordinate.
        g = next(x for x in generators if x*x + x + field(3) == field.zero())
    else:
        g = next(generators)
    powers = [g**j for j in range(q - 1)]
    assert len(set(powers)) == q - 1
    vertices, nonsquares = powers[::2], powers[1::2]
    squares = {x*x for x in elements if not x.is_zero()}
    assert set(vertices) == squares

    def chi(x):
        return 0 if x.is_zero() else (1 if x in squares else -1)

    signs = np.array([[chi(x-y) for y in vertices] for x in vertices], dtype=np.int64)
    leakage = np.array([[chi(t-x) for x in vertices] for t in nonsquares], dtype=np.int64)
    identity = np.eye(n, dtype=np.int64)
    adjacency = (signs == 1).astype(np.int64)
    d = (q - 5) // 4
    assert np.array_equal(adjacency, adjacency.T) and np.all(adjacency.sum(axis=1) == d)
    centered = n * (adjacency @ adjacency) - d*d - d*(n-d)*identity  # nC
    assert np.all(np.diag(centered) == 0)
    nonedges = 1 - identity - adjacency
    assert all(np.array_equal(row, np.roll(centered[0], i)) for i, row in enumerate(centered))
    assert all(np.array_equal(row, np.roll(adjacency[0], i)) for i, row in enumerate(adjacency))

    # Check the stronger global identity for C-B, with both diagonal and J terms.
    assert np.array_equal(8*(centered - n*nonedges), (n*(q+7)+8)*identity
                          - 8*(n+1) - 2*n*(leakage.T @ leakage))
    assert np.all(leakage.sum(axis=1) == 0)
    for j, y in enumerate(vertices):
        if adjacency[0,j]:
            tau = sum(chi(t)*chi(t-vertices[0])*chi(t-y) for t in elements)
            assert 8*centered[0,j] == n*tau - 6*n - 8 and tau*tau <= 4*q
    if degree == 2:
        sub = [j for j, x in enumerate(vertices) if x**p == x]
        assert len(sub) == p-1 and np.all(leakage[:,sub].sum(axis=1) == 0)
        assert not np.any(nonedges[np.ix_(sub,sub)])
        score = Fraction(int(centered[0,sub].sum()), n*q)
        assert score == (Fraction(q+7, 8)+Fraction(1,n)-Fraction(q+1,p+1))/q
        print(f"  root={p} subfield score/q={score}")
    return adjacency, centered


def maximal_cliques(adjacency):
    """Increasing extensions visit every clique once. 'common' includes earlier vertices."""
    n = len(adjacency)
    neighbors = [sum(1 << int(i) for i in np.flatnonzero(row)) for row in adjacency]
    everything = (1 << n) - 1

    def visit(chosen, later, common):
        if not common:
            yield chosen
            return
        while later:
            bit = later & -later
            later ^= bit
            adjacent = neighbors[bit.bit_length()-1]
            yield from visit(chosen | bit, later & adjacent, common & adjacent)

    return set(visit(0, everything, everything))


def block_bounds(block, normal):
    """Top eigenvalue / normal, enclosed between rational ticks (exact ties retained)."""
    k = len(block)
    data = fmpz_mat(block.tolist()) * TICKS
    identity = fmpz_mat(np.eye(k, dtype=int).tolist())
    proposal = floor(np.linalg.eigvalsh(block)[-1] * TICKS / normal)

    def compare(tick):
        # Real roots. All coefficients nonnegative iff there are no positive
        # roots. Positive constant then means strictly below the endpoint.
        poly = (data - (normal*tick)*identity).charpoly()
        if any(c < 0 for c in poly.coeffs()):
            return -1
        return 1 if poly[0] else 0

    while compare(proposal) == 1:
        proposal -= 1
    while compare(proposal + 1) == -1:
        proposal += 1
    if compare(proposal) == 0:
        return (Fraction(proposal,TICKS),)*2
    if compare(proposal + 1) == 0:
        return (Fraction(proposal+1,TICKS),)*2
    return Fraction(proposal,TICKS), Fraction(proposal+1,TICKS)


def clique_optimum(adjacency, centered, q):
    n = len(adjacency)
    remaining = maximal_cliques(adjacency)
    total = len(remaining)
    counts = Counter()
    best = (Fraction(0), Fraction(0))
    full_mask = (1 << n) - 1
    while remaining:
        mask = next(iter(remaining))
        orbit = {((mask << j) & full_mask) | (mask >> (n-j)) for j in range(n)}
        assert orbit <= remaining
        remaining.difference_update(orbit)
        indices = [i for i in range(n) if mask & (1 << i)]
        counts[len(indices)] += 1
        bounds = block_bounds(centered[np.ix_(indices,indices)], n*q)
        best = tuple(max(x,y) for x,y in zip(best,bounds))
    return total, sorted(counts.items()), best


def cosine_table(n):
    """Integer lower endpoints a with a/D <= cos <= (a+1)/D."""
    table = []
    special = {Fraction(0): 1, Fraction(1,2): -1, Fraction(1,4): 0,
               Fraction(3,4): 0, Fraction(1,6): Fraction(1,2),
               Fraction(5,6): Fraction(1,2), Fraction(1,3): Fraction(-1,2),
               Fraction(2,3): Fraction(-1,2)}
    for j in range(n):
        # Handle exact rational cosines at quarter/sixth turns directly.
        if Fraction(j,n) in special:
            table.append(int(COS_DEN*special[Fraction(j,n)]))
        else:
            val = (arb(2*j)/n).cos_pi()*COS_DEN
            a = int(val.lower().floor().unique_fmpz())
            assert val < a+1
            table.append(a)
    return table


def full_optimum(adjacency, centered, q):
    n = len(adjacency)
    half = range(n//2+1)
    multiplicity = [1 if (2*j)%n == 0 else 2 for j in half]
    cosines = cosine_table(n)
    transform = np.array([[multiplicity[j]*cosines[(j*k)%n]/COS_DEN
                           for j in half] for k in range(n)])
    edges = [j for j in half if adjacency[0,j]]
    holes = [j for j in half if j and not adjacency[0,j]]
    edge_row = [int(centered[0,j]*adjacency[0,j]) for j in half]
    normal = n*q
    ones = np.ones(n)
    primal = linprog([0]*len(holes)+[1], bounds=(None,None), method="highs",
                     A_ub=np.column_stack((transform[:,holes],-ones)),
                     b_ub=-(transform @ edge_row)/normal)
    # Independent positional dual LP, in real entries of an even unit-diagonal
    # row. No signs on those entries, exact zero on every nonedge.
    dual_obj = [multiplicity[j]*edge_row[j]/normal for j in edges]
    dual = linprog(-np.array(dual_obj), bounds=(None,None), method="highs-ds",
                   A_ub=-transform[:,edges], b_ub=ones)
    assert primal.success and dual.success

    def enclose_modes(row):
        coeff = [m*x for m,x in zip(multiplicity,row)]
        lo_error = sum(min(0,x) for x in coeff)
        hi_error = sum(max(0,x) for x in coeff)
        products = [sum(x*cosines[(j*k)%n] for j,x in enumerate(coeff)) for k in range(n)]
        return Fraction(min(products)+lo_error,COS_DEN), Fraction(max(products)+hi_error,COS_DEN)

    trial = [LP_DEN*x for x in edge_row]
    for j, value in zip(holes,primal.x[:-1]):
        trial[j] = round(normal*value*LP_DEN)
    upper = enclose_modes(trial)[1]/(LP_DEN*normal)

    z = [0]*len(half)
    for j, value in zip(edges,dual.x):
        z[j] = round(value*LP_DEN)
    z[0] = LP_DEN
    z[0] += max(0,ceil(-enclose_modes(z)[0]))
    assert enclose_modes(z)[0] >= 0 and all(z[j] == 0 for j in holes)
    lower = Fraction(sum(m*x*y for m,x,y in zip(multiplicity,edge_row,z)),z[0]*normal)
    assert lower <= upper and upper-lower < Fraction(1,10**8)
    return lower, upper


def exact_49(adjacency, centered):
    n = 24
    sub = [0,6,12,18]
    block = centered[np.ix_(sub,sub)]
    vector = np.array([1,-1,1,-1])
    assert np.all((adjacency+np.eye(n,dtype=int))[np.ix_(sub,sub)] == 1)
    assert list(block[0]) == [0,-25,23,-25] and np.array_equal(block @ vector,73*vector)
    assignment = {2:-1, 3:-9, 5:-9, 9:23, 10:-1, 11:-9}
    assert set(assignment) == {j for j in range(1,13) if not adjacency[0,j]}
    row = list(map(int,centered[0]))
    for j, value in assignment.items():
        row[j] = row[-j] = value
    completion = np.array([np.roll(row,j) for j in range(n)],dtype=np.int64)
    fixed = (adjacency+np.eye(n,dtype=int)).astype(bool)
    assert np.array_equal(completion,completion.T) and np.all(completion[fixed] == centered[fixed])
    neg_slack = fmpz_mat((completion-73*np.eye(n,dtype=int)).tolist())
    x = fmpz_poly([0,1])
    assert neg_slack.charpoly() == x**13*(x+216)*(x+192)**2*(x*x+288*x+16128)**4
    return Fraction(73,n*49)


def ticks(interval):
    return floor(10**8*interval[0]), ceil(10**8*interval[1])


def main():
    ctx.prec = 192
    for p, degree in [(5,2),(7,2),(5,3),(41,1),(97,1),(401,1),(37,1)]:
        q = p**degree
        adjacency, centered = build_graph(p,degree)
        count, orbits, clique = clique_optimum(adjacency,centered,q)
        free = full_optimum(adjacency,centered,q)
        gap = free[0]-clique[1], free[1]-clique[0]
        if q == 49:
            value = exact_49(adjacency,centered)
            assert all(lo <= value <= hi for lo,hi in (clique,free))
            gap = Fraction(0), Fraction(0)
            print(f"  exact signed optimum/q={value}")
        else:
            assert gap[0] > 0
        if q == 37:
            # Extra prime in the 5 mod 8 class. The order-three subgroup and
            # its negative form a six-vertex clique minus the antipodal matching.
            n = len(adjacency)
            sub = [0,n//3,2*n//3]
            union = sub + [(j+n//2)%n for j in sub]
            assert all(adjacency[i,j] == int((i-j)%(n//2) != 0)
                       for i in union for j in union)
            block = centered[np.ix_(sub,sub)]
            assert np.array_equal(block,28*(np.eye(3,dtype=int)-1))
            print(f"  extra prime 5 mod 8: subgroup indicator/q={Fraction(-56,n*q)}"
                  f" nontrivial character/q={Fraction(28,n*q)}")
        print(f"q={q} maximal={count} orbits={orbits} clique={ticks(clique)} "
              f"free={ticks(free)} difference={ticks(gap)} (1e-8 units)", flush=True)


if __name__ == "__main__":
    main()
