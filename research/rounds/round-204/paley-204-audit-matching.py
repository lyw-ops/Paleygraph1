"""Independent R204 checks. Ordinary Python, no imports of research programs.

Field labels use the archive's base-p digits. Generate the cyclic group by
a companion-matrix recurrence. Read pair witnesses as data and exclude larger
cliques of the compatibility graph by greedy coloring.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd


class CyclicField:
    def __init__(self, p, modulus):
        self.p = p
        d = len(modulus)
        self.q = p ** d
        self.digits = [tuple(z // p ** i % p for i in range(d)) for z in range(self.q)]
        self.label = {digits: i for i, digits in enumerate(self.digits)}
        # Iterate multiplication by s in a prime field, or X+s in an extension.
        for s in range(p):
            orbit = []
            seen = set()
            value = 1
            while value and value not in seen:
                seen.add(value)
                orbit.append(value)
                digits = self.digits[value]
                shifted = (0,) + digits[:-1]
                if d == 1:
                    value = value * s % p
                else:
                    value = self.label[tuple((s * u + v - digits[-1] * c) % p
                                             for u, v, c in zip(digits, shifted, modulus))]
            if value == 1 and len(orbit) == self.q - 1:
                break
        else:
            raise ValueError("no full multiplicative orbit")
        self.orbit = orbit
        self.log = {value: i for i, value in enumerate(orbit)}
        self.squares = orbit[::2]
        self.n = len(self.squares)

    def linear(self, x, y, coefficient):
        return self.label[tuple((u + coefficient * v) % self.p
                                for u, v in zip(self.digits[x], self.digits[y]))]

    def sign(self, x, y):
        if x == y:
            return 0
        return (-1) ** (self.log[self.linear(x, y, -1)] % 2)


# The displayed best witnesses / field-49 certificate in the research source.
WITNESSES = {
    5: [(1, 1), (4, 4)],
    13: [(1, 1), (3, 3), (4, 9), (9, 4), (10, 12), (12, 10)],
    17: [(1, 1), (2, 4), (4, 9), (8, 2), (9, 8), (13, 15), (16, 13)],
    25: [(1, 1), (2, 7), (3, 11), (7, 2), (8, 14), (14, 23), (16, 19),
         (19, 4), (22, 8)],
    29: [(1, 1), (4, 23), (5, 4), (6, 16), (9, 25), (13, 13), (16, 7),
         (20, 5), (22, 28), (23, 9), (24, 20), (25, 22)],
    37: [(1, 1), (3, 25), (4, 3), (7, 11), (9, 12), (10, 30), (11, 16),
         (16, 26), (21, 10), (25, 34), (27, 21), (30, 27), (33, 33)],
    41: [(1, 1), (2, 4), (4, 10), (5, 23), (10, 16), (16, 5), (18, 33),
         (21, 20), (32, 18), (33, 31), (36, 40), (39, 39), (40, 25)],
    49: [(40, 13), (43, 3), (13, 8), (21, 4), (5, 21), (8, 42), (31, 25),
         (28, 48), (32, 2), (24, 40), (6, 6), (42, 14), (37, 35), (14, 31),
         (4, 19), (1, 32)],
}


def check_words(field, words):
    for column in zip(*words):
        assert len(set(column)) == len(words) and set(column) <= set(field.squares)
    double = 0
    for (x, y), (u, v) in combinations(words, 2):
        first, second = field.sign(x, u), field.sign(y, v)
        assert min(first, second) == -1
        double += first == second
    return double


def affine(field):
    # Use the archive's first nonsquare and unused row to check its counts.
    a = min(field.orbit[1::2])
    length = field.q - 1
    line = []
    for j, x in enumerate(field.squares):
        y = field.linear(field.orbit[(2 * j + field.log[a]) % length], 1, 1)
        if y in field.squares:
            line.append((x, y))
    assert 2 * len(line) == field.n
    missing = set(field.squares) - {x for x, y in line}
    return line + [(min(missing), 1)]


def power_minimum(field):
    signs = [field.sign(1, x) for x in field.squares]
    n = len(signs)
    counts = []
    for e in range(n):
        if gcd(e, n) == 1:
            positive = sum(s == signs[i * e % n] == 1 for i, s in enumerate(signs))
            negative = sum(s == signs[i * e % n] == -1 for i, s in enumerate(signs))
            assert negative == positive + 1 and 8 * positive >= n - 6
            counts.append(positive)
        else:
            assert len({i * e % n for i in range(n)}) <= n // 2
    return min(counts)


def adjacency(vertices, compatible):
    return [sum(1 << j for j, w in enumerate(vertices) if compatible(v, w))
            for v in vertices]


class CliqueCheck:
    def __init__(self, adj):
        self.adj = adj
        self.nodes = 0

    def find(self, avail, goal):
        """Find a clique of size goal in avail, or exclude it by a coloring."""
        self.nodes += 1
        if not goal:
            return True
        if avail.bit_count() < goal:
            return False
        colored = []
        remaining = avail
        color = 0
        while remaining:
            color += 1
            independent = remaining
            while independent:
                bit = independent & -independent
                v = bit.bit_length() - 1
                independent &= ~bit & ~self.adj[v]
                remaining ^= bit
                colored.append((color, v))
        for color, v in reversed(colored):
            # Remaining vertices are covered by the first 'color' independent sets.
            if color < goal:
                return False
            if self.find(avail & self.adj[v], goal - 1):
                return True
            avail ^= 1 << v
        return False


def matching_exclusion(field, goal):
    n = field.n
    if goal > n:
        return "row count"
    # Above half, any cyclic row set of size goal has a consecutive run of
    # length at least ceil(goal/(n-goal)); there are at most n-goal runs.
    missing = n - goal
    forced = 3 if not missing else min(3, (goal + missing - 1) // missing)
    symbols = field.squares
    signs = [[field.sign(x, y) for y in symbols] for x in symbols]
    vertices = list(product(range(n), repeat=2))
    def compatible(v, w):
        x, y = v
        u, t = w
        return x != u and y != t and min(signs[x][u], signs[y][t]) < 0

    adj = adjacency(vertices, compatible)
    check = CliqueCheck(adj)
    # Multiplicative row/column translations put the first run vertex at (0,0)
    # in log-square coordinates; the other forced labels are consecutive rows.
    def fixed_run(avail, done):
        if done == forced:
            return check.find(avail, goal - done)
        choices = avail & (((1 << n) - 1) << (done * n))
        while choices:
            bit = choices & -choices
            choices ^= bit
            if fixed_run(avail & adj[bit.bit_length() - 1], done + 1):
                return True
        return False

    assert not fixed_run(adj[0], 1)
    return f"no {goal}-clique; {check.nodes} coloring-search calls"


def square_exclusion(field):
    r = field.p
    # H has a clique F_r^* and no independent set of size (r+3)/2.
    assert all(field.sign(x, y) == 1 for x, y in combinations(range(1, r), 2))
    symbols = field.squares
    adj = adjacency(symbols, lambda u, v: field.sign(u, v) < 0)
    check = CliqueCheck(adj)
    assert not check.find((1 << len(symbols)) - 1, (r + 3) // 2)
    upper = Fraction(field.n * ((r + 1) // 2), r - 1)
    assert upper == len(WITNESSES[field.q])
    return f"one-letter coloring and clique averaging give {upper}"


def count_below(field, threshold):
    """Exact inertia of A-threshold*I by symmetric rational elimination."""
    symbols = field.squares
    matrix = [[Fraction((field.sign(x, y) > 0) - threshold * (x == y))
               for y in symbols] for x in symbols]
    negative = 0
    while matrix:
        # Diagonal pivots suffice for the two fixed matrices checked here.
        pivot = next(i for i, row in enumerate(matrix) if row[i])
        matrix[0], matrix[pivot] = matrix[pivot], matrix[0]
        for row in matrix:
            row[0], row[pivot] = row[pivot], row[0]
        top = matrix[0]
        negative += top[0] < 0
        factors = [row[0] / top[0] for row in matrix[1:]]
        matrix = [[v - factor * w for v, w in zip(row[1:], top[1:])]
                  for row, factor in zip(matrix[1:], factors)]
    return negative


def main():
    double_counts = {5: 1, 13: 3, 17: 3, 25: 6, 29: 6, 37: 9, 41: 12, 49: 15}
    args = [(5, (0,)), (3, (1, 0)), (13, (0,)), (17, (0,)), (5, (2, 0)),
            (29, (0,)), (37, (0,)), (41, (0,)), (7, (1, 0)), (5, (1, 1, 0))]
    for p, modulus in args:
        field = CyclicField(p, modulus)
        q = field.q
        repaired = affine(field)
        double = check_words(field, repaired)
        minimum = power_minimum(field)
        assert q < 13 or minimum > 0
        print(f"q={q}: line+1 {len(repaired)}, double {double}, unit minimum {minimum}",
              flush=True)
        if q in WITNESSES:
            words = WITNESSES[q]
            assert check_words(field, words) == double_counts[q]
            if len(modulus) == 2:
                exclusion = square_exclusion(field)
            else:
                exclusion = matching_exclusion(field, len(words) + 1)
            print(f"  {len(words)} words, {double_counts[q]} double; {exclusion}", flush=True)
        elif q == 125:
            assert len(repaired) == 32 and double == 13 and field.n == 62
            # R194 outward order-125 theta-plus endpoints, inverted by n/theta-plus.
            upper = 62 / Fraction(3784987332620, 500000000001)
            lower = 62 / Fraction(31000000000031, 4095125990625)
            assert 67 <= lower * lower <= upper * upper < 68
            counts = [count_below(field, t) for t in (-3, 1)]
            assert counts == [25, 37] and sum(counts) > field.n - 1
            print(f"  projection cap 62; negative inertia counts {counts} give matching cap 61")
            print(f"  theta-minus {lower} to {upper}; unrestricted code cap 67")


if __name__ == "__main__":
    main()
