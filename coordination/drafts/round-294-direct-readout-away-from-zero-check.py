"""Replay the direct-readout identity and summation by parts on the R292 orbit."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)


def replay():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "x", "y", "K", "tests", "slopes", "intercepts", "physical_mark"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    n, end, kernel = (data[k] for k in ("n", "b", "K"))
    add, dot, multiply, check_zero = (base[k] for k in ("add", "dot", "mul", "zero"))
    unit = [ONE]+[ZERO]*(n-1)
    p0, q = add(unit, [ONE]*n, -ONE/n), kernel(unit)
    q_norm = dot(q, q)
    correlation = dot(p0, q)/q_norm
    p = add(p0, q, -correlation)
    p_norm = dot(p, p)
    check_zero(dot(p, q))
    x, y = data["x"][end][0], data["y"][end][0]
    slopes = [row[0] for row in data["slopes"]]+[(x+y)/((x*x+4).sqrt()+(y*y+4).sqrt())]
    nulls = [add(q, p, -d) for d in slopes]
    norms = [dot(z, z) for z in nulls]

    def project(row, s):
        return add(row, nulls[s], -dot(row, nulls[s])/norms[s])

    tests = [project(test, s) for s, test in enumerate(data["tests"])]
    adjoint = tests[end]
    readings = [ZERO]*(end+1)
    readings[end] = dot(q, adjoint)
    weights = [ZERO]*end
    away = direct = near = telescope = rotation = test_work = flat = ZERO
    eta = ONE/500
    active = 0
    for s in reversed(range(end)):
        readout = kernel(adjoint)
        backward = [x/2 for x in add(adjoint, multiply(data["slopes"][s], readout))]
        next_reading = readings[s+1]
        r = dot(nulls[s], backward)/norms[s]
        variation = (slopes[s+1]-slopes[s])*dot(p, adjoint)
        error = (norms[s]-1-slopes[s]*slopes[s])*next_reading
        error += slopes[s]/n*dot(kernel(data["slopes"][s]), adjoint)
        error += correlation*slopes[s]*dot(kernel(multiply(data["slopes"][s], q)), adjoint)
        adjoint = add(tests[s], project(backward, s))
        readings[s] = dot(q, adjoint)
        injected = dot(q, tests[s])
        gap = norms[s]-q_norm
        check_zero(gap-slopes[s]*slopes[s]*p_norm)
        term = 2*r+next_reading
        direct_term = (2-q_norm)*next_reading
        time_difference = 2*(readings[s]-next_reading)
        check_zero(gap*term-direct_term-time_difference+2*injected-variation-error)

        alpha = data["intercepts"][s][0]/2
        cut = ((abs(slopes[s])-eta)/eta).max(ZERO).min(ONE)
        near += alpha*(1-cut)*term
        if cut > 0:
            assert gap > 0
            active += 1
            weights[s] = alpha*cut/gap
            away += alpha*cut*term
            direct += weights[s]*direct_term
            telescope += weights[s]*time_difference
            rotation += weights[s]*variation
            test_work -= 2*weights[s]*injected
            flat += weights[s]*error
        else:
            check_zero(cut)

    check_zero(away-direct-telescope-rotation-test_work-flat)
    boundary = weights[0]*readings[0]-weights[-1]*readings[-1]
    interior = sum(((weights[s]-weights[s-1])*readings[s] for s in range(1, end)), ZERO)
    check_zero(telescope-2*(boundary+interior))
    assert active == 14
    print("active times", active)
    for name, value in (("away work", away), ("direct readout", direct), ("near-zero work", near),
                        ("summation by parts", telescope), ("rotation", rotation),
                        ("test term", test_work), ("flatness term", flat)):
        print(name, value.str(13))


if __name__ == "__main__":
    replay()
