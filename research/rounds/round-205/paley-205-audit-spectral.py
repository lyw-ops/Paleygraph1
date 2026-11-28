"""Independent spectral-coordinate exclusion of 53 words at q=125."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from theta import cosine_intervals


def multiply(left, right):
    # F5[t]/(t^3+t+1); this cubic has no F5 root.
    coeff = [0] * 5
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            coeff[i+j] += a*b
    for j in (4, 3):
        coeff[j-3] -= coeff[j]
        coeff[j-2] -= coeff[j]
    return tuple(a % 5 for a in coeff[:3])


def positive_exponents():
    assert all((t**3+t+1) % 5 for t in range(5))
    one = (1, 0, 0)
    for g in product(range(5), repeat=3):
        if not any(g):
            continue
        powers = [one]
        v = g
        while v != one:
            powers.append(v)
            v = multiply(v, g)
        if len(powers) == 124:
            squares = powers[::2]
            return {i for i, (a,b,c) in enumerate(squares)
                    if ((1-a) % 5, -b % 5, -c % 5) in squares}
    raise AssertionError("missing generator")


def main():
    n, scale = 62, 10**9
    positive = positive_exponents()
    assert len(positive) == 30
    orbits = sorted({tuple(sorted({sign*k*5**j % n for sign in (-1,1)
                                    for j in range(3)})) for k in range(n)})
    assert all(not (set(o) & positive) or set(o) <= positive for o in orbits)
    support = list(product(orbits, repeat=2))
    cos_lo, cos_hi = cosine_intervals(n, scale)
    costs, rhs = [], []

    def add(row,b):
        costs.append(row)
        rhs.append(b)

    for s_orbit,t_orbit in support:
        s, t = s_orbit[0], t_orbit[0]
        if s == t == 0:
            continue
        lower, upper, marginal = [], [], []
        for left, right in support:
            phases = [(s*i+t*j) % n for i,j in product(left,right)]
            indices = [min(x,n-x) for x in phases]
            lower.append(sum(cos_lo[x] for x in indices)//len(indices))
            upper.append(-((-sum(cos_hi[x] for x in indices))//len(indices)))
            if s*t == 0:
                # Sum the inverse transform along the other spatial axis.
                surviving = (right == (0,)) if s else (left == (0,))
                marginal.append(-n*upper[-1] if surviving else 0)
        # w is nonnegative, so replacing each left coefficient with its
        # outward lower bound gives a necessary linear inequality.
        add([-x for x in upper],Q(0))
        if s*t == 0 or (s in positive and t in positive):
            add(lower,Q(0))
        if s*t == 0:
            add(marginal,Q(n,53)-2)
    target = [n*n] + [0]*(len(support)-1)
    assert support[0] == ((0,),(0,))
    matrix = np.column_stack([np.array(costs)/scale, -np.ones(len(costs))])
    lp = linprog([-c for c in target] + [100000], A_ub=matrix,
                 b_ub=[float(v) for v in rhs], A_eq=[[1]*len(target)+[0]],
                 b_eq=[1], bounds=(0,None))
    assert lp.success, lp.message
    y = [max(0,round(-scale*v)) for v in lp.ineqlin.marginals]
    residual = max(Q(c)-Q(sum(v*row[j] for v,row in zip(y,costs)),scale**2)
                   for j,c in enumerate(target))
    ceiling = residual + sum(b*v/scale for b,v in zip(rhs,y))
    assert ceiling < 53
    print("q=125, conditional k>=53 implies k <=", ceiling, "< 53")


def rectangle_control():
    # Weights of the published q=29 row, ordered by inversion and exchange.
    weights = [0, 227, 2209, 11450, 436, 5678, 0, 53, 7240, 4840, 0, 7640,
               0, 5296, 10510, 3332, 756, 8460, 2476, 0, 8412, 644]
    n = 14
    squares = {pow(4,i,29) for i in range(n)}
    assert len(squares) == n
    def positive(i):
        return (1-pow(4,i,29)) % 29 in squares
    keys = [(i,j) for i,j in combinations_with_replacement(range(1,8),2)
            if not (positive(i) and positive(j))]
    assert len(keys) == len(weights)
    row = dict(zip(keys,weights))
    tested = [3,7,11]
    assert all(positive((i-j) % n) for i,j in combinations(tested,2))
    mass = sum(row.get(tuple(sorted((min(i,n-i), min(j,n-j)))),0)
               for i,j in product(tested, repeat=2))
    assert mass == 42684 > 40000
    print("q=29, fractional mass on the clique rectangle =", Q(mass,40000))


if __name__ == "__main__":
    main()
    rectangle_control()
