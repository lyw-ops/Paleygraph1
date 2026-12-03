"""Interval check of the real endpoint high-pass identity on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    prior = run_path("coordination/drafts/round-294-joint-positive-cold-support-check.py")
    fields = ("n", "stop", "cold", "p", "q", "project", "coordinates", "projected_tests",
              "projected_states", "projected_pairing")
    with redirect_stdout(StringIO()):
        fixture = observer["returned_fields"](prior["main"], fields)
    n, stop, cold, p, q, project, coordinates, tests, states, original = (fixture[key] for key in fields)
    assert (n, stop) == (90, 18)
    above, check_zero = (base[key] for key in ("above", "zero"))

    def column(values):
        return arb_mat([[value] for value in values])

    def dot(left, right):
        return (left.transpose()*right)[0, 0]

    def same(left, right):
        for entry in (left-right).entries():
            check_zero(entry)

    identity = arb_mat([[int(i == j) for j in range(n)] for i in range(n)])
    projected_columns = [project([int(i == j) for i in range(n)]) for j in range(n)]
    projection = arb_mat(list(zip(*projected_columns, strict=True)))
    kernel = arb_mat([[q[(i-j) % n] for j in range(n)] for i in range(n)])
    same(projection*kernel, kernel*projection)
    kernel_on_projection = projection*kernel
    p, q = column(p), column(q)
    retained = removed = mark_work = mean_work = speed_work = zero
    injections = []
    for j, row in enumerate(tests):
        if all(abs(value).upper() < tolerance for value in row):
            continue
        injections.append(j)
        sigma = one / (16 if j == stop else 8)
        xj, zj, test = column(cold[j]), column(states[j]), column(row)
        next_cold = column(cold[j+1])
        slopes = [0] + [1 if above(value, zero) else -1 for value in cold[j][1:]]
        diagonal = arb_mat([[slopes[i] if i == k else 0 for k in range(n)] for i in range(n)])
        operator = kernel_on_projection - projection*diagonal*projection
        same(operator, operator.transpose())
        mark = projection*diagonal*q
        mean = projection*diagonal*p
        speed = -2*kernel_on_projection*(next_cold-xj)
        gamma, xi = coordinates(cold[j])
        same(operator*zj, xi*mark + gamma*mean + speed)
        gram = operator*operator + sigma*sigma*identity
        low = gram.solve(sigma*sigma*zj)
        high = zj-low
        marked_high = gram.solve(operator*mark)
        mean_high = gram.solve(operator*mean)
        speed_high = gram.solve(operator*speed)
        same(high, xi*marked_high + gamma*mean_high + speed_high)
        assert (dot(q, q) - sigma*dot(marked_high, marked_high)).lower() > 0
        assert (one/n - dot(mean, mean)).lower() > 0
        retained += dot(test, low)
        removed += dot(test, high)
        mark_work += xi*dot(test, marked_high)
        mean_work += gamma*dot(test, mean_high)
        speed_work += dot(test, speed_high)

    assert stop in injections and len(injections) > 1
    check_zero(original - retained - removed)
    check_zero(removed - mark_work - mean_work - speed_work)
    print("injections", injections)
    for name, value in (("original projected pairing", original), ("smooth low-pass pairing", retained),
                        ("high-pass pairing", removed), ("marked part", mark_work),
                        ("flat mean part", mean_work), ("velocity part", speed_work)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
