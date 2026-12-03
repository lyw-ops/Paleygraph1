"""Replay centered warm quotient slopes on the R292 finite order-2 test."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def class_mean(values, period):
    count = len(values) // period
    means = [sum(values[c::period], ZERO) / count for c in range(period)]
    return [means[i % period] for i in range(len(values))]


def scalar_checks():
    values = [Fraction(i, 4) for i in range(-8, 9)]
    for x in values:
        for target in values:
            denom = max(x*x, target*target)
            d = x*target/denom if denom else 0
            r = target-d*x
            cost = max(target*target-x*x, 0)
            assert abs(d) <= 1 and r*r == (1-d*d)*cost
            for other in (Fraction(-3, 4), 0, Fraction(3, 4)):
                assert (target-other*x)**2 >= (1-other*other)*cost
    print("289 exact scalar slope and cost checks")


def physical_inputs():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "K", "y", "tests", "retained"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    assert data["n"] == 90 and data["b"] == 20 and data["retained"] == [(2, 1)]
    return base, data


def replay(base, data, optimize_full_source):
    n, end, kernel, warm, tests = (data[key] for key in ("n", "b", "K", "y", "tests"))
    floor = ONE/(n*5)
    cap = 2*floor.sqrt()
    dot, check_zero = base["dot"], base["zero"]
    for cell in kernel([ONE]*n):
        check_zero(cell)
    quotient = [class_mean(row, 2) for row in warm]
    mark = class_mean([ONE] + [ZERO]*(n-1), 2)
    score = sum((dot(test, state) for test, state in zip(tests, warm, strict=True)), ZERO)
    adjoint = tests[end]
    mixing = correction = direct = loss = cost = ZERO
    classes = 0
    for s in reversed(range(end)):
        u, source = quotient[s], warm[s]
        k = kernel(adjoint)
        physical_phi = [(x*x+4*floor).sqrt() for x in source]
        averaged_phi = class_mean(physical_phi, 2)
        mean_abs = class_mean(list(map(abs, source)), 2)
        if optimize_full_source:
            offset = sum(averaged_phi[:2], ZERO)/2
            ref = [x-offset for x in averaged_phi]
            mix = [ZERO]*n
        else:
            bump_mean = class_mean([p-abs(x) for p, x in zip(physical_phi, source, strict=True)], 2)
            ref = [abs(x)+p-cap for x, p in zip(u, bump_mean, strict=True)]
            mix = [p-abs(x) for p, x in zip(mean_abs, u, strict=True)]

        if s:
            if optimize_full_source:
                assert all(abs(a) < abs(x) for a, x in zip(ref, u, strict=True))
            slopes = [x*a/(x*x).max(a*a) for x, a in zip(u, ref, strict=True)]
        else:
            for cell in u + ref:
                check_zero(cell)
            slopes = [ZERO]*n
        residual = [a-d*x for a, d, x in zip(ref, slopes, u, strict=True)]
        row_cost = ZERO
        for x, a, d, r in zip(u, ref, slopes, residual, strict=True):
            assert (abs(d)-1).upper() < TOL
            cell_cost = (a*a-x*x).max(ZERO)
            check_zero(r*r-(1-d*d)*cell_cost)
            if not optimize_full_source:
                assert (cell_cost-4*floor).upper() < TOL
            row_cost += cell_cost
        cost += row_cost
        classes += sum(abs(r).lower() > TOL for r in residual[:2])
        if optimize_full_source:
            diff = averaged_phi[0]-averaged_phi[1]
            check_zero(row_cost-n*(diff*diff/4-u[0]*u[0]).max(ZERO))

        marked = (source[0]*source[0]+4).sqrt()-physical_phi[0]
        forced = kernel([d*x+j+r+marked*p for d, x, j, r, p in
                         zip(slopes, u, mix, residual, mark, strict=True)])
        for x, y, actual in zip(u, forced, quotient[s+1], strict=True):
            check_zero((x+y)/2-actual)

        mixing += dot(k, mix)/2
        correction += dot(k, residual)/2
        direct += marked*k[0]/2
        loss += sum(((1-d*d)*v*v for d, v in zip(slopes, k, strict=True)), ZERO)
        adjoint = [test+(p+d*v)/2 for test, p, d, v in
                   zip(tests[s], adjoint, slopes, k, strict=True)]

    check_zero(score-mixing-correction-direct)
    assert (4*correction*correction-cost*loss).upper() < TOL
    if optimize_full_source:
        check_zero(cost)
        check_zero(correction)
        assert classes == 0
    else:
        assert mixing < 0 and correction < 0 and classes == 38
    print("center full source" if optimize_full_source else "center uniform floor cap")
    for label, value in (("window", score), ("sign mixing", mixing),
                         ("residual", correction), ("direct mark", direct), ("cost", cost)):
        print(label, value.str(12))
    print("nonzero residual class-times", classes)


if __name__ == "__main__":
    scalar_checks()
    base, data = physical_inputs()
    replay(base, data, optimize_full_source=False)
    replay(base, data, optimize_full_source=True)
