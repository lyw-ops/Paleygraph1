"""Replay actual and thresholded moving mark directions on the R292 fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def phi(x):
    return (x*x+4).sqrt()


def check_marked_steps(base, orbit):
    add, dot = base["add"], base["dot"]
    hyperbolic = [(row[0]/2).asinh() for row in orbit]
    steps = [add(next_row, row, -1) for row, next_row in zip(orbit[:-1], orbit[1:], strict=True)]
    for s, (step, next_step) in enumerate(zip(steps[:-1], steps[1:], strict=True)):
        diff = hyperbolic[s+1]-hyperbolic[s]
        assert (2*diff*diff-dot(step, step)+dot(next_step, next_step)).upper() < TOL


def replay(base, data, epsilon=None, threshold=None):
    n, end, cold, warm, kernel = (data[k] for k in ("n", "b", "x", "y", "K"))
    add, dot, mul, check_zero = (base[k] for k in ("add", "dot", "mul", "zero"))
    unit = [ONE]+[ZERO]*(n-1)
    p = add(unit, [ONE]*n, -ONE/n)
    q = kernel(unit)
    cold_end, warm_end = cold[end][0], warm[end][0]
    true = [row[0] for row in data["slopes"]]+[(cold_end+warm_end)/(phi(cold_end)+phi(warm_end))]
    direction = true
    if epsilon is not None:
        left = [val < -threshold for val in true]
        assert all(flag or val > -threshold for flag, val in zip(left, true, strict=True))
        crossings = sum(a != b for a, b in zip(left[:-1], left[1:], strict=True))
        assert crossings == 3
        direction = [val if flag else val.max(epsilon) for val, flag in zip(true, left, strict=True)]
        for val in direction:
            assert (epsilon-abs(val)).upper() < TOL
        changes = [b-a for a, b in zip(direction[:-1], direction[1:], strict=True)]
        variation = [b-a for a, b in zip(true[:-1], true[1:], strict=True)]
        bound = 2*dot(variation, variation)+18*epsilon*epsilon*crossings
        assert (dot(changes, changes)-bound).upper() < TOL

    nulls = [add(q, p, -slope) for slope in direction]
    norms = [dot(z, z) for z in nulls]

    def project(row, s):
        z = nulls[s]
        return add(row, z, -dot(row, z)/norms[s])

    tests = [project(test, s) for s, test in enumerate(data["tests"])]
    adjoint = tests[end]
    common = rotation = unrotated = propagated = bulk = trace_error = rewrite_error = ZERO
    for s in reversed(range(end)):
        readout = kernel(adjoint)
        back = [x/2 for x in add(adjoint, mul(data["slopes"][s], readout))]
        confined = project(back, s)
        escape = add(back, confined, -1)
        r = dot(nulls[s], escape)/norms[s]
        change = (direction[s+1]-direction[s])*dot(p, adjoint)/norms[s]
        chord = dot(nulls[s], mul(data["slopes"][s], readout))/norms[s]
        check_zero(2*r-change-chord)
        check_zero(readout[0]-direction[s+1]*dot(p, adjoint))

        alpha = data["intercepts"][s][0]/2
        chi = cold[s][0]
        trace = dot(nulls[s], cold[s])
        check_zero(trace-2*alpha-(dot(q, cold[s])-phi(chi))-(true[s]-direction[s])*chi)
        common += alpha*(2*r+readout[0])
        rotation += alpha*change
        unrotated += alpha*(chord+readout[0])
        trace_error += (trace-2*alpha)*r
        bulk += dot(readout[1:], data["intercepts"][s][1:])/2

        simpler = dot(add(q, kernel(mul(data["slopes"][s], q))), adjoint)/norms[s]
        deviation = norms[s]-1-direction[s]*true[s]
        extra = add([deviation*v for v in q], kernel(data["slopes"][s]), direction[s]/n)
        check_zero(chord+readout[0]-simpler-dot(extra, adjoint)/norms[s])
        propagated += alpha*simpler
        rewrite_error += alpha*dot(extra, adjoint)/norms[s]
        adjoint = add(tests[s], confined)

    score = sum((dot(t, x) for t, x in zip(tests, cold, strict=True)), ZERO)
    check_zero(score-common-trace_error-bulk)
    check_zero(common-rotation-unrotated)
    check_zero(unrotated-propagated-rewrite_error)
    print("actual mark direction" if epsilon is None else "thresholded mark direction")
    for label, value in (("projected window", score), ("common coefficient", common),
                         ("rotation", rotation), ("state error", trace_error),
                         ("bulk", bulk), ("propagated mark", propagated)):
        print(label, value.str(13))


if __name__ == "__main__":
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "x", "y", "tests", "K", "slopes", "intercepts", "retained"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    assert (data["n"], data["b"], data["retained"]) == (90, 20, [(2, 1)])
    check_marked_steps(base, data["x"])
    check_marked_steps(base, data["y"])
    replay(base, data)
    replay(base, data, epsilon=ONE/250, threshold=3*ONE/500)
