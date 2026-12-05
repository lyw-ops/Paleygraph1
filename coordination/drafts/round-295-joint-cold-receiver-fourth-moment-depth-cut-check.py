"""Replay the alternative depth cutoffs on the actual p=181 lag pair."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-receiver-depth-displacement-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "theta", "depth", "enlarged", "d", "kernel", "v", "Kv", "z", "column", "dot", "check")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], names)
    n, theta, depth, weights, d, kernel, v, Kv, z, column, dot, check = (fixture[name] for name in names)
    assert n == 90
    assert all(height.lower() > (2*theta).upper() and height.upper() < (4*theta).lower()
               for height in depth.values())

    # The usable weight and alternate floors are illustrative finite scales.
    threshold = 3*one/4
    residual = []
    for i, weight in enumerate(weights):
        if weight.upper() < threshold:
            residual.append(i)
        else:
            assert weight.lower() > threshold
    residual = set(residual)
    d_restricted = column([d[i] if i in residual else zero for i in range(n)])
    d_norm = dot(d_restricted, d_restricted).sqrt()
    tail = column([Kv[i, 0] if i in residual else zero for i in range(n)])
    fourth_norm = sum((abs(entry)**4 for entry in Kv.entries()), zero).sqrt().sqrt()
    entry_ceiling = max(abs(entry).upper() for entry in kernel.entries())
    first_norm = sum((v[j, 0] for j in depth), zero)
    z_norm = dot(z, z).sqrt()

    cases = (("entry", arb(7), one/(5*arb(5).sqrt().sqrt())),
             ("geometric fourth moment", arb(3), arb("0.01")),
             ("common fourth-moment floor", arb(3), arb("0.064")))
    for label, M, floor in cases:
        entry_cutoff = M.sqrt()*theta/2
        geometric_cutoff = M*theta/4
        floor_cutoff = M*floor
        if floor_cutoff.lower() > geometric_cutoff.upper():
            fourth_cutoff = floor_cutoff
            fourth_label = "common fourth-moment floor"
        else:
            assert geometric_cutoff.lower() > floor_cutoff.upper()
            fourth_cutoff = geometric_cutoff
            fourth_label = "geometric fourth moment"
        if entry_cutoff.upper() < fourth_cutoff.lower():
            cutoff = entry_cutoff
            assert label == "entry"
            bound = entry_ceiling*d_norm*first_norm/cutoff
        else:
            assert fourth_cutoff.upper() < entry_cutoff.lower() and label == fourth_label
            cutoff = fourth_cutoff
            bound = fourth_norm*(d_norm/cutoff).sqrt()

        ramp, hard = [zero]*n, [zero]*n
        for i in residual:
            margin = one-d[i]/cutoff
            ramp[i] = Kv[i, 0]*(margin+abs(margin))/2
            if margin.lower() > 0:
                hard[i] = Kv[i, 0]
            else:
                assert margin.upper() < 0
        kept = sum(value != 0 for value in hard)
        assert 0 < kept < len(residual)
        omitted_norms = []
        for coefficients in (ramp, hard):
            retained = column(coefficients)
            omitted = tail-retained
            omitted_norm = dot(omitted, omitted).sqrt()
            assert omitted_norm.upper() < bound.lower()
            assert abs(dot(omitted, z)).upper() < (bound*z_norm).lower()
            check(dot(tail, z)-dot(retained, z)-dot(omitted, z))
            omitted_norms.append(omitted_norm.str(13))
        print(label, "retained rows", kept, "of", len(residual), "cutoff", cutoff.str(13),
              "smooth/hard omitted norms", *omitted_norms, "bound", bound.str(13))


if __name__ == "__main__":
    main()
