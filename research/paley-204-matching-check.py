"""Exact R204 matching checks. Run with ordinary Python from the checkout root.

The polynomial-basis arithmetic comes from the archived R203 field helper.
The matching check, normalized exhaustive small search and line tests are separate.
"""
from itertools import combinations
from math import gcd
from pathlib import Path
from runpy import run_path


Field = run_path(str(Path(__file__).with_name("paley-203-fibres-check.py")))["Field"]
ANCHORS = {
    13: [(1, 1), (3, 3), (4, 9), (9, 4), (10, 12), (12, 10)],
    17: [(1, 1), (2, 4), (4, 9), (8, 2), (9, 8), (13, 15), (16, 13)],
}


# Finite witness discovered by local search. Only the pair check enters the lower bound.
SQUARE_49 = [(40, 13), (43, 3), (13, 8), (21, 4), (5, 21), (8, 42),
             (31, 25), (28, 48), (32, 2), (24, 40), (6, 6), (42, 14),
             (37, 35), (14, 31), (4, 19), (1, 32)]


def verify(field, words):
    n = len(words)
    assert all(x in field.Q and y in field.Q for x, y in words)
    assert len({x for x, _ in words}) == len({y for _, y in words}) == n
    double = 0
    for (x, y), (u, v) in combinations(words, 2):
        sx, sy = field.sign(x, u), field.sign(y, v)
        assert -1 in (sx, sy)
        double += sx == sy == -1
    return double


def affine(field):
    a = field.chi.index(-1)
    line = [(x, field.add[field.mul[a][x]][1]) for x in field.Q]
    line = [(x, y) for x, y in line if y in field.Q]
    rows = {x for x, _ in line}
    repaired = line + [(next(x for x in field.Q if x not in rows), 1)]
    assert 2 * len(line) == len(field.Q)
    verify(field, repaired)
    return repaired


def exact_small(field, seed):
    # Normalize one word to (1,1) by two independent square multiplications.
    symbols = field.Q
    assert symbols[0] == 1
    full = (1 << len(symbols)) - 1
    best = list(seed)
    choices = [(x, full ^ 1) for x in symbols[1:]]
    nonsquare = {y: sum(1 << i for i, z in enumerate(symbols) if field.sign(y, z) == -1)
                 for y in symbols}
    nodes = 0

    def restrict(choices, x, y, bit):
        return [(u, mask & ~bit & (full if field.sign(u, x) == -1 else nonsquare[y]))
                for u, mask in choices]

    def search(chosen, choices):
        nonlocal best, nodes
        nodes += 1
        if len(chosen) > len(best):
            best = list(chosen)
        choices = [(u, mask) for u, mask in choices if mask]
        if len(chosen) + len(choices) <= len(best):
            return
        idx = min(range(len(choices)), key=lambda i: choices[i][1].bit_count())
        x, mask = choices.pop(idx)
        while mask:
            bit = mask & -mask
            mask ^= bit
            y = symbols[bit.bit_length() - 1]
            search(chosen + [(x, y)], restrict(choices, x, y, bit))
        search(chosen, choices)

    search([(1, 1)], restrict(choices, 1, 1, 1))
    verify(field, best)
    return sorted(best), nodes


def power_forbidden(field):
    n = len(field.Q)
    exponents = [e for e in range(n) if gcd(e, n) == 1]
    counts = {e: 0 for e in exponents}
    for t in field.Q:
        if field.sign(1, t) != 1:
            continue
        value = 1
        for e in range(1, n):
            value = field.mul[t][value]
            if e in counts and field.sign(1, value) == 1:
                counts[e] += 1
    assert 8 * min(counts.values()) >= n - 6
    if field.q >= 13:
        assert min(counts.values()) > 0
    return len(exponents), min(counts.values())


def main():
    for p, modulus in [(5, [0]), (13, [0]), (17, [0]), (5, [2, 0]),
                       (29, [0]), (37, [0]), (41, [0]), (7, [1, 0]), (5, [1, 1, 0])]:
        field = Field(p, modulus)
        seed = affine(field)
        print(f"q={field.q} affine+1={len(seed)} unordered_double={verify(field, seed)}")
        if field.q in ANCHORS:
            anchor = ANCHORS[field.q]
            print(f"  anchor={len(anchor)} unordered_double={verify(field, anchor)}")
            if len(anchor) > len(seed):
                seed = anchor
        print(f"  unit powers, minimum number of forbidden ratios={power_forbidden(field)}")
        if field.degree == 1 or field.q == 25:
            best, nodes = exact_small(field, seed)
            print(f"  exact={len(best)} states={nodes} unordered_double={verify(field, best)} {best}")
        elif field.degree == 2:
            assert len(SQUARE_49) == ((p + 1) // 2)**2
            print(f"  exact={len(SQUARE_49)} (square-order theta); unordered_double={verify(field, SQUARE_49)}")
        else:
            print(f"  upper={len(field.Q)} (injective projection); lower={len(seed)}")


if __name__ == "__main__":
    main()
