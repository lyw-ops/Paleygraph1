"""Replay the sparse negative class geometry on the genuine p=181 orbit."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from math import gcd, lcm
from runpy import run_path

from flint import acb, arb, ctx


ZERO, ONE = arb(0), arb(1)
TOLERANCE = arb("1e-50")


def equal(left, right):
    error = left-right
    assert error.contains(0) and abs(error).upper() < TOLERANCE, error


def at_most(left, right):
    error = left-right
    assert error.upper() < TOLERANCE, error


def dot(first, second):
    return sum((u*v for u, v in zip(first, second, strict=True)), ZERO)


def project(row, mask):
    spectrum = acb.dft(row)
    values = acb.dft([value if keep else acb(0)
                      for value, keep in zip(spectrum, mask, strict=True)], inverse=True)
    for value in values:
        equal(value.imag, ZERO)
    return [value.real for value in values]


def endpoint(y, s, e, indices, floor, cutoff, probe):
    n = len(y[s])
    size = n//e
    scale = arb(size).sqrt()

    def class_coords(row):
        return [sum(row[c::e], ZERO)/scale for c in range(e)]

    phi = [(value*value+4*(ONE if i == 0 else floor)).sqrt()
           for i, value in enumerate(y[s])]
    a = class_coords([(p-v)/2 for p, v in zip(phi, y[s], strict=True)])
    c = class_coords([(p+v)/2 for p, v in zip(phi, y[s], strict=True)])
    z = class_coords(y[s])
    delta = class_coords([u-v for u, v in zip(y[s+1], y[s], strict=True)])
    mu = sum(a, ZERO)/arb(e).sqrt()
    equal(mu, sum(c, ZERO)/arb(e).sqrt())
    equal(dot(a, c), mu*mu+dot(z, delta)+dot(delta, delta))
    depths = [(-value).max(ZERO) for value in z]
    for A, C, Z, depth in zip(a, c, z, depths, strict=True):
        equal(C-A, Z)
        equal(A-depth, A.min(C))
    diff = [u-v for u, v in zip(a, depths, strict=True)]
    at_most(dot(diff, diff), dot(a, c))
    support = [i for i, value in enumerate(depths) if value > cutoff]
    assert support and len(support) < e
    keep = [value if i in support else ZERO for i, value in enumerate(depths)]
    tail = [p-q for p, q in zip(depths, keep, strict=True)]
    at_most(dot(tail, tail), cutoff*sum(depths, ZERO))
    negative = [sign == -1 for sign in indices]
    positive = [sign == 1 for sign in indices]
    for A, d in zip(project(a, positive), project(delta, positive), strict=True):
        equal(A, d)
    for C, d in zip(project(c, negative), project(delta, negative), strict=True):
        equal(C, -d)
    complement = [not sign for sign in negative]
    defect = project(keep, complement)
    gram = [project([ONE if i == j else ZERO for i in range(e)], complement)
            for j in support]
    quadratic = sum((keep[j]*dot(keep, column)
                     for j, column in zip(support, gram, strict=True)), ZERO)
    equal(quadratic, dot(defect, defect))
    gap = min((column[j]-sum(((-column[i]).max(ZERO) for i in support if i != j), ZERO)).lower()
              for j, column in zip(support, gram, strict=True))
    at_most(gap*dot(keep, keep), quadratic)

    a_pair, depth_pair, kept_pair = (dot(probe, row) for row in (a, depths, keep))
    equal(a_pair-kept_pair, dot(probe, diff)+dot(probe, tail))
    print(f"order={e} clock={s}, retained classes={support}",
          "depth energy", dot(keep, keep).str(12),
          "complement defect", quadratic.str(12), "positive-cone gap", gap.str(12))
    return (a_pair, depth_pair, kept_pair), support, sum(keep, ZERO)


def overlap(y, s, lists, depth_norm, floor):
    n = len(y[s])
    F = [((v*v+4*(ONE if i == 0 else floor)).sqrt()-v)/2
         for i, v in enumerate(y[s])]
    classes = [set(range(c, n, e)) for e, c in lists]
    overlap_mass = ZERO
    for ((e, c), first), ((other_e, other_c), second) in combinations(zip(lists, classes), 2):
        intersection = first & second
        expected = n//lcm(e, other_e) if (c-other_c) % gcd(e, other_e) == 0 else 0
        assert len(intersection) == expected
        overlap_mass += sum((F[i] for i in sorted(intersection)), ZERO)
    counted_mass = sum((sum((F[i] for i in sorted(C)), ZERO) for C in classes), ZERO)
    at_most(counted_mass, sum(F, ZERO)+overlap_mass)
    scale = (arb(max(e for e, _ in lists))/n).sqrt()
    at_most(depth_norm, scale*counted_mass)
    print(f"clock={s} cross-order overlap mass / sqrt(n)",
          (overlap_mass/arb(n).sqrt()).str(12))


def main():
    ctx.prec = 1024
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, y, tests = (fixture[key] for key in ("n", "a", "m", "y", "ts"))
    symbol = fixture["f"]["s"]["symbol"]
    floor = ONE/(5*n)
    lists, first_norm = [[], []], [ZERO, ZERO]
    for e in (2, 9):
        signs = [symbol[u*n//e] for u in range(e)]
        if e == 2:
            scale = arb(n//e).sqrt()
            probe = [-scale*sum((row[c] for row in tests[m:]), ZERO) for c in range(e)]
        else:
            probe = project([ONE, *([ZERO]*(e-1))],
                            [sign == -1 and gcd(u, e) == 1 for u, sign in enumerate(signs)])
        results = [endpoint(y, s, e, signs, floor, ONE/256, probe) for s in (a-1, m-1)]
        for r, (_, support, mass) in enumerate(results):
            lists[r].extend((e, c) for c in support)
            first_norm[r] += mass
        early, late = [result[0] for result in results]
        print("signed activation / negative depth / retained depth differences",
              *((v-u).str(12) for u, v in zip(early, late, strict=True)))
    for s, classes, mass in zip((a-1, m-1), lists, first_norm, strict=True):
        overlap(y, s, classes, mass, floor)


if __name__ == "__main__":
    main()
