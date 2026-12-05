"""Check the mixed product, genuine band samples, and warm endpoint readouts."""

from collections import Counter
from contextlib import redirect_stdout
from fractions import Fraction
from functools import reduce
from io import StringIO
from math import isqrt, prod
from runpy import run_path

from flint import arb, ctx


RELATIONS = ((1, 1, 2), (1, 1, 3), (3, 1, 2), (3, 1, 3), (6, 2, 2))
FORMS = ((1, 4), (2, 2), (1, 3), (1, 5), (3, 4), (3, 5), (9, 3), (6, 5), (12, 4))


def circle(k, q):
    k %= q
    return min(k, q-k)


def repeated_forms():
    terms = Counter()
    for a, b, degree in RELATIONS:
        terms[a*degree, b*degree % 6] += 1
        for j in range(degree):
            terms[a, (b+6*j//degree) % 6] += 1
    assert {key for key, count in terms.items() if count == 1} == set(FORMS)
    assert all(count in (1, 2) for count in terms.values())
    assert [circle(9*a+4*b, 24) for a, b in FORMS] == [1, 2, 3, 5, 5, 1, 3, 2, 4]
    assert sum(a for a, _ in FORMS) == 38
    return tuple(key for key, count in terms.items() if count == 2)


def band_rows(symbol, radius, repeated):
    q = len(symbol)
    assert q % 6 == 0

    def arguments(forms, u):
        return [(a*u+b*(q//6)) % q for a, b in forms]

    rows = {}
    for u in range(q):
        targets = arguments(FORMS, u)
        if 0 in targets or 0 in arguments(repeated, u):
            continue
        assert prod(symbol[k] for k in targets) == 1
        if all(circle(k, q) <= radius*q for k in targets):
            rows[u] = targets
    return rows


def positive_coverage(symbol, rows):
    visits = Counter(k for targets in rows.values() for k in targets if symbol[k] == 1)
    assert sum(visits.values()) >= len(rows)
    assert all(count <= 38 for count in visits.values())
    return max(visits.values(), default=1)


def genuine_bands(shared, repeated):
    signs = shared["signs"]
    p = 12289
    assert all(p % j for j in range(2, isqrt(p)+1))
    primitive = next(g for g in range(2, p) if all(pow(g, (p-1)//r, p) != 1 for r in (2, 3)))
    radius = Fraction(11, 48)
    for q in (96, 384, 1536):
        labels = signs(p, primitive, q)
        rows = band_rows(labels, radius, repeated)
        interval = [u for u in range(q) if abs(Fraction(u, q)-Fraction(3, 8)) <= Fraction(1, 576)]
        assert all(u in rows for u in interval)
        assert len(interval) >= Fraction(q, 288)-1
        selected = {u: rows[u] for u in interval}
        multiplicity = positive_coverage(labels, selected)
        width = q//4
        power = [Fraction(max(width-circle(k, q), 0), width)**2 for k in range(q)]
        energy = sum(power[k] for k, label in enumerate(labels) if label == 1)/q
        lower = sum(min(power[k] for k in targets) for targets in selected.values())/(multiplicity*q)
        assert 0 < lower <= energy
        print(f"p={p}, q={q}, guaranteed-window inputs={len(interval)}, band inputs={len(rows)}",
              f"Fejer positive energy={float(energy):.9g}, certified lower={float(lower):.9g}")


def warm_endpoints(shared, repeated):
    roots, transform = shared["roots"], shared["transform"]
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, y = (fixture[k] for k in ("n", "a", "m", "y"))
    for q in (30, 90):
        symbol = [fixture["f"]["s"]["symbol"][u*n//q] for u in range(q)]
        unit = roots(q)
        rows = band_rows(symbol, Fraction(1, 4), repeated)
        multiplicity = positive_coverage(symbol, rows)
        assert rows
        for s in (a-1, m-1):
            profile = {c: (-sum(y[s][c::q], arb(0))).nonnegative_part()/arb(n//q).sqrt()
                       for c in range(q)}
            power = [abs(transform(profile, unit, k))**2 for k in range(q)]
            lower = sum((reduce(arb.min, (power[k] for k in targets)) for targets in rows.values()), arb(0))
            lower /= multiplicity*q
            actual = sum((power[k] for k, sign in enumerate(symbol) if sign == 1), arb(0))/q
            assert (actual-lower).lower() >= 0
            print(f"p=181 warm clock={s}, q={q}, band inputs={len(rows)},",
                  f"positive energy={actual.str(10)}, certified lower={lower.str(10)}")


def square_controls():
    for q in (256, 1024):
        sign = [0]+[-1 if 3*circle(k, q) < q else 1 for k in range(1, q)]
        for k in range(1, q):
            if 2*k % q:
                assert sign[k]*sign[(k+q//2) % q] == sign[2*k % q]
        assert all(sign[k] == -1 for k in range(1, q//4))

    cases = ((33163297, 16, 11963586), (2141202113, 32, 578448308),
             (14490205841, 44, 2113896131))
    for p, q, root in cases:
        assert p % 4 == 1 and all(p % j for j in range(3, isqrt(p)+1, 2))
        assert pow(root, q, p) == 1 and all(pow(root, k, p) != 1 for k in range(1, q))
        assert (p-1)//2 % q == 0
        assert (q*q-1)**3 < (p-1)//2 <= (q*q)**3
        for k in range(1, q//4):
            for orientation in (+1, -1):
                x = pow(root, orientation*k % q, p)
                assert pow((1-x) % p, (p-1)//2, p) == p-1
        print(f"genuine zero-band control p={p}, q={q}, root={root}, T={q*q}")


def fixed_order_patterns():
    examples = ((97, 8, 64), (641, 16, 391), (241, 20, 106),
                (3457, 32, 3176), (55793, 44, 52600))
    for p, q, root in examples:
        assert all(p % j for j in range(2, isqrt(p)+1))
        assert (p-1) % (4*q) == 0 and q % 2 == 0 and q % 3 != 0
        assert pow(root, q, p) == 1 and all(pow(root, k, p) != 1 for k in range(1, q))
        lift = next(x for x in range(2, p) if pow(x, 4, p) == root and pow(x, 4*q, p) == 1)
        for k in range(1, q):
            square_factor = pow(lift, q+2*k, p)
            assert pow(square_factor, (p-1)//2, p) == 1
            normalized = (1-pow(root, k, p))*pow(square_factor, -1, p) % p
            expected = p-1 if 3*circle(k, q) < q else 1
            assert pow(normalized, (p-1)//2, p) == expected
        print(f"genuine entire band pattern p={p}, q={q}, root={root}")


if __name__ == "__main__":
    ctx.prec = 1024
    shared = run_path("coordination/drafts/round-296-warm-bank-few-class-positive-leakage-check.py")
    repeated = repeated_forms()
    genuine_bands(shared, repeated)
    warm_endpoints(shared, repeated)
    square_controls()
    fixed_order_patterns()
