"""Check the rank-one marked trace on the nonzero R292 physical orbit."""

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
    fields = ["n", "b", "x", "tests", "slopes", "K", "intercepts", "heavy", "A", "retained"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    n, end, orbit, kernel = (data[key] for key in ("n", "b", "x", "K"))
    assert (n, end) == (90, 20) and data["retained"] == [(2, 1)]
    add, multiply, dot, check_zero = (base[k] for k in ("add", "mul", "dot", "zero"))
    column = kernel([ONE] + [ZERO]*(n-1))
    column_norm = dot(column, column)
    check_zero(column_norm-(ONE-ONE/n))

    def project(row):
        return add(row, column, -dot(row, column)/column_norm)

    tests = [project(test) for test in data["tests"]]
    adjoint = tests[end]
    trace = [dot(column, row) for row in orbit]
    activation = [(row[0]*row[0]+4).sqrt() for row in orbit]
    work = approx = bulk = error_square = coeff_square = ZERO
    for s in reversed(range(end)):
        readout = kernel(adjoint)
        check_zero(readout[0])
        backward = [x/2 for x in add(adjoint, multiply(data["slopes"][s], readout))]
        confined = project(backward)
        escape = add(backward, confined, -1)
        coefficient = dot(column, escape)/column_norm
        check_zero(dot(orbit[s], escape)-trace[s]*coefficient)
        mark_average = sum(data["A"][s], ZERO)/n
        check_zero(trace[s+1]-(trace[s]+activation[s])/2+mark_average)
        work += trace[s]*coefficient
        approx += activation[s]*coefficient
        bulk += dot(readout[1:], data["intercepts"][s][1:])/2
        error = trace[s]-activation[s]
        error_square += error*error
        coeff_square += coefficient*coefficient
        adjoint = add(tests[s], confined)

    original = sum((dot(t, x) for t, x in zip(data["tests"], orbit, strict=True)), ZERO)
    reduced = sum((dot(t, x) for t, x in zip(tests, orbit, strict=True)), ZERO)
    check_zero(original-data["heavy"])
    check_zero(reduced-work-bulk)
    difference = work-approx
    assert (difference*difference-error_square*coeff_square).upper() < TOL

    marked_loss = ZERO
    for s in range(end-1):
        step = add(orbit[s+1], orbit[s], -1)
        next_step = add(orbit[s+2], orbit[s+1], -1)
        secant = (orbit[s+1][0]+orbit[s][0])/(activation[s+1]+activation[s])
        loss = (1-secant*secant)*step[0]*step[0]/2
        assert (loss-dot(step, step)+dot(next_step, next_step)).upper() < TOL
        marked_loss += loss
    assert (marked_loss-column_norm).upper() < TOL

    for name, value in (("original bank", original), ("projected bank", reduced),
                        ("test projection change", original-reduced), ("true trace work", work),
                        ("activation approximation", approx), ("bulk work", bulk),
                        ("trace error cost", (error_square*coeff_square).sqrt()),
                        ("marked same-orbit loss", marked_loss)):
        print(name, value.str(12))


if __name__ == "__main__":
    replay()
