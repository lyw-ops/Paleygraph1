"""Exact finite strong-square witnesses and small exhaustive searches for R203.

Coordinates encode field-polynomial coefficients low digit first in base p.
Only the small-prime branch-and-bound proves bounded-degree optimality.
"""
from collections import Counter
from itertools import combinations
from random import Random


class Field:
    def __init__(self, p, modulus):
        self.p = p
        self.degree = len(modulus)
        self.q = p ** self.degree
        self.modulus = modulus  # omit the leading monic term
        if self.degree > 1:
            assert self.degree in (2, 3)
            assert all((pow(x, self.degree, p) +
                        sum(c * x ** i for i, c in enumerate(modulus))) % p
                       for x in range(p))
        digits = [[x // p ** i % p for i in range(self.degree)] for x in range(self.q)]
        self.add = [[self.encode([x + y for x, y in zip(u, v)]) for v in digits] for u in digits]
        self.sub = [[self.encode([x - y for x, y in zip(u, v)]) for v in digits] for u in digits]
        self.mul = [[self.multiply(u, v) for v in digits] for u in digits]
        self.Q = sorted({self.mul[x][x] for x in range(1, self.q)})
        residues = set(self.Q)
        self.chi = [0] + [1 if x in residues else -1 for x in range(1, self.q)]
        assert len(self.Q) == (self.q - 1) // 2

    def encode(self, digits):
        return sum((v % self.p) * self.p ** i for i, v in enumerate(digits))

    def multiply(self, u, v):
        l = self.degree
        coeff = [0] * (2 * l - 1)
        for i, x in enumerate(u):
            for j, y in enumerate(v):
                coeff[i + j] += x * y
        for j in reversed(range(l, len(coeff))):
            for i, c in enumerate(self.modulus):
                coeff[j - l + i] -= c * coeff[j]
        return self.encode(coeff[:l])

    def sign(self, x, y):
        return self.chi[self.sub[x][y]]


def check_pair_counts(f, words, double):
    rows = {}
    for x, y in sorted(words):
        rows.setdefault(x, []).append(y)
    columns = Counter(y for x, y in words)
    pairs = Counter()
    for row in rows.values():
        pairs.update(zip(row[::2], row[1::2]))
    count = sum(pairs.values())
    energy = sum(v * v for v in columns.values())
    assert 2 * sum(w * w for w in pairs.values()) <= energy
    product = [sum(w * f.sign(t, u) * f.sign(t, v) for (u, v), w in pairs.items())
               for t in range(f.q)]
    endpoint = sum(w * (columns[u] + columns[v]) for (u, v), w in pairs.items())
    distinguish = sum(w * columns[t] for (u, v), w in pairs.items() for t in columns
                      if f.sign(t, u) * f.sign(t, v) == -1)
    assert endpoint <= energy
    assert 2 * distinguish == len(words) * count - sum(columns[t] * product[t] for t in columns) - endpoint
    assert distinguish <= 2 * double  # directed double-nonsquare pairs
    off_diagonal = sum(value * value for value in product) - f.q * sum(w * w for w in pairs.values())
    assert off_diagonal <= 0 or off_diagonal ** 2 <= 9 * f.q * count ** 4
    for x, ys in rows.items():
        for k in range(1, len(ys) + 1):
            common = {t for t in f.Q if all(f.sign(t, v) == -1 for v in ys[:k])}
            constrained = [t for z, t in words if f.sign(x, z) >= 0 and (z != x or t not in ys[:k])]
            assert all(t in common for t in constrained)
            assert 2 * len(words) <= len(f.Q) + 2 * (len(common) + 2 * len(words)
                                                     - len(rows) - len(columns) + k)


def stats(f, words, cap):
    assert len(words) == len(set(words))
    assert all(x in f.Q and y in f.Q for x, y in words)
    rows, cols = (Counter(w[i] for w in words) for i in range(2))
    assert max(rows.values()) <= cap and max(cols.values()) <= cap
    double = 0
    for (x, y), (z, t) in combinations(words, 2):
        sx, sy = f.sign(x, z), f.sign(y, t)
        assert sx == -1 or sy == -1
        double += sx == sy == -1
    energies = [sum(v * v for v in a.values()) for a in (rows, cols)]
    forms = [sum(h[u] * h[v] * f.sign(u, v) for u in h for v in h) for h in (rows, cols)]
    assert 4 * double == 2 * len(words) - sum(forms) - sum(energies)
    check_pair_counts(f, words, double)
    check_pair_counts(f, [(y, x) for x, y in words], double)
    return len(words), (max(rows.values()), max(cols.values())), double


def brute_small(f, cap, initial):
    # Transitivity under separate Q-scalings lets every nonempty optimum contain (1,1).
    words = [(x, y) for x in f.Q for y in f.Q]
    relative = [0] * len(words)
    row_bits, col_bits = Counter(), Counter()
    for i, (x, y) in enumerate(words):
        row_bits[x] |= 1 << i
        col_bits[y] |= 1 << i
        for j, (z, t) in enumerate(words):
            if f.sign(x, z) == -1 or f.sign(y, t) == -1:
                relative[i] |= 1 << j
    best = initial[:]
    rows, cols = Counter({1: 1}), Counter({1: 1})
    chosen = [0]

    def search(bits):
        nonlocal best
        # A proper colouring of the compatibility graph bounds a clique.
        remaining, ordered, bounds = bits, [], []
        colour = 0
        while remaining:
            colour += 1
            available = remaining
            while available:
                bit = available & -available
                i = bit.bit_length() - 1
                ordered.append(i)
                bounds.append(colour)
                remaining ^= bit
                available &= ~bit & ~relative[i]
        for i, b in zip(reversed(ordered), reversed(bounds)):
            if len(chosen) + b <= len(best):
                return
            x, y = words[i]
            rows[x] += 1
            cols[y] += 1
            chosen.append(i)
            if len(chosen) > len(best):
                best = [words[j] for j in chosen]
            cand = bits & relative[i]
            if rows[x] == cap:
                cand &= ~row_bits[x]
            if cols[y] == cap:
                cand &= ~col_bits[y]
            if cand:
                search(cand)
            chosen.pop()
            rows[x] -= 1
            cols[y] -= 1
            bits &= ~(1 << i)

    assert words[0] == (1, 1) and cap >= 2
    search(relative[0])
    return sorted(best)


def maximum_one_letter(f, sign):
    # Every nonempty clique/independent set can be scaled to contain 1.
    adj = [sum(1 << j for j, v in enumerate(f.Q) if f.sign(u, v) == sign) for u in f.Q]
    best = []
    def visit(chosen, candidates):
        nonlocal best
        if len(chosen) > len(best):
            best = chosen
        while len(chosen) + candidates.bit_count() > len(best):
            bit = candidates & -candidates
            i = bit.bit_length() - 1
            candidates ^= bit
            visit(chosen + [i], candidates & adj[i])

    visit([0], adj[0])
    return [f.Q[i] for i in best]


def affine_matching(f):
    # Nonsquare slope reverses all nonzero difference signs.
    c = f.chi.index(-1)
    choices = []
    for h in range(f.q):
        line = [(x, f.add[f.mul[c][x]][h]) for x in f.Q]
        choices.append([(x, y) for x, y in line if y in f.Q])
    return max(choices, key=len)


def greedy_repetition(f, seed):
    # Install a repeated row or column, then repair the matching and extend greedily.
    # Selecting just one changed word suffices to prove the resulting lower bound.
    rng = Random(203 + f.q)
    words = [(x, y) for x in f.Q for y in f.Q]
    rng.shuffle(words)
    best = []
    for new in words:
        if new in seed:
            continue
        x, y = new
        saved = [w for w in seed if f.sign(x, w[0]) == -1 or f.sign(y, w[1]) == -1]
        if all(u != x and v != y for u, v in saved):
            continue
        if len(saved) + 1 < len(seed) - 1 and best:
            continue
        code = saved + [new]
        rows = Counter(u for u, v in code)
        cols = Counter(v for u, v in code)
        for u, v in words:
            if rows[u] < 2 and cols[v] < 2 and all(f.sign(u, z) == -1 or f.sign(v, t) == -1
                                                    for z, t in code):
                code.append((u, v))
                rows[u] += 1
                cols[v] += 1
        if len(code) > len(best):
            best = sorted(code)
    return best


# Found by finite local search; the verifier needs only the listed pairs.
WITNESS_49 = [(2, 3), (2, 32), (4, 14), (4, 43), (7, 14), (13, 48), (19, 21),
              (21, 32), (31, 1), (31, 31), (32, 40), (40, 2), (40, 13),
              (42, 6), (42, 37), (48, 28)]
SUPPLIED_13 = [(1, 12), (3, 12), (4, 4), (4, 10), (9, 3), (9, 9), (10, 1), (12, 1)]


def run():
    for p, modulus in [(5, [0]), (13, [0]), (17, [0]), (5, [2, 0]),
                       (7, [1, 0]), (5, [1, 1, 0])]:
        f = Field(p, modulus)
        independent = maximum_one_letter(f, -1)
        clique = maximum_one_letter(f, 1)
        packing_upper = len(f.Q) * len(independent) // len(clique)
        print("local alpha, omega, fractional product cap", f.q, len(independent), len(clique), packing_upper)
        seed = affine_matching(f)
        repair = greedy_repetition(f, seed)
        if f.q == 49:
            repair = max([WITNESS_49, repair], key=len)
        if f.q == 13:
            print("supplied 13", stats(f, SUPPLIED_13, 2))
            repair = max([SUPPLIED_13, repair], key=len)
        print("field", f.q, "modulus", modulus, "matching", stats(f, seed, 1))
        print("degree two, repeated", stats(f, repair, 2), repair)
        if f.degree == 1:
            opt = brute_small(f, 2, max([seed, repair], key=len))
            print("degree two optimum", stats(f, opt, 2), opt)
        if f.degree == 2:
            c = f.chi.index(-1)
            line = max(([f.add[h][f.mul[c][i]] for i in range(p)
                         if f.add[h][f.mul[c][i]] in f.Q] for h in range(f.q)), key=len)
            rect = [(u, v) for u in line for v in line]
            assert len(line) == (p + 1) // 2
            print("unrestricted optimum square rectangle", stats(f, rect, len(line)), "line", line)
        if f.q == 125:
            rect = [(u, v) for u in independent for v in independent]
            print("unrestricted rectangle at 125", stats(f, rect, len(independent)), "symbols", independent)
            assert 67 * 10 ** 8 <= 81902 ** 2 <= 81903 ** 2 < 68 * 10 ** 8
            print("R194 theta-squared integer upper bound", 67)


if __name__ == "__main__":
    run()
