"""Check both aligned cold-source decompositions on the existing physical fixture."""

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
    fields = ("cold", "stop", "n", "q", "kernel", "project", "same_vector", "state",
              "receiver", "projected_tests", "projected_states", "projected_pairing", "data")
    with redirect_stdout(StringIO()):
        fixture = observer["returned_fields"](prior["main"], fields)
    cold, stop, n, q, kernel, project, same_vector = (fixture[key] for key in fields[:7])
    add, dot, multiply, above, check_zero = (
        base[key] for key in ("add", "dot", "mul", "above", "zero")
    )
    tests, states = (fixture[key] for key in ("projected_tests", "projected_states"))
    assert (n, stop, len(fixture["receiver"])) == (90, 18, 2)
    state = fixture["state"]
    threshold = one / (arb(n * 5).sqrt() * arb(7).log() * arb(7).log())
    print("original price", fixture["data"]["price"].str(13))

    for sign in (1, -1):
        adjoint = tests[-1]
        full = retained = removed = absolute_removed = energy = zero
        positive_sites = source_sites = retained_sites = 0
        for s in reversed(range(stop)):
            x, z = cold[s], states[s]
            h = add(x, z, -one)
            w = add([abs(v) for v in x], h, arb(sign))
            w[0] = (x[0]*x[0] + 4).sqrt() + sign*h[0]
            slopes, residuals = [zero], [w[0]]
            keep = [False]
            for i in range(1, n):
                active_sign = s > 0 and above(sign*x[i], zero)
                aligned = active_sign and above(sign*h[i], zero)
                if aligned:
                    d = z[i]/w[i]
                    r = (w[i]*w[i]-z[i]*z[i])/w[i]
                    assert r.lower() > 0
                    gap = 4*x[i]*h[i]
                    energy += gap
                    check_zero(w[i]*w[i]-z[i]*z[i]-gap)
                    check_zero(r*r-(1-d*d)*gap)
                else:
                    d = w[i]/z[i] if active_sign else arb(-sign)
                    r = zero
                    assert (d*d-1).upper() < tolerance
                check_zero(w[i]-d*z[i]-r)
                slopes.append(d)
                residuals.append(r)
                selected = (aligned and sign == 1 and above(x[i], threshold)
                            and above(q[i], threshold))
                keep.append(selected)
                positive_sites += active_sign
                source_sites += aligned
                retained_sites += selected
            if sign == 1 and s > state["a"]:
                assert all(residuals[i] == 0 for i in fixture["receiver"])

            fitted = add(multiply(slopes, z), residuals)
            propagated = [v/2 for v in add(z, project(kernel(fitted)))]
            same_vector(propagated, states[s+1])
            k = kernel(adjoint)
            check_zero(k[0])
            products = multiply(residuals, k)
            full += sum(products[1:], zero)/2
            retained += sum((v for i, v in enumerate(products) if keep[i]), zero)/2
            removed += sum((v for i, v in enumerate(products) if i and not keep[i]), zero)/2
            absolute_removed += sum((abs(v) for i, v in enumerate(products) if i and not keep[i]), zero)/2

            backward = [v/2 for v in add(adjoint, multiply(slopes, k))]
            step = project(backward)
            damped = sum(((1-d*d)*v*v for d, v in zip(slopes, k, strict=True)), zero)
            assert (damped/2-dot(adjoint, adjoint)+dot(step, step)).upper() < tolerance
            adjoint = add(tests[s], step)

        check_zero(full-fixture["projected_pairing"])
        check_zero(full-retained-removed)
        print("orientation", sign, "cold-sign sites", positive_sites, "aligned sites", source_sites)
        print("source energy", energy.str(13), "signed work", full.str(13))
        if sign == 1:
            assert 0 < retained_sites < source_sites < positive_sites
            print("after cut", retained_sites, "signed work", retained.str(13),
                  "removed signed/absolute", removed.str(13), absolute_removed.str(13))


if __name__ == "__main__":
    main()
