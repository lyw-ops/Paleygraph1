"""Check two-clock price allocation and dual signs on a genuine physical fixture."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def rational_model():
    # The earlier clock can read only the first two time sources.
    marked = (4, -1, -1)
    responses = ((3, -2, 0), (3, 0, -2))
    for response in responses:
        assert sum(response) == 1 and response[0] <= marked[0]
        assert any(a == -1 and b == 0 for a, b in zip(marked, response, strict=True))
        assert sum(max(0, a-b) for a, b in zip(marked, response, strict=True)) == 2
    adjusted = [a-Fraction(b+c, 2) for a, b, c in zip(marked, *responses, strict=True)]
    # Either clock leaves a negative term of magnitude one, and the mix leaves neither.
    assert adjusted == [1, 0, 0] and sum(marked)-1 == 1
    print("exact rational model: either clock alone gives upper bound 2, half at each gives 1")


def physical():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "a", "b", "m", "x", "K", "project", "orders", "sym", "full_D", "mark_test",
             "F", "slopes", "intercepts", "s")
    with redirect_stdout(StringIO()):
        case = observe(base["run"], names)
    add, dot, mul, equal = (base[key] for key in ("add", "dot", "mul", "zero"))
    n, a, b, m, K, F, state = (case[key] for key in ("n", "a", "b", "m", "K", "F", "s"))
    clocks = (m-1, m)
    assert (n, a, b, m) == (90, 2, 20, 18)
    support = state["S"]
    caps = {i: state["theta"]+state["beta"][i] for i in support}
    v = state["v"]
    price = sum((v[i]*caps[i] for i in support), zero)

    def trace(tests):
        mu = tests[b]
        result = [zero]*m
        for s in reversed(range(b)):
            probe = K(mu)
            if s < m:
                result[s] = case["intercepts"][s][0]*probe[0]/2
            mu = add(tests[s], [z/2 for z in add(mu, mul(case["slopes"][s], probe))])
        return result

    order_two = [e == 2 and s == -1 for e, s in zip(case["orders"], case["sym"], strict=True)]
    added = case["project"](case["full_D"], order_two)
    bare = list(case["mark_test"])
    equal(dot(bare[b], F[b])+price)
    bare[b] = [zero]*n  # the finite fixture has no deep endpoint term at b
    bare[a-2] = add(bare[a-2], added)
    bare[b-2] = add(bare[b-2], added, -one)
    work = trace(bare)
    signed = sum(work, zero)-price
    equal(signed-(sum((dot(test, response) for test, response in zip(bare, F, strict=True)), zero)-price))

    responses, depth = {}, {}
    for e in clocks:
        for i in support:
            test = [[zero]*n for _ in range(b+1)]
            test[e][i] = -one
            responses[e, i] = trace(test)
            depth[e, i] = -F[e][i]
            assert depth[e, i] > caps[i]
            equal(sum(responses[e, i], zero)-depth[e, i])
    selector = [one if s % 3 else zero for s in range(m)]
    for i in support:
        omitted = {e: -dot([one-x for x in selector], responses[e, i]) for e in clocks}
        ratios = {e: omitted[e]/depth[e, i] for e in clocks}
        best = max(clocks, key=lambda e: ratios[e].lower())
        multiplier = ratios[best].max(zero)
        dual = v[i]*(multiplier*caps[i]+max([zero]+[
            omitted[e]-multiplier*depth[e, i] for e in clocks
        ], key=lambda value: value.lower()))
        primal = v[i]*caps[i]*multiplier
        equal(primal-dual)
        r = -case["x"][b][i]
        change = abs(F[clocks[0]][i]+r).max(abs(F[clocks[1]][i]+r))
        largest = omitted[clocks[0]].max(omitted[clocks[1]]).max(zero)
        error = abs(primal-v[i]*caps[i]*largest/r)
        assert (error-change*largest/state["H"]).upper() < arb("1e-50")

    for p in (zero, one/2, one):
        tests = list(bare)
        adjusted = list(work)
        matched = zero
        for e, share in zip(clocks, (p, one-p), strict=True):
            h = [zero]*n
            for i in support:
                h[i] = share*v[i]*caps[i]/depth[e, i]
                matched += h[i]*depth[e, i]
                adjusted = add(adjusted, responses[e, i], -h[i])
            tests[e] = add(tests[e], h)
        equal(price-matched)
        for u, w in zip(adjusted, trace(tests), strict=True):
            equal(u-w)
        equal(sum(adjusted, zero)-signed)
        upper = sum((value.max(zero) for value in adjusted), zero)
        print("share on first clock", p.str(4), "signed", signed.str(15), "positive-part upper", upper.str(15))


if __name__ == "__main__":
    rational_model()
    physical()
