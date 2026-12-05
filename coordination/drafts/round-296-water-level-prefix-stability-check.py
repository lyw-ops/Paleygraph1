"""Check the projection and the strict-height discontinuity under prefix changes."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ZERO, TOL = arb(0), arb("1e-50")


def norm_sq(row):
    return sum((x*x for x in row), ZERO)


def equal(left, right):
    difference = left-right
    assert difference.contains(0) and abs(difference).upper() < TOL, difference


def clip(excess, budget):
    ordered = sorted(excess, key=lambda value: value.mid(), reverse=True)
    prefix, level = ZERO, ZERO
    for size, value in enumerate(ordered, 1):
        prefix += value
        level = level.max((prefix-budget)/size)
    return level, [(x-level).max(ZERO) for x in excess]


def physical_check():
    ctx.prec = 1024
    r279 = run_path("research/paley-279-signed-retention-rate-gap-check.py")
    with redirect_stdout(StringIO()):
        state = r279["setup"]()(dict(p=389, T=6, eta="1/200"))
    n, T, a, b, K = (state[key] for key in ("n", "T", "a", "b", "K"))
    negative = [
        [((row[0]**2+4).sqrt()-row[0])/2]+[(-value).max(ZERO) for value in row[1:]]
        for row in state["x"]
    ]
    p, earlier, terminal = negative[a], negative[a-1], negative[b]
    u0, u2 = state["u0"], state["u2"]
    u1 = [height-lo-hi for height, lo, hi in zip(terminal, u0, u2, strict=True)]
    budget = state["theta"]*arb(n).sqrt()/(4*state["flat"])
    cutoff = arb(1)/(4**3*T)

    def calc(prefix):
        excess = [x-u for x, u in zip(prefix, u1, strict=True)]
        level, B = clip(excess, budget)
        F = [v-x for v, x in zip(B, excess, strict=True)]
        assert level > ZERO
        equal(sum(B, ZERO), budget)
        assert (level-norm_sq(x.max(ZERO) for x in excess)/(4*budget)).upper() < TOL
        m = [-f/x if abs(f) > cutoff else ZERO for f, x in zip(F, excess, strict=True)]
        low = [f if abs(f) <= cutoff else ZERO for f in F]
        source = [c*(u-v) for c, u, v in zip(m, terminal, prefix, strict=True)]
        return level, B, F, low, m, source

    old, new = calc(p), calc(earlier)
    equal(old[0], state["level"])
    for f, old_f in zip(old[2], state["F"], strict=True):
        equal(f, old_f)
    left, right = sorted((old, new), key=lambda values: values[0].mid())
    prefix_norm = norm_sq(x-y for x, y in zip(p, earlier, strict=True))
    level_gap = right[0]-left[0]
    support = sum(value > ZERO for value in right[1])
    assert support > 0
    assert (support*level_gap**2-prefix_norm).upper() < TOL
    assert (budget**2-support*norm_sq(right[1])).upper() < TOL

    dB = [u-v for u, v in zip(new[1], old[1], strict=True)]
    dF = [u-v for u, v in zip(new[2], old[2], strict=True)]
    assert (norm_sq(dB)+norm_sq(dF)-prefix_norm).upper() < TOL
    assert (norm_sq(K(dB))-norm_sq(dB)).upper() < TOL
    for i in range(n):
        equal(new[5][i]-old[5][i], dF[i]-(new[3][i]-old[3][i])
              +(new[4][i]-old[4][i])*(u0[i]+u2[i]))
    print("p=389 physical clocks", a, a-1, "water levels", old[0].str(13), new[0].str(13),
          "prefix squared change", prefix_norm.str(11), "retained clip support", support)


def rational_check():
    m, M = 128, 4
    q = Fraction(1, M**3*m*m)
    level = Fraction(1, 4*m)
    same_prefix = Fraction(1, m)+level
    deep = Fraction(2, m)
    count = m**3
    budget = m*m

    def g(level_candidate, deep_prefix):
        return count*(max(same_prefix-level_candidate, 0)+max(deep_prefix-level_candidate, 0))

    def sender(prefix):
        height = min(prefix, level)
        return (deep-prefix)*height/prefix if height > q else Fraction(0)

    assert 2*q < level
    for prefix in (q, 2*q):
        assert g(level, prefix) == budget
        assert g(level-q, prefix) > budget
    prefix_sq = count*q*q
    source_sq = count*(sender(2*q)-sender(q))**2
    assert prefix_sq == Fraction(1, M**6*m)
    assert source_sq/m == (2-Fraction(2, M**3*m))**2
    assert source_sq/prefix_sq == (2*M**3*m-2)**2
    print("rational deep cutoff squared prefix and sender changes", prefix_sq, source_sq)


if __name__ == "__main__":
    physical_check()
    rational_check()
