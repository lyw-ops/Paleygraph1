"""Replay the full adjoint block norms and signed pulse truncation at p=181."""

from contextlib import redirect_stdout
from functools import cmp_to_key
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    gram_main = run_path("coordination/drafts/round-296-warm-bank-time-averaged-sign-gram-check.py")["main"]
    with redirect_stdout(StringIO()):
        observed = observe(gram_main, ("fixture", "grid", "probes"))
    fixture, grid, probes = (observed[key] for key in ("fixture", "grid", "probes"))
    n, m, y, support, a = (fixture[key] for key in ("n", "m", "y", "support", "a"))
    assert (n, m, fixture["sgn"]) == (90, 18, -1)
    support = set(support)

    def equal(lhs, rhs):
        residual = lhs-rhs
        assert residual.contains(0) and abs(residual) < tolerance, residual

    def dot(left, right):
        return sum((x*y for x, y in zip(left, right, strict=True)), zero)

    def norm(values):
        return dot(values, values).nonnegative_part().sqrt()

    def multiply(left, right):
        return tuple(tuple(dot(row, col) for col in zip(*right, strict=True)) for row in left)

    def spectral_square(matrix):
        first, second = tuple(zip(*matrix, strict=True))
        aa, bb, ab = dot(first, first), dot(second, second), dot(first, second)
        difference = aa-bb
        return (aa+bb+(difference*difference+4*ab*ab).nonnegative_part().sqrt())/2

    identity = ((one, zero), (zero, one))
    steps = [((one/2-d/4, d/4), (e/4, one/2-e/4)) for d, e in grid]
    gaps = [one/2+(d+e)/4 for d, e in grid]
    for width in (1, 2, 4, 8):
        max_norm = zero
        for left in range(m-width+1):
            product = identity
            for step in steps[left:left+width]:
                product = multiply(product, step)
            g = sum(gaps[left:left+width], zero)/width
            square = spectral_square(product)
            assert square < 1-g/(6*width)
            max_norm = max_norm.max(square.nonnegative_part().sqrt())
        print("block length", width, "verified intervals", m-width+1,
              "largest full operator norm", max_norm.str(14))

    tests = fixture["ts"][:m]+[[sum(column, zero) for column in zip(*fixture["ts"][m:], strict=True)]]
    # On p=181 the enlarged bank injects only the parity contrast.
    tests = [tuple(row[:2]) for row in tests]
    whole = [[zero, zero] for _ in range(m)]
    pulses = {}
    for j, injection in enumerate(tests):
        future = injection
        for s in reversed(range(j)):
            contrast = (future[1]-future[0])/2
            q = (contrast, -contrast)
            pulses[s, j] = q
            whole[s][0] += q[0]
            whole[s][1] += q[1]
            future = tuple(dot(row, future) for row in steps[s])
    for expected, actual in zip(probes, whole, strict=True):
        for x, y_value in zip(expected, actual, strict=True):
            equal(x, y_value)

    def persistent(s, c):
        def compare(i, j):
            left, right = abs(y[s][i]), abs(y[s][j])
            if left > right:
                return -1
            if left < right:
                return 1
            assert i == j or (i+j)%n == 0
            return (i > j)-(i < j)

        masses = []
        for sign in (1, -1):
            sites = [i for i in range(c, n, 2)
                     if sign*y[s][i] > 0 and not (sign == 1 and s > a and i in support)]
            sites.sort(key=cmp_to_key(compare))
            recent = [i for i in sites if sign*y[s-1][i] <= 0]
            if recent:
                sites.remove(recent[0])
            masses.append(sum((sign*y[s][i] for i in sites[1:] if i not in recent), zero))
        return masses[0].min(masses[1])

    sources = {
        "trimmed": [[zero, zero] if s < 2 else row[1] for s, row in enumerate(fixture["mass"])],
        "persistent": [[zero, zero] if s < 2 else [persistent(s, c) for c in (0, 1)] for s in range(m)],
    }
    for tail, full in zip(sources["persistent"], sources["trimmed"], strict=True):
        assert all((p-u).upper() < tolerance for p, u in zip(tail, full, strict=True))
    for width, cutoff in ((1, one/10), (3, 3*one/100)):
        blocks = [(l, min(l+width, m)) for l in range(0, m, width)]
        keep, discard = {}, {}
        for (s, j), q in pulses.items():
            cumulative_gap = sum((sum(gaps[l:r], zero)/(12*(r-l)**2)
                                  for l, r in blocks if s+1 <= l and r <= j), zero)
            assert (norm(q)-(-cumulative_gap).exp()*norm(tests[j])).upper() < tolerance
            assert cumulative_gap < cutoff or cumulative_gap >= cutoff
            destination = keep if cumulative_gap < cutoff else discard
            destination[s, j] = q
        assert any(norm(q) > zero for q in discard.values())
        print("partition width", width, "nonzero certified discarded pulses",
              sum(norm(q) > zero for q in discard.values()))
        for label, source in sources.items():
            before = sum((dot(q, mass) for q, mass in zip(probes, source, strict=True)), zero)
            after = sum((dot(q, source[s]) for (s, _), q in keep.items()), zero)
            removed = sum((dot(q, source[s]) for (s, _), q in discard.items()), zero)
            equal(before-after, removed)
            bound = (-cutoff).exp()*sum((norm(tests[j])*norm(source[s]) for s, j in discard), zero)
            assert (abs(removed)-bound).upper() < tolerance
            print(label, "full", before.str(15), "removed signed response", removed.str(15))


if __name__ == "__main__":
    main()
