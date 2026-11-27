"""Independent exact R216 replay. Run with python -B; no project imports or file I/O."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb, isqrt

import numpy as np
from flint import fmpz_mat, fmpz_poly


def hinge_majorant(m, squared_variables):
    """Integrate the Newton forward-difference expansion of the Bernstein polynomial."""
    if squared_variables:
        # Grid values of (|v|-7/5)_+, in units of 1/(5m).
        denominator = 5 * m
        grid = [max(0, 5 * abs(8*i - 4*m) - 7*m) for i in range(m+1)]
        # 8 times the binomial probability is 8 - (U^2+V^2).
        affine = fmpz_poly([8, -1])
        power = 2
    else:
        denominator = 2 * m*m
        grid = [max(0, 2*(8*i - 4*m)**2 - 11*m*m) for i in range(m+1)]
        affine = fmpz_poly([4, 1])
        power = 1
    coefficients = []
    for j in range(m+1):
        coefficients.append(comb(m, j) * grid[0] * 8**(m-j))
        grid = [b-a for a, b in zip(grid, grid[1:])]
    polynomial = fmpz_poly()
    for coefficient in reversed(coefficients):
        polynomial = polynomial * affine + coefficient

    # Catalan recurrence for each marginal, binomial product for the sum.
    catalan = [1]
    for j in range(power*m//2):
        catalan.append(catalan[-1] * (4*j+2) // (j+2))
    marginal = [0 if (power*j) % 2 else catalan[power*j//2] for j in range(m+1)]
    integral = 0
    for j, coefficient in enumerate(polynomial.coeffs()):
        if coefficient:
            moment = sum(comb(j, i)*marginal[i]*marginal[j-i] for i in range(j+1))
            integral += int(coefficient) * moment
    return Fraction(integral, denominator * 8**m)


class Field:
    """Base-field translations on F_r, or on F_r[T]/(T^2+T+c)."""

    def __init__(self, r, extension):
        assert r % 2 and all(r % i for i in range(2, isqrt(r)+1))
        self.r = r
        self.q = r*r if extension else r
        self.labels = np.arange(self.q, dtype=np.int64)
        b, a = np.divmod(self.labels, r)
        if extension:
            c = next(c for c in range(1, r) if pow((1-4*c) % r, (r-1)//2, r) == r-1)
            squares = (a*a-c*b*b) % r + r*((2*a*b-b*b) % r)
        else:
            squares = (a*a) % r
        self.chi = np.full(self.q, -1, dtype=np.int64)
        self.chi[squares] = 1
        self.chi[0] = 0
        assert np.count_nonzero(self.chi == 1) == (self.q-1)//2

    def column(self, labels, x):
        return self.chi[(labels//self.r)*self.r + (labels % self.r - x) % self.r]

    def trace_function(self):
        # Count the cubic by summing the product of three linear characters.
        # Only base-field parameters are requested, also in the extension cases.
        first_two = self.chi * self.column(self.labels, 1)

        @cache
        def trace(x):
            return int(first_two @ self.column(self.labels, x))

        return trace


def semidefinite(matrix):
    """Exact fraction-free symmetric elimination. Every retained pivot is positive."""
    a = matrix.tolist()
    divisor = 1
    for j, row in enumerate(a):
        pivot = row[j]
        if pivot < 0:
            return False
        if pivot == 0:
            # A zero diagonal in a PSD matrix forces its whole row to vanish.
            if any(row[j+1:]):
                return False
            continue
        for i in range(j+1, len(a)):
            upper = a[i]
            for k in range(i, len(a)):
                upper[k] = (pivot*upper[k] - row[i]*row[k]) // divisor
        divisor = pivot
    return True


def verify_spectra(q, X, M, expected):
    h = len(X)
    plus, minus = M[:, :h] + M[:, h:], M[:, :h] - M[:, h:]
    # Fixed-width products are exact: <= 4*(q-1)/2 per entry, q <= 12289.
    even, odd = (plus.T @ plus), (minus.T @ minus)
    assert not (even % 2).any() and not (odd % 2).any()
    even, odd = even//2, odd//2
    A = M[:, :h].T @ M[:, :h]
    F = M[:, :h].T @ M[:, h:]
    assert np.array_equal(A+F, even) and np.array_equal(A-F, odd)
    assert fmpz_mat(A.tolist()).det() > 0  # A is a Gram.
    identity = np.eye(h, dtype=np.int64)
    for H, tick in zip((even, odd), expected[:2]):
        assert semidefinite(1000*H - tick*q*identity)
        assert not semidefinite(1000*H - (tick+1)*q*identity)
    cross = expected[2]
    for sign in (1, -1):
        assert semidefinite(cross*A + sign*1000*F)
    assert any(not semidefinite((cross-1)*A + sign*1000*F) for sign in (1, -1))
    if q == 113:
        for H, low, high in [(even, 40, 64), (odd, 56, 80)]:
            assert fmpz_mat((H-low*identity).tolist()).rank() == 1
            assert np.trace(H) == 2*low + high
    return even, odd


def check_case(field, trace, name, X, expected):
    r, q = field.r, field.q
    h = len(X)
    wanted_h, row_plus, row_minus, *ticks = expected
    assert h == wanted_h
    D = X + [(-x) % r for x in X]
    assert len(set(D)) == 2*h and all(field.chi[x] == 1 for x in D)
    assert all(field.chi[(2*x) % r] == 1 for x in X)
    assert all(field.chi[(x-1) % r] == field.chi[(x+1) % r] == 1 for x in X[1:])
    clique = all(field.chi[(x-y) % r] == 1 for x, y in combinations(D, 2))
    assert clique == (name != 'anchor')
    if not clique:
        assert {613, 2024} <= set(X) and field.chi[1411] == -1
    else:
        squares = {x*x % r for x in X}
        assert len(squares) == h
        assert all(field.chi[(x-y) % r] == 1 for x, y in combinations(squares, 2))
    in_window = 2*h*(2*h+1) <= (q-1)//2
    assert in_window == (name not in ('full', 'omit-one'))
    if in_window:
        assert q <= 16*h*h
    rows = field.labels[field.chi == -1]
    M = np.column_stack([field.column(rows, x) for x in D])
    assert np.all(np.abs(M) == 1)
    even, odd = verify_spectra(q, X, M, ticks)
    if name == 'full':
        assert len(D) == r-1 and np.all(M.sum(axis=1) == 0)
    maxima = []
    counts = Counter()
    for sign, block, target in [(1, even, row_plus), (-1, odd, row_minus)]:
        sums = []
        for i, x in enumerate(X):
            total = 0
            for j, y in enumerate(X):
                if j == i:
                    assert 2*block[i,i] == q-1 + sign*(-2-trace(r-1))
                    continue
                ratio = y*pow(x, -1, r) % r
                paired = trace(ratio) + sign*trace(r-ratio)
                assert 2*block[i,j] == -2*(1+sign) - paired
                total += abs(paired)
                if sign == 1:
                    counts[min(ratio, r-ratio)] += 1
            sums.append(total)
        maxima.append(max(sums))
        assert maxima[-1] == target
        if sign == 1 and name in ('anchor', 'omit-one'):
            assert sums[0] > q
    physical = Counter(y*pow(x, -1, r) % r for x in D for y in D)
    assert physical[1] == physical[r-1] == 2*h
    assert len(physical) == 2 + 2*len(counts)
    for b, m in counts.items():
        assert physical[b] == physical[r-b] == 2*m
    print(q, name, h, *maxima, *ticks)


def main():
    for m, square, bound, floor in [(512, False, Fraction(61, 250), 243091),
                                     (128, True, Fraction(489, 500), 977760)]:
        value = hinge_majorant(m, square)
        assert value < bound and (value * 10**6).__floor__() == floor
        print('Bernstein degree', m, 'floor per million', floor)
    # Entries give h, two absolute row maxima, two floors and a ceiling.
    cases = {
        113: [('core', (3, 32, 32, 353, 495, 324))],
        137: [('core', (3, 24, 16, 326, 525, 262))],
        12289: [('anchor', (38, 12596, 5536, 417, 420, 124))],
        103: [('window', (36, 10196, 4192, 141, 429, 565)),
              ('omit-one', (50, 11564, 5280, 9, 411, 963)),
              ('full', (51, 11576, 5280, 0, 411, 1000))],
        109: [('window', (38, 11180, 4608, 145, 431, 555)),
              ('omit-one', (53, 12656, 6016, 9, 415, 965)),
              ('full', (54, 12668, 6016, 0, 415, 1000))],
    }
    for r, controls in cases.items():
        extension = r in (103, 109)
        field = Field(r, extension)
        trace = field.trace_function()
        if extension:
            downstairs = Field(r, False).trace_function()
            assert all(trace(u) == 2*r-downstairs(u)**2 for u in range(2, r))
            assert (downstairs(r-1) == 0) == (r % 4 == 3)
        pool = [x for x in range(2, (r+1)//2)
                if all(field.chi[t] == 1 for t in (x, x-1, x+1))]
        pool.sort(key=lambda x: (-abs(trace(x)+trace(r-x)), x))
        for name, expected in controls:
            if name == 'core':
                X = [1, 8, 52 if r == 113 else 17]
            elif name == 'full':
                X = [1, *pool]
            elif name == 'omit-one':
                X = [1, *pool[:-1]]
            else:
                # Largest even k=2h with k(k+1) <= (q-1)/2.
                h = (isqrt(2*field.q-1)-1)//4
                X = [1, *pool[:h-1]]
            check_case(field, trace, name, X, expected)
    print('All independent exact checks passed.')


if __name__ == '__main__':
    main()
