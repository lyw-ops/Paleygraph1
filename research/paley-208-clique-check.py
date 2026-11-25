"""Enumerate maximal clique translation orbits; certify every top eigenvalue.

R201 supplies the exact field rows and the primal/dual certifier for the full
completion. The clique bounds use only integer tests after numerical proposals.
"""
from collections import Counter
from fractions import Fraction
from math import floor
from pathlib import Path
from runpy import run_path

from flint import ctx, fmpz_mat
import numpy as np

COMPLETION = run_path(str(Path(__file__).with_name("paley-201-codegree-check.py")))
SCALE = 10**8


def maximal_through_zero(neighbors):
    """Bron-Kerbosch with pivot; a rooted maximal clique is globally maximal."""
    def expand(clique, possible, excluded):
        if not possible:
            if not excluded:
                yield tuple(sorted(clique))
            return
        pivots = possible | excluded
        pivot = (pivots & -pivots).bit_length() - 1
        candidates = possible & ~neighbors[pivot]
        while candidates:
            bit = candidates & -candidates
            candidates -= bit
            vertex = bit.bit_length() - 1
            yield from expand(clique + (vertex,), possible & neighbors[vertex],
                              excluded & neighbors[vertex])
            possible -= bit
            excluded |= bit

    yield from expand((0,), neighbors[0], 0)


def rooted_translates(clique, n):
    return {tuple(sorted((v - root) % n for v in clique)) for root in clique}


def positive_definite(matrix):
    """Sylvester's criterion with exact fraction-free elimination."""
    a = [row.copy() for row in matrix]
    previous = 1
    for i in range(len(a)):
        pivot = a[i][i]
        if pivot <= 0:
            return False
        for j in range(i + 1, len(a)):
            for k in range(i + 1, len(a)):
                entry = a[j][k] * pivot - a[j][i] * a[i][k]
                a[j][k], rem = divmod(entry, previous)
                assert rem == 0
        previous = pivot
    return True


def eigen_enclosure(block, denominator):
    mid = floor(np.linalg.eigvalsh(block)[-1] * (SCALE / denominator))

    def exceeds_top(tick):
        return positive_definite([
            [(tick * denominator if i == j else 0) - SCALE * x for j, x in enumerate(row)]
            for i, row in enumerate(block)])

    while exceeds_top(mid):
        mid -= 1
    while not exceeds_top(mid + 1):
        mid += 1
    return mid, mid + 1


def floor_ceil(x, y):
    return x.numerator * SCALE // x.denominator, -(-y.numerator * SCALE // y.denominator)


def exact_49(edge, nonedge):
    # The signed character of the four-element subgroup gives an exact dual.
    n = len(edge)
    assert n == 24
    support = [0, 6, 12, 18]
    assert all(not nonedge[j] for j in support)
    assert sum((-1)**i * int(edge[j]) for i, j in enumerate(support)) == 73
    # Scaled primal row nR. Its slack 73 I - nR has nonnegative eigenvalues.
    row = list(map(int, edge))
    coefficients = {2: -1, 3: -9, 5: -9, 9: 23, 10: -1, 11: -9}
    assert set(coefficients) == {j for j in range(1, n//2+1) if nonedge[j]}
    for j, value in coefficients.items():
        row[j] = row[-j] = value
    negative_slack = fmpz_mat([[row[(i-j) % n] - (73 if i == j else 0)
                                for j in range(n)] for i in range(n)])
    poly = negative_slack.charpoly()
    assert all(coef >= 0 for coef in poly.coeffs())
    print(f"  exact common optimum/q={Fraction(73, n*49)}; slack certificate {poly.factor()}")


def main():
    ctx.prec = 128
    for p, degree in [(5, 2), (7, 2), (5, 3), (41, 1), (97, 1), (401, 1)]:
        q, edge, off, nonedge = COMPLETION["exact_rows"](p, degree)
        n = len(edge)
        neighbors = [sum(1 << j for j in range(n) if j != i and not nonedge[(j-i) % n])
                     for i in range(n)]
        rooted_cliques = set(maximal_through_zero(neighbors))
        orbit_reps = sorted({min(rooted_translates(k, n)) for k in rooted_cliques})
        total = 0
        seen = set()
        intervals = []
        counts = Counter()
        for clique in orbit_reps:
            rooted = rooted_translates(clique, n)
            assert not (seen & rooted)
            seen.update(rooted)
            mask = sum(1 << v for v in clique)
            common = (1 << n) - 1
            for v in clique:
                assert (mask ^ (1 << v)) & ~neighbors[v] == 0
                common &= neighbors[v]
            assert common == 0
            orbit_size, rem = divmod(n * len(rooted), len(clique))
            assert rem == 0
            total += orbit_size
            counts[len(clique)] += 1
            block = [[int(edge[(i-j) % n]) for j in clique] for i in clique]
            low, high = eigen_enclosure(block, n*q)
            intervals.append((low, high, clique))
        assert seen == rooted_cliques
        best = max(intervals)
        _, free = COMPLETION["certify"](q, edge, off, nonedge, "free")
        separate = Fraction(best[1], SCALE) < free[0]
        print(f"q={q} maximal={total} rooted={len(seen)} orbits_by_size={dict(sorted(counts.items()))}"
              f" clique={best[:2]} free={floor_ceil(*free)} strict_gap={separate} witness={best[2]}")
        if q == 49:
            exact_49(edge, nonedge)
        if degree == 2:
            subgroup = range(0, n, (p+1)//2)
            signed_sum = sum(int(edge[j]) for j in subgroup)
            assert all(not nonedge[j] for j in subgroup)
            control = Fraction(signed_sum, n*q)
            predicted = (Fraction(q, 8) + Fraction(7, 8) + Fraction(1, n)
                         - Fraction(q+1, p+1)) / q
            assert control == predicted
            print(f"  subfield indicator/q={control}")


if __name__ == "__main__":
    main()
