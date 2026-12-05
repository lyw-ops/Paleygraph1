"""Check the signed quotient Gram on the genuine p=181 warm trajectory."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    y, n, m, eig = (fixture[key] for key in ("y", "n", "m", "sgn"))
    floor = one/(5*n)

    def equal(lhs, rhs):
        error = lhs-rhs
        assert error.contains(0) and abs(error) < tolerance, error

    def slopes(e):
        grid = [[zero]*e]
        for row in y[1:m]:
            new = []
            for c in range(e):
                values = row[c::e]
                mean = sum(values, zero)/(n//e)
                bump = sum(((u*u+4*floor).sqrt()-abs(u) for u in values), zero)/(n//e)
                target = abs(mean)+bump-2*floor.sqrt()
                new.append(mean*target/(mean*mean).max(target*target))
            grid.append(new)
        return grid

    def check_identity(ds, plus, minus):
        for d, a, b in zip(ds, plus, minus, strict=True):
            q, kq = a+b, a-b
            error = kq-d*q
            equal(error*error+(1-d*d)*q*q, 2*((1-d)*a*a+(1+d)*b*b))

    # The p=181 order-six grid has both signs. The cosine entries are rational.
    assert [fixture["f"]["s"]["symbol"][u*n//6] for u in range(6)] == [0, 1, -1, -1, -1, 1]
    cos_numerators = [2, 1, -1, -2, -1, 1]
    vector = [3, 1, 4, 1, 5, 9]
    plus = [sum((one*cos_numerators[(c-d)%6]*v/6 for d, v in enumerate(vector)), zero)
            for c in range(6)]
    mean = one*sum(vector)/6
    minus = [v-mean-p for v, p in zip(vector, plus, strict=True)]
    assert any(not a.contains(0) for a in plus) and any(not b.contains(0) for b in minus)
    for ds in slopes(6):
        check_identity(ds, plus, minus)
    print(f"genuine order-six symbol and warm slopes, {6*m} two-sector class identities")

    # Order two is the only injecting sector in this enlarged bank.
    assert eig == -1
    grid = slopes(2)
    probes = [(eig*r/n, -eig*r/n) for r in fixture["response"]]
    for ds, probe in zip(grid, probes, strict=True):
        check_identity(ds, (zero, zero), probe)
    disallowed = []
    for ds in grid:
        assert all(d > 0 or d <= 0 for d in ds)
        disallowed.append([d >= 0 for d in ds])
        assert all(d < 0 or d >= 0 for d in ds)

    for radius in (1, 4, 8):
        removed = 0
        weighted_gram = zero
        for s, probe in enumerate(probes):
            times = range(max(0, s-radius), min(m, s+radius+1))
            fraction = Fraction(sum(sum(disallowed[t]) for t in times), 2*len(times))
            compat = [Fraction(sum(not disallowed[t][c] for t in times), len(times)) for c in (0, 1)]
            class_count = sum(value > Fraction(1, 2) for value in compat)
            assert fraction >= Fraction(1, 2)*(1-Fraction(class_count, 2))
            norm = n*probe[0]*probe[0]
            gram = sum((probe[c]*probe[c] for t in times for c in (0, 1) if disallowed[t][c]), zero)
            gram *= (n//2)*one/len(times)
            equal(gram, norm*fraction.numerator/fraction.denominator)
            weighted_gram += gram
            removed += fraction > Fraction(1, 4)
        print(f"enlarged parity bank radius {radius}: {removed}/{m} times above Gram cutoff 1/4, "
              f"weighted Gram {weighted_gram.str(15)}")

    # Constant unit slopes, negative parity only. There is no temporal variation.
    fixed = [-1, 1]
    assert Fraction(sum(d >= 0 for d in fixed), 2) == Fraction(1, 2)
    print("fixed unit-slope parity model: Gram eigenvalue 1/2")


if __name__ == "__main__":
    main()
