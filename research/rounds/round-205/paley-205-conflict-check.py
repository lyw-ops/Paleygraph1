"""R205 conflict graph LP candidates and exact rational certificates.

Run from any directory with the repository venv. The field arithmetic (R204)
and rational cosine enclosures (theta.py) are dependencies. Floating HiGHS
only proposes weights. The bounds use Python integers and Fractions.
"""
import argparse
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import runpy
import sys

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import theta

Field = runpy.run_path(str(ROOT / "research/paley-204-audit-matching.py"))["CyclicField"]
FIELDS = {q: (q, (0,)) for q in [5, 13, 17, 29, 37, 41]}
FIELDS.update({25: (5, (2, 0)), 49: (7, (1, 0)), 125: (5, (1, 1, 0))})
S = 10**12


def orbits(n, p):
    unseen = set(range(n))
    parts = []
    while unseen:
        j = min(unseen)
        part = {j, -j % n}
        while True:
            image = part | {i * p % n for i in part}
            if image == part:
                break
            part = image
        parts.append(sorted(part))
        unseen -= part
    return parts


class Program:
    def __init__(self, q, restricted=False):
        p, mod = FIELDS[q]
        field = Field(p, mod)
        self.sign = np.array([field.sign(1, v) for v in field.squares])
        n = self.n = field.n
        coord = orbits(n, p)
        freq = list(combinations_with_replacement([u[0] for u in coord], 2))
        columns = {}
        for i, j in combinations_with_replacement(range(1, len(coord)), 2):
            left, right = coord[i], coord[j]
            si, sj = self.sign[left[0]], self.sign[right[0]]
            assert all(self.sign[u] == si for u in left)
            assert all(self.sign[u] == sj for u in right)
            if si == sj == 1:
                continue
            key = tuple(sorted((si, sj))) if restricted else (i, j)
            pairs = {(u, v) for u in left for v in right}
            pairs |= {(v, u) for u, v in pairs}
            columns.setdefault(key, []).extend(sorted(pairs))
        col = list(columns.values())
        self.columns = col
        self.freq = freq
        self.c = [len(v) for v in col]
        self.marg = [[sum(i == u[0] for i, j in pts) for pts in col] for u in coord[1:]]
        low, high = self.cosines = theta.cosine_intervals(n, S)
        low2, high2 = [], []
        for k, l in freq:
            lo, hi = [], []
            for pts in col:
                phases = [(i*k + j*l) % n for i, j in pts]
                reps = [min(t, n-t) for t in phases]
                lo.append(sum(low[t] for t in reps))
                hi.append(sum(high[t] for t in reps))
            low2.append(lo)
            high2.append(hi)
        self.lo = low2
        self.hi = high2

    def solve(self, threshold=None, ceiling=None, actual_margins=True):
        """PSD and optional entrywise and marginal bounds at a trial size."""
        nested = threshold is not None
        # Form integer enclosures of each coefficient of A in A*x <= b.
        lo = [[-v for v in r] for r in self.hi]
        hi = [[-v for v in r] for r in self.lo]
        rhs = [Fraction(1)] * len(lo)
        if nested:
            lower = max(Fraction(0), 2-Fraction(self.n, threshold))
            for row in self.marg:
                coeff = [S*v for v in row]
                lo.append(coeff)
                hi.append(coeff)
                rhs.append(Fraction(1))
                if ceiling is None:
                    slope, intercept = Fraction(0), lower
                else:
                    # Secant of 2-n/k on [threshold,ceiling]. If equal,
                    # this is the tangent, a sufficient lower marginal.
                    slope = Fraction(self.n, threshold*ceiling)
                    intercept = 2 - Fraction(self.n, threshold) - Fraction(self.n, ceiling)
                coeff = [S*(slope*c-v) for c, v in zip(self.c, row)]
                lo.append([v.__floor__() for v in coeff])
                hi.append([v.__ceil__() for v in coeff])
                rhs.append(-intercept-slope)
        mat = (np.array(lo, dtype=float) + np.array(hi, dtype=float)) / (2*S)
        cost = [-v for v in self.c]
        if nested:
            # A penalized slack keeps candidate discovery feasible at every trial.
            # Every true feasible array has zero slack, also in the dual proof.
            slack = np.zeros(len(lo))
            slack[len(self.lo)+1::2] = -1
            mat = np.column_stack([mat, slack])
            cost.append(1000*self.n)
        res = linprog(cost, A_ub=mat, b_ub=np.array(rhs, dtype=float),
                      bounds=(0 if nested else None, None), method="highs")
        if not res.success:
            raise RuntimeError(res.message)
        # Certify a dual upper bound. PSD/delta diagonal implies |x_i| <= 1.
        y = [max(0, round(-v*S)) for v in res.ineqlin.marginals]
        residual = 0
        for i, c in enumerate(self.c):
            low = c*S*S - sum(v*r[i] for v, r in zip(y, hi))
            high = c*S*S - sum(v*r[i] for v, r in zip(y, lo))
            residual += max(0 if nested else -low, high)
        up = 1 + sum(v*b/S for v, b in zip(y, rhs)) + Fraction(residual, S*S)
        # Certify a primal by repairing its diagonal, then taking the largest
        # scaling allowed by the upper marginal. Check the lower marginal at
        # the actual resulting objective, not at the trial LP input.
        x = [round(v*S) for v in res.x[:len(self.c)]]
        if nested:
            x = [max(0, v) for v in x]
        worst = min(sum(v*(l if v >= 0 else h) for v, l, h in zip(x, lo_r, hi_r))
                    for lo_r, hi_r in zip(self.lo, self.hi))
        den = max(S, (-worst + S-1)//S)
        rows = [sum(v*m for v, m in zip(x, row)) for row in self.marg]
        gain = sum(v*c for v, c in zip(x, self.c))
        if nested and actual_margins:
            den = max(den, *rows)
            # At objective 1+gain/den all row sums >= 2 - n/k exactly when
            # (row-2*den)*(den+gain) + n*den^2 >= 0.
            def passes(d):
                return min(rows)*(d+gain) >= 2*d*(d+gain) - self.n*d*d
            if not passes(den):
                left, right = den, max(den*2, gain*2)
                assert passes(right)
                while left+1 < right:
                    mid = (left+right)//2
                    if passes(mid):
                        right = mid
                    else:
                        left = mid
                den = right
            assert passes(den)
        return Fraction(den+gain, den), up

    def nested(self):
        # Upper bounds proved with a trial remain bounds on the true optimum
        # after taking max(trial, upper). Locate the best trial by bisection.
        left, right = Fraction(1), Fraction(self.n)
        best_lo, best_hi = left, right
        for step in range(32):
            trial = (left + right)/2
            lo, up = self.solve(trial)
            best_lo = max(best_lo, lo)
            best_hi = min(best_hi, max(trial, up))
            if up >= trial:
                left = trial
            else:
                right = trial
        for step in range(12):
            # Keep operand sizes bounded by rounding the containing search
            # interval outwards before fitting its secant.
            lower = Fraction((best_lo*10**9).__floor__(), 10**9)
            upper = Fraction((best_hi*10**9).__ceil__(), 10**9)
            if lower == upper:
                break
            mid = (lower+upper)/2
            lo, _ = self.solve(mid, mid)
            best_lo = max(best_lo, lo)
            lo, up = self.solve(lower, upper)
            best_lo, best_hi = max(best_lo, lo), min(best_hi, max(lower, up))
        return best_lo, best_hi


def check_full(program, q):
    """Exact exceptional full-size nonnegative arrays in the orbit order."""
    n = program.n
    if q == 17:
        # Each pair (a,b) represents (a+b*sqrt(2))/4.
        x = [(0, 1), (2, -1), (3, -2), (0, 0), (-2, 2), (-2, 2), (4, -2)]
        def nonnegative(a, b):
            if a >= 0 and b >= 0:
                return True
            if a < 0 and b < 0:
                return False
            return a*a >= 2*b*b if a >= 0 else 2*b*b >= a*a
        assert all(nonnegative(*v) for v in x)
        for row in program.marg:
            assert sum(u*a for u, (a,b) in zip(row,x)) == 4
            assert sum(u*b for u, (a,b) in zip(row,x)) == 0
        cos2 = [(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)]
        for k, l in program.freq:
            h, z = 8, 0
            for pts, (a,b) in zip(program.columns,x):
                for i,j in pts:
                    u,v = cos2[(k*i+l*j) % n]
                    h += a*u + 2*b*v
                    z += a*v + b*u
            assert nonnegative(h, z)
    else:
        den, weights = {
            5: (1, [1]),
            13: (29, [10,9,4,1,9]),
            29: (40000, [0,227,2209,11450,436,5678,0,53,7240,4840,0,7640,
                         0,5296,10510,3332,756,8460,2476,0,8412,644]),
        }[q]
        assert min(weights) >= 0 and len(weights) == len(program.columns)
        assert all(sum(u*v for u,v in zip(row,weights)) == den for row in program.marg)
        # Axial Fourier modes vanish exactly from the above equal margins.
        for (k,l), row in zip(program.freq, program.lo):
            if k and l:
                assert den*S + sum(u*v for u,v in zip(row,weights)) >= 0
    return Fraction(n)


def exact_small_family(full, q):
    if q == 5:
        assert len(full.c) == 1
        return 2
    if q in (13, 25):
        # The selected nontrivial characters only require rational cosines.
        cos2 = {Fraction(0): 2, Fraction(1, 6): 1, Fraction(1, 4): 0,
                Fraction(1, 3): -1, Fraction(1, 2): -2}
        values = []
        for k in range(1, full.n):
            phases = [Fraction(min(j*k % full.n, -j*k % full.n), full.n)
                      for j in range(full.n)]
            if all(t in cos2 for t in phases):
                values.append(Fraction(sum(int(v)*cos2[t] for v,t in zip(full.sign, phases)),2))
        if q == 13:
            assert len(values) == full.n-1
        else:
            assert min(values) == -5 and max(values) == 5  # Jacobi modulus = 5
        left, right = min(values), max(values)
    else:
        assert q == 49
        # Jacobi modulus gives right <=7. Outward intervals prove left >=-20/3.
        lo, hi = full.cosines
        for k in range(1,full.n):
            phases = [min(j*k % full.n, -j*k % full.n) for j in range(full.n)]
            total = sum(int(v)*(lo[t] if v>=0 else hi[t]) for v,t in zip(full.sign,phases))
            assert 3*total >= -20*S
        left, right = Fraction(-20,3), Fraction(7)
    n = full.n
    # Each constraint is 1 + u*alpha + v*beta >= 0. Enumerate vertices.
    corners = [(x*y-1, 2+x+y) for x,y in combinations_with_replacement((left,right),2)]
    mixed = [(n-1-x, -(2*n-1)-(n-1)*x) for x in (left,right)]
    rows = corners + mixed + [(-n*(n-2), 2*n*(n-1))]
    best = Fraction(1)
    for (u,v), (w,z) in combinations(rows,2):
        det = u*z-v*w
        if det:
            a, b = (v-z)/det, (w-u)/det
            if all(1+c*a+d*b >= 0 for c,d in rows):
                best = max(best,1-n*(n-2)*a+2*n*(n-1)*b)
    if q == 49:
        # This interval supplied a feasible lower bound. The square control
        # proves the exact upper bound 16 for the whole ordinary program.
        assert best == 16
    return best


def aggregate(program):
    """Sort lower/upper spectral endpoints and enclose the rearrangement sums."""
    n = program.n
    pos = [j for j in range(n) if program.sign[j] == 1]
    if not pos:
        return Fraction(n), Fraction(n)
    d = len(pos)*S
    lowers, uppers = program.cosines
    low, high = [], []
    for k in range(1,n):
        reps = [min(j*k % n, -j*k % n) for j in pos]
        low.append(sum(lowers[t] for t in reps))
        high.append(sum(uppers[t] for t in reps))
    def reverse_sum(lows, highs):
        bounds = list(zip(sorted(lows),sorted(highs)))
        lower = upper = 0
        for (a,b),(c,e) in zip(bounds,reversed(bounds)):
            products = [a*c,a*e,b*c,b*e]
            lower += min(products)
            upper += max(products)
        return lower, upper
    at_lo, at_hi = (s+d*d for s in reverse_sum(low,high))
    if at_hi <= 0:
        return Fraction(n), Fraction(n)
    free_lo, free_hi = reverse_sum(low+[d],high+[d])
    assert free_hi < 0
    def value(at,free):
        return Fraction(n*(-free),max(0,at)-free)
    return value(at_hi,free_hi), value(at_lo,free_lo)


def bracket(pair):
    unit = 10**5
    lo, hi = pair
    assert lo <= hi, pair
    low = (lo*unit).__floor__()/unit
    high = (hi*unit).__ceil__()/unit
    return f"[{low:.5f},{high:.5f}]"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("orders", type=int, nargs="*", default=list(sorted(FIELDS)))
    args = ap.parse_args()
    for q in args.orders:
        full, two = Program(q), Program(q, restricted=True)
        lower = {}
        for sign in [-1, 1]:
            row, _ = theta.optimize(full.sign, sign)
            lower[sign] = theta.certify(full.sign, sign, row, full.cosines, S)
        cap = (min(full.n, lower[-1]**2),
               min(full.n, (full.n/lower[1])**2))
        signed = full.solve()
        if q in [5,13,17,29]:
            exact = check_full(full, q)
            signed = nested = (exact, exact)
        else:
            nested = full.nested()
        nonnegative = full.solve(Fraction(1), actual_margins=False)
        two_bounds = two.solve()
        if q in [5,13,25,49]:
            exact = exact_small_family(full, q)
            assert two_bounds[0] <= exact <= two_bounds[1]
            two_bounds = (exact, exact)
        print(f"q={q} family={bracket(two_bounds)} ordinary={bracket(signed)} "
              f"nonnegative={bracket(nonnegative)} nested={bracket(nested)} cap={bracket(cap)} "
              f"aggregate={bracket(aggregate(full))}",
              flush=True)


if __name__ == "__main__":
    main()
