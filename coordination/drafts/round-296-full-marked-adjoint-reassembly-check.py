"""Check the bank and marked-order reassembly on the p=181 physical fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "m", "x", "K", "A", "project", "orders", "sym", "full_D",
              "xi", "mark_test", "F", "slopes", "intercepts", "U", "residual", "physical_mark", "s")
    with redirect_stdout(StringIO()):
        case = observe(base["run"], fields)
    add, dot, mul, equal = (base[key] for key in ("add", "dot", "mul", "zero"))
    n, a, b, m, x, K, A, project = (case[key] for key in ("n", "a", "b", "m", "x", "K", "A", "project"))
    F, U, D = (case[key] for key in ("F", "U", "full_D"))
    assert (n, a, b, m) == (90, 2, 20, 18)
    order_two = [e == 2 and s == -1 for e, s in zip(case["orders"], case["sym"], strict=True)]
    all_negative = [s == -1 for s in case["sym"]]
    added = project(D, order_two)
    full = project(D, all_negative)
    for u, v, w in zip(full, case["xi"], added, strict=True):
        equal(u-v-w)

    # Keep the original endpoint cap. Its finite shortage vanishes on this fixture.
    state = case["s"]
    price = dot(state["v"], [state["theta"]+beta for beta in state["beta"]])
    equal(dot(case["mark_test"][b], F[b])+price)
    left, right = a-2, b-2
    tests = list(case["mark_test"])
    tests[left] = add(tests[left], added)
    tests[right] = add(tests[right], added, -one)
    full_mark = sum((dot(test, response) for test, response in zip(tests, F, strict=True)), zero)
    added_response = dot(added, add(F[left], F[right], -one))
    equal(full_mark-case["physical_mark"]-added_response)

    mu = tests[b]
    work = zero
    for s in reversed(range(b)):
        probe = K(mu)
        if s < m:
            work += case["intercepts"][s][0]*probe[0]/2
        propagated = [v/2 for v in add(mu, mul(case["slopes"][s], probe))]
        mu = add(tests[s], propagated)
    equal(full_mark-work)

    projected_U = project(U, order_two)
    raw_bank = dot(D, projected_U)
    compressed_bank = dot(case["residual"](D), projected_U)
    spatial = dot(add(case["residual"](D), full, -one), projected_U)
    equal(compressed_bank-raw_bank-spatial)

    C_difference = add(add(A[b], x[b]), add(A[a], x[a]), -one)
    cold_lags = add(add(x[a], x[left], -one), add(x[b], x[right], -one), -one)
    response_errors = add(add(x[left], F[left], -one), add(x[right], F[right], -one), -one)
    restoration = dot(added, add(add(C_difference, cold_lags), response_errors))
    equal(raw_bank-added_response-restoration)
    equal(case["physical_mark"]+compressed_bank-full_mark-restoration-spatial)
    assert not raw_bank.contains(0) and not added_response.contains(0)
    for label, value in (("original marked score", case["physical_mark"]),
                         ("full marked score", full_mark), ("raw order-two pairing", raw_bank),
                         ("added lag response", added_response), ("cold and marked restorations", restoration),
                         ("spatial correction", spatial)):
        print(label, value.str(16))


if __name__ == "__main__":
    main()
