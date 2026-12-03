"""Replay warm quotient transport on the nonzero finite R292 window."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def class_mean(values, period):
    length = len(values) // period
    means = [sum(values[c::period], ZERO) / length for c in range(period)]
    return [means[i % period] for i in range(len(values))]


def replay():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "K", "y", "x", "bank", "orders", "tests", "heavy", "retained",
              "project", "s"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    n, end, kernel, warm, cold = (data[key] for key in ("n", "b", "K", "y", "x"))
    assert n == 90 and end == 20 and data["retained"] == [(2, 1)]
    T, period = 5, 2
    floor, G = ONE/(n*T), data["s"]["G"]
    dot, check_zero = base["dot"], base["zero"]

    def phi(value):
        return (value**2 + 4*floor).sqrt()

    tests = data["tests"]
    for test in tests:
        projected = data["project"](test, [order == period for order in data["orders"]])
        for x, y in zip(test, projected, strict=True):
            check_zero(x-y)
    quotient = [class_mean(row, period) for row in warm]
    mark = class_mean([ONE] + [ZERO]*(n-1), period)
    variation = sum((dot(test, test).sqrt() for test in tests), ZERO)
    score = sum((dot(test, row) for test, row in zip(tests, warm, strict=True)), ZERO)
    cold_shift = sum((dot(test, [a-b for a, b in zip(row, prev, strict=True)])
                      for test, row, prev in zip(tests, warm, cold, strict=True)), ZERO)
    adjoint = tests[end]
    loss = defect_work = direct = baseline = ZERO
    sign_work = high_floor = other_floor = local_correction = ZERO
    exceptional, mixed = 0, 0
    for s in reversed(range(end)):
        k = kernel(adjoint)
        state, row = quotient[s], warm[s]
        class_phi, physical_phi = [phi(x) for x in state], [phi(x) for x in row]
        averaged_phi = class_mean(physical_phi, period)
        slope = [x/p for x, p in zip(state, class_phi, strict=True)]
        floor_source = [4*floor/p for p in class_phi]
        smoothing = class_mean([p-abs(x) for p, x in zip(physical_phi, row, strict=True)], period)
        sign_source = [m-abs(x) for m, x in zip(class_mean(list(map(abs, row)), period),
                                               state, strict=True)]
        reciprocal = class_mean([ONE/p for p in physical_phi], period)
        high = [base["above"](p*h, G) for p, h in zip(class_phi, reciprocal, strict=True)]
        defect = [a-p for a, p in zip(averaged_phi, class_phi, strict=True)]
        marked = (row[0]**2+4).sqrt() - physical_phi[0]
        forcing = kernel([a+marked*m for a, m in zip(averaged_phi, mark, strict=True)])
        for i in range(n):
            assert defect[i].lower() > -TOL and sign_source[i].lower() > -TOL
            check_zero(floor_source[i]**2-4*floor*(1-slope[i]**2))
            check_zero(defect[i]-sign_source[i]-smoothing[i]+class_phi[i]-abs(state[i]))
            check_zero(quotient[s+1][i]-(state[i]+forcing[i])/2)

        loss += sum(((1-d*d)*v*v for d, v in zip(slope, k, strict=True)), ZERO)
        defect_work += dot(defect, k)/2
        direct += marked*k[0]/2
        baseline += dot(floor_source, k)/2
        sign_work += dot(sign_source, k)/2
        high_floor += dot([v if h else ZERO for h, v in zip(high, smoothing, strict=True)], k)/2
        other_floor += dot([v if not h else ZERO for h, v in zip(high, smoothing, strict=True)], k)/2
        local_correction += dot([r-p+abs(x) for r, p, x in zip(floor_source, class_phi, state,
                                                              strict=True)], k)/2
        mixed += sum(j > 0 for j in sign_source[:period])
        exceptional += sum(high[:period])
        adjoint = [t + (a+d*v)/2 for t, a, d, v in zip(tests[s], adjoint, slope, k, strict=True)]

    check_zero(score-data["heavy"]-cold_shift)
    assert (abs(cold_shift)-variation*(2*arb(end)/T).sqrt()).upper() < TOL
    assert (loss-2*variation**2).upper() < TOL
    check_zero(score-defect_work-baseline-direct)
    check_zero(score-sign_work-high_floor-other_floor-local_correction-direct)
    check_zero(baseline)
    check_zero(local_correction)
    assert (mixed, exceptional) == (38, 0)
    assert score > 0 and defect_work < 0 and sign_work < 0 and other_floor < 0
    for name, value in (("cold window", data["heavy"]), ("warm window", score),
                        ("warm convexity defect", defect_work), ("sign mixture", sign_work),
                        ("other smoothing", other_floor), ("direct warm mark", direct)):
        print(name, value.str(12))
    print("class-times", end*period, "mixed", mixed, "high ratio", exceptional)


if __name__ == "__main__":
    replay()
