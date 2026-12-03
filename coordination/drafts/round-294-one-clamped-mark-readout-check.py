"""Replay the unified clamped-mark readout on the R292 physical fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def replay():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "m", "F", "x", "s", "tests", "mark_test", "slopes", "cap",
              "physical_mark", "K", "intercepts", "retained"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    n, end, stop, kernel, marked, cold = (data[key] for key in ("n", "b", "m", "K", "F", "x"))
    assert (n, end, stop, data["retained"]) == (90, 20, 18, [(2, 1)])
    add, multiply, dot, check_zero = (base[k] for k in ("add", "mul", "dot", "zero"))

    def ledger(tests, states):
        return sum((dot(f, x) for f, x in zip(tests, states, strict=True)), ZERO)

    bare = list(data["mark_test"])
    bare[-1] = add(bare[-1], data["cap"], -1)
    at_stop = bare[end]
    for s in reversed(range(stop, end)):
        backward = [x/2 for x in add(at_stop, multiply(data["slopes"][s], kernel(at_stop)))]
        at_stop = add(bare[s], backward)
    mark_tests = bare[:stop]+[at_stop]
    bank_tests = data["tests"][:stop]+[[sum(col, ZERO) for col in zip(*data["tests"][stop:])]]
    common_tests = [add(a, b) for a, b in zip(mark_tests, bank_tests, strict=True)]
    state = data["s"]
    price = dot(state["v"], [state["theta"]+v for v in state["beta"]])
    check_zero(ledger(mark_tests, marked[:stop+1])-price-data["physical_mark"])

    p = add([ONE]+[ZERO]*(n-1), [ONE]*n, -ONE/n)
    p_norm = dot(p, p)

    def project(row):
        mean = sum(row, ZERO)/n
        return add([x-mean for x in row], p, -dot(p, row)/p_norm)

    tests = [project(row) for row in common_tests]
    adjoint = tests[stop]
    mark_work = bulk = correction = observation = ZERO
    for s in reversed(range(stop)):
        k = kernel(adjoint)
        slope, intercept = data["slopes"][s], data["intercepts"][s]
        backward = [x/2 for x in add(adjoint, multiply(slope, k))]
        zero_mark_backward = [x/2 for x in add(adjoint, multiply([ZERO]+slope[1:], k))]
        step = project(backward)
        for a, b in zip(step, project(zero_mark_backward), strict=True):
            check_zero(a-b)
        assert (k[0]*k[0]/2-dot(adjoint, adjoint)+dot(step, step)).upper() < TOL

        error = cold[s][0]*(slope[0]*k[0]/n-dot(slope, k)/n)/(2*p_norm)
        g = (cold[s][0]*cold[s][0]+4).sqrt()
        transfer = dot(cold[s], add(backward, step, -1))
        check_zero(transfer+intercept[0]*k[0]/2-g*k[0]/2-error)
        mark_work += g*k[0]/2
        bulk += dot(k[1:], intercept[1:])/2
        correction += error
        observation += k[0]*k[0]
        adjoint = add(tests[s], step)

    original = ledger(common_tests, cold[:stop+1])
    projected = ledger(tests, cold[:stop+1])
    removed = sum((x[0]*dot(p, f)/p_norm for f, x in zip(common_tests, cold[:stop+1], strict=True)), ZERO)
    check_zero(original-projected-removed)
    check_zero(projected-mark_work-bulk-correction)
    for name, value in (("threshold and warm price", price), ("original combined endpoint", original),
                        ("projected endpoint", projected), ("marked work", mark_work),
                        ("bulk work", bulk), ("mean correction", correction),
                        ("unweighted mark observation square", observation)):
        print(name, value.str(13))


if __name__ == "__main__":
    replay()
