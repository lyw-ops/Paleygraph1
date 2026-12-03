"""Replay the affine moment ledger on the actual enlarged R292 control."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO = arb(0)
TOL = arb("1e-50")


def mean(rows):
    return [sum(cells, ZERO)/len(rows) for cells in zip(*rows, strict=True)]


def fit(rows, add):
    count = len(rows)
    times = [arb(2*j-count+1)/2 for j in range(count)]
    center = mean(rows)
    if count == 1:
        return [center], times
    scale = sum((t*t for t in times), ZERO)
    slope = [sum((t*v for t, v in zip(times, col, strict=True)), ZERO)/scale
             for col in zip(*rows, strict=True)]
    return [add(center, slope, t) for t in times], times


def replay():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["b", "x", "tests", "slopes", "keep", "K", "flux", "retained"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    end, orbit, kernel = (data[k] for k in ("b", "x", "K"))
    add, mul, dot, check_zero = (base[k] for k in ("add", "mul", "dot", "zero"))
    assert end == 20 and data["retained"] == [(2, 1)]
    adjoint = data["tests"][end]
    high = [None]*end
    for s in reversed(range(end)):
        backward = [x/2 for x in add(adjoint, mul(data["slopes"][s], kernel(adjoint)))]
        confined = data["keep"](backward)
        high[s] = add(backward, confined, -1)
        check_zero(dot(orbit[s], high[s])-data["flux"][s])
        adjoint = add(data["tests"][s], confined)

    def squared(rows):
        return sum((dot(row, row) for row in rows), ZERO)

    def work(left, right):
        return sum((dot(a, b) for a, b in zip(left, right, strict=True)), ZERO)

    full = fitted = error_square = high_square = ZERO
    # Illustrative blocks on this short orbit, retaining both endpoint cuts.
    cuts = [0, 2, 6, 10, 14, 18, end]
    for lo, hi in zip(cuts[:-1], cuts[1:], strict=True):
        states, fields = orbit[lo:hi], high[lo:hi]
        state_fit, times = fit(states, add)
        high_fit, _ = fit(fields, add)
        errors = [add(a, b, -1) for a, b in zip(states, state_fit, strict=True)]
        for col in zip(*errors, strict=True):
            check_zero(sum(col, ZERO))
            check_zero(sum((t*e for t, e in zip(times, col, strict=True)), ZERO))
        check_zero(work(state_fit, fields)-work(states, high_fit))
        full += work(states, fields)
        fitted += work(states, high_fit)
        block_error = squared(errors)
        error_square += block_error
        high_square += squared(fields)
        increments = [add(orbit[s+1], orbit[s], -1) for s in range(lo, hi-1)]
        velocity = mean(increments)
        dispersion = squared([add(d, velocity, -1) for d in increments])
        assert (block_error-(hi-lo)**2*dispersion).upper() < TOL

    check_zero(full-sum(data["flux"], ZERO))
    discarded = full-fitted
    assert (discarded*discarded-error_square*high_square).upper() < TOL
    assert abs(discarded).lower() > TOL
    for name, value in (("full transfer", full), ("affine moments", fitted),
                        ("discarded signed transfer", discarded), ("state error square", error_square),
                        ("product bound", (error_square*high_square).sqrt())):
        print(name, value.str(12))


if __name__ == "__main__":
    replay()
