"""Exact matching-autocorrelation, stable-profile and weighted-clique checks."""

from pathlib import Path
import runpy
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
from itertools import combinations_with_replacement

base = runpy.run_path(str(Path(__file__).with_name("paley-205-conflict-check.py")))
Program, S = base["Program"], base["S"]


def maximal(adj):
    def visit(chosen, possible, done):
        if not (possible or done):
            yield tuple(sorted(chosen))
            return
        pivot = max(possible | done, key=lambda v: len(possible & adj[v]))
        for v in sorted(possible - adj[pivot]):
            yield from visit(chosen + [v], possible & adj[v], done & adj[v])
            possible.remove(v)
            done.add(v)

    yield from visit([], set(range(len(adj))), set())


def data(q):
    p = Program(q)
    n = p.n
    adj = [{j for j in range(n) if p.sign[(i - j) % n] == 1} for i in range(n)]
    cl = list(maximal(adj))
    labels = np.full((n, n), -1, dtype=int)
    for h, pts in enumerate(p.columns):
        for i, j in pts:
            labels[i, j] = h

    def record(points):
        return tuple(
            np.bincount(
                [labels[i, j] for i, j in points if labels[i, j] >= 0],
                minlength=len(p.c),
            )
        )

    # For an orbit-constant row each rectangle depends only on its two orbit-count vectors.
    orbit = base["orbits"](n, base["FIELDS"][q][0])
    coord = {v: i for i, group in enumerate(orbit) for v in group}
    reps = {}
    for clique in cl:
        key = tuple(sorted(coord[v] for v in clique))
        reps[key] = clique
    cuts = set()
    for C, D in combinations_with_replacement(reps.values(), 2):
        cuts.add((record((i, j) for i in C for j in D), int(not (0 in C and 0 in D))))
    return p, adj, cl, cuts, record


