"""Replay the fixed-slope block ledger on the existing p=181 physical fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    prior = run_path("coordination/drafts/round-294-joint-positive-cold-support-check.py")
    keys = ("cold", "stop", "n", "p", "q", "kernel", "project", "coordinates", "same_vector",
            "state", "receiver", "projected_tests", "projected_states", "projected_pairing")
    with redirect_stdout(StringIO()):
        fixture = observer["returned_fields"](prior["main"], keys)
    cold, stop, n, p, q, kernel, project, coordinates, same_vector = (fixture[key] for key in keys[:9])
    add, dot, multiply, positive, check_zero = (
        base[key] for key in ("add", "dot", "mul", "above", "zero")
    )
    tests, states = (fixture[key] for key in ("projected_tests", "projected_states"))
    assert (n, stop) == (90, 18)
    epsilon = arb(1)/8
    # Illustrative middle blocks with cuts at every nonzero test and the gate start.
    cuts = {0, 2, 6, 10, 14, stop, fixture["state"]["a"]+1}
    for j, row in enumerate(tests):
        if any(abs(value).upper() >= tolerance for value in row):
            cuts.add(j)
    cuts = sorted(cuts)
    blocks = list(zip(cuts[:-1], cuts[1:], strict=True))
    sign_rows = [[False]*n] + [[False] + [positive(xi, zero) for xi in row[1:]]
                               for row in cold[1:stop]]

    adjoint = tests[stop]
    stable = unstable = flat_mean = trace_replacement = averaging = block_sum = zero
    changes = 0
    for start, end in reversed(blocks):
        sign_plus = [arb(int(all(row[i] for row in sign_rows[start:end]))) for i in range(n)]
        changing = [arb(int(any(row[i] for row in sign_rows[start:end]) and sign_plus[i] == 0))
                    for i in range(n)]
        changes += sum(int(v == 1) for v in changing)
        if start > fixture["state"]["a"]:
            assert all(sign_plus[i] == 0 for i in fixture["receiver"])
        diagonal = [zero] + [2*yes + epsilon*chg - 1 for yes, chg in zip(sign_plus[1:], changing[1:])]
        endpoint = adjoint
        observation_sum = mean_observation = zero
        activations = [(cold[s][0]*cold[s][0]+4).sqrt() for s in range(start, end)]
        mean_activation = sum(activations, zero)/(end-start)

        def forward(row):
            return [v/2 for v in add(row, project(kernel(multiply(diagonal, row))))]

        for s in reversed(range(start, end)):
            x, z = cold[s], states[s]
            h = add(x, z, -one)
            gamma, xi = coordinates(x)
            residual = [zero] + [abs(t)-d*t for t, d in zip(x[1:], diagonal[1:], strict=True)]
            for i in range(1, n):
                if changing[i] == 0:
                    check_zero(residual[i])
            error = multiply(changing, add(residual, h, epsilon))
            source = add(multiply(sign_plus, h), error, one/2)
            same_vector(add(forward(z), project(kernel(source))), states[s+1])

            k = kernel(adjoint)
            backward = [v/2 for v in add(adjoint, multiply(diagonal, k))]
            step = project(backward)
            leak = add(backward, step, -one)
            damped = sum(((1-d*d)*v*v for d, v in zip(diagonal, k, strict=True)), zero)
            loss = dot(adjoint, adjoint) - dot(step, step)
            assert (damped/2 + dot(leak, leak) - loss).upper() < tolerance
            r = dot(multiply(sign_plus, q), k)
            check_zero(r - dot(q, leak) + epsilon*dot(multiply(changing, q), k)/2)
            check_zero(dot(source, k) - xi*r - gamma*dot(multiply(sign_plus, p), k) - dot(error, k)/2)
            stable += xi*r
            flat_mean += gamma*dot(multiply(sign_plus, p), k)
            unstable += dot(error, k)/2
            activation = activations[s-start]
            trace_replacement += (xi-activation)*r
            averaging += (activation-mean_activation)*r
            observation_sum += r
            mean_observation += mean_activation*r
            adjoint = add(tests[s], step)

        impulse = project(kernel(multiply(sign_plus, q)))
        impulse_sum = [zero]*n
        for _ in range(start, end):
            impulse_sum = add(impulse_sum, impulse)
            impulse = forward(impulse)
        block_r = dot(impulse_sum, endpoint)
        check_zero(observation_sum - block_r)
        check_zero(mean_observation - mean_activation*block_r)
        block_sum += mean_activation*block_r

    assert changes > 0 and any(end-start > 1 for start, end in blocks)
    check_zero(fixture["projected_pairing"] - stable - unstable - flat_mean)
    check_zero(stable - block_sum - trace_replacement - averaging)
    print("block bounds", cuts, "unstable block-site pairs", changes)
    for name, value in (("frozen block sum", block_sum), ("trace replacement", trace_replacement),
                        ("mean approximation", averaging), ("flat mean transfer", flat_mean),
                        ("unstable work", unstable), ("projected pairing", fixture["projected_pairing"])):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
