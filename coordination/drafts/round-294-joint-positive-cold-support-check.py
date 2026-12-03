"""Interval replay of the cold positive-support transfer on the p=181 fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fixture = run_path("coordination/drafts/round-294-one-clamped-mark-readout-check.py")
    fields = ("n", "stop", "kernel", "common_tests", "cold", "state", "original", "price")
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](fixture["replay"], fields)
    n, stop, kernel, tests, cold, state = (
        data[key] for key in ("n", "stop", "kernel", "common_tests", "cold", "state")
    )
    assert (n, stop) == (90, 18)
    add, dot, multiply, positive, check_zero = (
        base[key] for key in ("add", "dot", "mul", "above", "zero")
    )
    receiver = [i for i, v in enumerate(state["v"]) if positive(v, zero)]
    assert receiver and 0 not in receiver
    constant = [one] * n
    origin = [one] + [zero] * (n-1)
    p = add(origin, constant, -one/n)
    q = kernel(origin)
    a, c = dot(p, p), q[0]
    determinant = a*a-c*c

    def coordinates(row):
        on_p, on_q = dot(p, row), dot(q, row)
        return (a*on_p-c*on_q)/determinant, (a*on_q-c*on_p)/determinant

    def project(row):
        gamma, xi = coordinates(row)
        centered = add(row, constant, -sum(row, zero)/n)
        return add(add(centered, p, -gamma), q, -xi)

    def same_vector(x, y):
        for entry in add(x, y, -one):
            check_zero(entry)

    same_vector(kernel(p), q)
    same_vector(kernel(q), p)
    for row in tests:
        same_vector(kernel(project(row)), project(kernel(row)))

    projected_tests = [project(test) for test in tests]
    projected_states = [project(x) for x in cold[:stop+1]]
    adjoint = projected_tests[stop]
    positive_work = mean_transfer = activation_work = observation = zero
    marked_drives = []
    for s in reversed(range(stop)):
        mask = [zero] * n if s == 0 else [zero] + [
            arb(int(positive(height, zero))) for height in cold[s][1:]
        ]
        if s > state["a"]:
            assert all(mask[i] == 0 for i in receiver)
        slope = [2 * active - 1 for active in mask]
        gamma, xi = coordinates(cold[s])
        lost = add([gamma*v for v in p], q, xi)
        masked_source = multiply(mask, lost)
        z = projected_states[s]
        propagated = [v/2 for v in add(z, kernel(multiply(slope, z)))]
        same_vector(project(add(propagated, kernel(masked_source))), projected_states[s+1])

        k = kernel(adjoint)
        backward = [v/2 for v in add(adjoint, multiply(slope, k))]
        step = project(backward)
        leakage = add(backward, step, -one)
        r = dot(multiply(mask, q), k)
        check_zero(r-dot(q, leakage))
        contraction_loss = dot(adjoint, adjoint) - dot(step, step)
        assert (r*r/a - dot(leakage, leakage)).upper() < tolerance
        assert (dot(leakage, leakage) - contraction_loss).upper() < tolerance
        work_p = gamma * dot(multiply(mask, p), k)
        check_zero(xi*r+work_p-dot(masked_source, k))
        positive_work += xi * r
        mean_transfer += work_p
        mark = cold[s][0]
        activation = (mark*mark + 4).sqrt()
        activation_work += activation * r
        observation += r*r
        marked_drives.append((xi, activation, r))
        adjoint = add(projected_tests[s], step)

    projected_pairing = sum((dot(f, z) for f, z in zip(projected_tests, projected_states, strict=True)), zero)
    projection_cost = sum((dot(f, add(x, z, -one)) for f, x, z in
                           zip(tests, cold[:stop+1], projected_states, strict=True)), zero)
    check_zero(data["original"] - projected_pairing - projection_cost)
    check_zero(projected_pairing - positive_work - mean_transfer)
    error = sum(((xi-g)*r for xi, g, r in marked_drives), zero)
    check_zero(positive_work - activation_work - error)
    print("receiver sites", len(receiver))
    for name, value in (("original common endpoint", data["original"]), ("original price", data["price"]),
                        ("projected endpoint", projected_pairing), ("positive support work", positive_work),
                        ("flat mean transfer", mean_transfer), ("activation approximation", activation_work),
                        ("activation replacement error", error), ("observation squared sum", observation)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