def solve(p, cuts, k, use_psd=True):
    # All coefficients below are outward-relaxed rational inequalities for z>=0.
    rows = [([-int(v) for v in row], S) for row in (p.hi if use_psd else [])]
    num_psd = len(rows)
    for row in p.marg:
        rows.extend(
            [(row, 1), ([-v for v in row], -max(Fraction(0), 2 - Fraction(p.n, k)))]
        )
    rows.extend(sorted(cuts))
    # Propose dual multipliers by maximizing size with a penalized feasibility slack.
    A = np.array(
        [
            np.array(a, dtype=float) / (S if i < num_psd else 1)
            for i, (a, b) in enumerate(rows)
        ]
    )
    b = np.array(
        [float(v) / (S if i < num_psd else 1) for i, (a, v) in enumerate(rows)]
    )
    # Common slack for search. Real rows always have zero slack.
    sol = linprog(
        [*-np.array(p.c), 10000],
        A_ub=np.column_stack([A, -np.ones(len(rows))]),
        b_ub=b,
        bounds=(0, None),
    )
    assert sol.success
    y = [max(0, int(round(-v * S))) for v in sol.ineqlin.marginals]
    assert min(y) >= 0
    residual = [int(v) * S * S for v in p.c]
    bound = Fraction(1)
    for i, ((a, b), v) in enumerate(zip(rows, y)):
        if v:
            scale = S if i < num_psd else 1
            bound += Fraction(v * b, S * scale)
            for j, c in enumerate(a):
                residual[j] -= v * int(c) * (S // scale)
    bound += Fraction(sum(max(0, v) for v in residual), S * S)
    return bound


def all_cliques(p, adj, record):
    n = p.n
    graph = [
        {
            k * n + l
            for k in range(n)
            for l in range(n)
            if (i, j) != (k, l) and (i == k or j == l or (k in adj[i] and l in adj[j]))
        }
        for i in range(n)
        for j in range(n)
    ]
    cuts = set()
    count = 0
    for clique in maximal(graph):
        cuts.add((record(divmod(v, n) for v in clique), int(0 not in clique)))
        count += 1
    return count, cuts


def stars(p, adj, record):
    cuts = set()
    for i in range(p.n):
        for j in range(p.n):
            pts = [(i, u) for u in adj[j] | {j}] + [(t, j) for t in adj[i]]
            cuts.add((record(pts), int((0, 0) not in pts)))
    return cuts


WEIGHTS = {
    29: (
        1000000,
        [
            10,
            1100,
            77210,
            266202,
            15012,
            140463,
            6,
            51,
            174279,
            121830,
            11564,
            191176,
            0,
            128052,
            240918,
            91966,
            40004,
            193242,
            60164,
            0,
            216394,
            5356,
        ],
    ),
    125: (
        1000000,
        [
            27498,
            38869,
            7,
            61224,
            6512,
            12128,
            24107,
            48467,
            7459,
            23814,
            25497,
            45907,
            18,
            9,
            22575,
            31796,
            14854,
            20457,
            17,
            103,
            80,
            2742,
            17998,
            33268,
            24,
            8661,
            31,
            16,
            5,
            43154,
            20026,
            23590,
            44150,
            17149,
            23132,
            27346,
            11846,
            10149,
            45586,
            4,
            91,
            38,
            7361,
            52105,
            2816,
            12392,
            28,
            63,
            2023,
            17,
            167616,
        ],
    ),
}


def exact_cone(matrix, target):
    """A numerical basic solution selects columns; exact elimination proves membership."""
    m, n = matrix.shape
    res = linprog(
        np.zeros(n), A_eq=matrix, b_eq=np.array(target, dtype=float), bounds=(0, None)
    )
    if not res.success:
        return False
    used = np.where(res.x > 1e-10)[0]
    # An empty positive support is possible only for zero target.
    rows = [
        [Fraction(int(v)) for v in row] + [Fraction(t)]
        for row, t in zip(matrix[:, used], target)
    ]
    for j in range(len(used)):
        pivot = next(i for i in range(j, m) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        divisor = rows[j][j]
        rows[j] = [v / divisor for v in rows[j]]
        for h in range(m):
            if h != j and rows[h][j]:
                v = rows[h][j]
                rows[h] = [a - v * b for a, b in zip(rows[h], rows[j])]
    return all(row[-1] >= 0 for row in rows[: len(used)]) and all(
        row[-1] == 0 for row in rows[len(used) :]
    )


def profile_check(q, p, adj, cl, x):
    n = p.n
    orb = base["orbits"](n, base["FIELDS"][q][0])

    def counts(c):
        return tuple(len(set(c) & set(o)) for o in orb)

    indep = maximal([set(range(n)) - {i} - a for i, a in enumerate(adj)])
    indmat = np.array(sorted(set(counts(c) for c in indep)))
    # Convex combinations of uniform orbit averages of maximal independent sets,
    # with nonnegative downward slack, in orbit-total coordinates.
    m = len(orb)
    matrix = np.block(
        [
            [indmat.T, -np.eye(m, dtype=int)],
            [np.ones((1, len(indmat)), dtype=int), np.zeros((1, m), dtype=int)],
        ]
    )
    a = [[Fraction(0)] * n for _ in range(n)]
    a[0][0] = Fraction(1)
    for pts, v in zip(p.columns, x):
        for i, j in pts:
            a[i][j] = v
    reps = {counts(c): c for c in cl}
    for c in reps.values():
        target = [sum(a[i][j] for i in c for j in o) for o in orb]
        if not exact_cone(matrix, target + [1]):
            return False
    return True


def verify_rational(p, k, weights, cuts):
    den, numerators = weights
    assert len(numerators) == len(p.c) and min(numerators) >= 0
    assert den + sum(a * b for a, b in zip(p.c, numerators)) == k * den
    for row in p.marg:
        marginal = sum(a * b for a, b in zip(row, numerators))
        assert max(0, (2 * k - p.n) * den) <= k * marginal <= k * den
        if k == p.n:
            assert marginal == den
    for freq, row in zip(p.freq, p.lo):
        if k == p.n and 0 in freq:
            continue  # Constant marginal, hence the nontrivial axial modes vanish.
        assert den * S + sum(a * b for a, b in zip(row, numerators)) >= 0
    for row, rhs in cuts:
        assert sum(int(a) * b for a, b in zip(row, numerators)) <= rhs * den
    return [Fraction(v, den) for v in numerators]


def maximum_clique_mass(q, program, adjacency, maximal_cliques, numerators):
    """Maximum weight away from the marked origin, in integer numerator units."""
    from functools import lru_cache
    from itertools import combinations

    n = program.n
    group = base["orbits"](n, base["FIELDS"][q][0])
    multipliers = next(orbit for orbit in group if 1 in orbit)
    coord_masks = [sum(1 << i for i in orbit) for orbit in group]
    neighbors = [sum(1 << j for j in a) for a in adjacency]
    full = (1 << n) - 1

    def elements(mask):
        while mask:
            bit = mask & -mask
            yield bit.bit_length() - 1
            mask -= bit

    def counts(mask):
        return [(mask & orbit).bit_count() for orbit in coord_masks]

    def common(mask):
        result = full
        for x in elements(mask):
            result &= neighbors[x]
        return result

    @lru_cache(None)
    def canonical(mask):
        return min(sum(1 << ((x * m) % n) for x in elements(mask)) for m in multipliers)

    # Every clique is a subset of some maximal one. W is invariant under
    # independent actions in the two coordinates, so choose actual orbit reps.
    cores = sorted(
        {
            canonical(sum(1 << x for x in subset))
            for clique in maximal_cliques
            for size in range(len(clique) + 1)
            for subset in combinations(clique, size)
        }
    )
    core_counts = np.array([counts(c) for c in cores], dtype=np.int64)
    choices, inverse = np.unique(core_counts > 0, axis=0, return_inverse=True)
    matrix = np.zeros((n, n), dtype=np.int64)
    for value, pairs in zip(numerators, program.columns):
        for i, j in pairs:
            matrix[i, j] = value
    representatives = [orbit[0] for orbit in group]
    weight = matrix[np.ix_(representatives, representatives)]
    assert np.max(numerators) * (n * n + 2 * n) < 2**63

    @lru_cache(None)
    def arm_weight(space):
        # Compute simultaneously for each allowed column-clique type.
        totals = np.array(counts(space), dtype=np.int64) @ weight
        result = (choices * totals).max(axis=1)
        if space.bit_count() < 2:
            return result
        # Every shore of a maximal complete join is an intersection of open
        # neighborhoods inside space. For a nonempty shore X its partner is
        # space intersect N(X); consider both nonempty shores once.
        shores = {space}
        for x in elements(space):
            shores.update([s & neighbors[x] for s in shores])
        for left in shores:
            if not left:
                continue
            right = space & common(left)
            if not right or left >= right:
                continue
            split = arm_weight(canonical(left)) + arm_weight(canonical(right))
            np.maximum(result, split, out=result)
        return result

    arms = np.array([arm_weight(canonical(common(c))) for c in cores])[:, inverse]
    values = core_counts @ weight @ core_counts.T + arms + arms.T
    return int(values.max())


def main():
    import sys

    controls = runpy.run_path(
        str(Path(__file__).with_name("paley-204-audit-matching.py"))
    )
    for q in map(int, sys.argv[1:] or [17, 29, 25, 49, 125]):
        p, adj, cl, rects, record = data(q)
        field = base["Field"](*base["FIELDS"][q])
        words = controls["affine"](field) if q == 125 else controls["WITNESSES"][q]
        controls["check_words"](field, words)
        assert len(words) == {17: 7, 29: 12, 25: 9, 49: 16, 125: 32}[q]
        if q in [25, 49]:
            from math import isqrt

            assert (isqrt(q) + 1) ** 2 == 4 * len(words)
            print(q, "matching meets square cap:", len(words))
            continue
        cross = stars(p, adj, record)
        if q in [17, 29]:
            count, allcuts = all_cliques(p, adj, record)
            assert count == {17: 416, 29: 18648}[q]
            # Compare the independent structural recursion against explicit
            # maximal-clique enumeration at each small prime.
            probe = [1 + (37 * j + 17 * j * j) % 67 for j in range(len(p.c))]
            direct = max(
                sum(int(a) * v for a, v in zip(row, probe)) for row, _ in allcuts
            )
            assert maximum_clique_mass(q, p, adj, cl, probe) == direct
            bound = solve(p, cross, p.n, use_psd=(q == 17))
            assert bound < p.n
            print(
                q,
                "full endpoint contradiction: conditional objective <=",
                bound,
                "; maximal J-cliques",
                count,
            )
        if q == 17:
            assert base["check_full"](p, q) == p.n
            lo, hi = Fraction(1414213, 1000000), Fraction(1414214, 1000000)
            assert lo * lo < 2 < hi * hi
            for t in [lo, hi]:
                x = [
                    (a + b * t) / 4
                    for a, b in [
                        (0, 1),
                        (2, -1),
                        (3, -2),
                        (0, 0),
                        (-2, 2),
                        (-2, 2),
                        (4, -2),
                    ]
                ]
                assert profile_check(q, p, adj, cl, x)
                assert all(
                    sum(int(a) * v for a, v in zip(row, x)) <= h for row, h in rects
                )
            print(q, "full quadratic row passes all STAB profiles and rectangles")
        else:
            k = 14 if q == 29 else 52
            x = verify_rational(p, k, WEIGHTS[q], rects if q == 29 else rects | cross)
            assert profile_check(q, p, adj, cl, x)
            print(q, "exact rational row passes all STAB profiles and rectangles:", k)
            if q == 125:
                worst = maximum_clique_mass(q, p, adj, cl, WEIGHTS[q][1])
                assert worst == 991565 <= WEIGHTS[q][0]
                print(
                    q,
                    "all J-cliques pass at",
                    k,
                    "; largest clique numerator away from origin:",
                    worst,
                )
            if q == 29:
                weights = (
                    1300000,
                    [
                        0,
                        18624,
                        85405,
                        339594,
                        1017,
                        155360,
                        0,
                        3974,
                        194643,
                        130809,
                        9297,
                        242653,
                        0,
                        184932,
                        270040,
                        102117,
                        54960,
                        223864,
                        71630,
                        14286,
                        260714,
                        0,
                    ],
                )
                x = verify_rational(p, 13, weights, allcuts)
                assert profile_check(q, p, adj, cl, x)
                print(q, "all J-cliques and all STAB profiles pass at 13")


if __name__ == "__main__":
    main()
