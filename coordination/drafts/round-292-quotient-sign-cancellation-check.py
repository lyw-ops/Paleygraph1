"""Check the quotient sign-cancellation ledger on the nonzero R292 orbit."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def class_mean(values, period):
    count = len(values) // period
    rows = [sum(values[c::period], ZERO) / count for c in range(period)]
    return [rows[i % period] for i in range(len(values))]


def sign(value):
    if value > 0:
        return ONE
    if value < 0:
        return -ONE
    assert value == 0, value
    return ZERO


def replay():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    inspect = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "K", "x", "A", "bank", "orders", "tests", "heavy", "retained",
              "physical_mark", "project"]
    with redirect_stdout(StringIO()):
        data = inspect["returned_fields"](base["run"], fields)
    n, end, kernel, orbit, project = (data[key] for key in ("n", "b", "K", "x", "project"))
    assert data["retained"] == [(2, 1)]
    dot, check_zero = base["dot"], base["zero"]
    pairing = minority = direct = ZERO
    positive = negative = ZERO
    mixed, checked = 0, 0

    for e in data["bank"]:
        exact = [order == e for order in data["orders"]]
        tests = [project(test, exact) for test in data["tests"]]
        if not any(order == e for order, _ in data["retained"]):
            for test in tests:
                for cell in test:
                    check_zero(cell)
            continue

        quotient = [class_mean(row, e) for row in orbit]
        mark = class_mean([ONE] + [ZERO] * (n - 1), e)
        adjoint = tests[end]
        for s in reversed(range(end)):
            k = kernel(adjoint)
            rows = orbit[s]
            state = quotient[s]
            positive_mean = class_mean([cell.max(ZERO) for cell in rows], e)
            negative_mean = class_mean([(-cell).max(ZERO) for cell in rows], e)
            squares_mean = class_mean([cell**2 for cell in rows], e)
            forcing = [2 * p.min(q) for p, q in zip(positive_mean, negative_mean, strict=True)]
            for j, x, p, q, square in zip(forcing, state, positive_mean, negative_mean,
                                           squares_mean, strict=True):
                check_zero(j - (p + q - abs(x)))
                assert (j*j + x*x - square).upper() < TOL
            checked += e
            mixed += sum(forcing[c] > 0 for c in range(e))

            bump = (rows[0]**2 + 4).sqrt() - abs(rows[0])
            cold_negative = class_mean(data["A"][s], e)
            source = [j + bump*a for j, a in zip(forcing, mark, strict=True)]
            for src, q, x in zip(source, cold_negative, state, strict=True):
                check_zero(src - 2 * q.min(q + x))
            pushed = kernel([abs(x) + src for x, src in zip(state, source, strict=True)])
            for nxt, x, pushed_x in zip(quotient[s + 1], state, pushed, strict=True):
                check_zero(nxt - (x + pushed_x)/2)

            work = dot(k, forcing) / 2
            minority += work
            direct += bump * k[0] / 2
            positive += work.max(ZERO)
            negative += work.min(ZERO)
            adjoint = [test + (a + sign(x)*ka)/2
                       for test, x, a, ka in zip(tests[s], state, adjoint, k, strict=True)]

        pairing += sum((dot(a, q) for a, q in zip(tests, quotient, strict=True)), ZERO)

    check_zero(pairing - data["heavy"])
    check_zero(pairing - minority - direct)
    check_zero(minority - positive - negative)
    assert (checked, mixed) == (40, 38)
    assert direct > 0 and minority < 0 and positive > 0 and negative < 0
    assert pairing > 0 and data["physical_mark"] < 0
    for label, value in (("paired window", pairing), ("minority forcing", minority),
                         ("direct cold mark", direct), ("positive time totals", positive),
                         ("negative time totals", negative), ("pooled mark", data["physical_mark"])):
        print(label, value.str(12))
    print("strictly mixed class-time pairs", mixed, "of", checked)


if __name__ == "__main__":
    replay()
