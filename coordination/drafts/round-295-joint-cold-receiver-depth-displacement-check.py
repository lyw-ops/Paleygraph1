"""Check the depth–displacement cutoff on the genuine p=181 endpoint pair."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-warm-receiver-soft-row-trial-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "state", "cold", "early", "late", "weights", "K", "Q", "receiver", "Kv",
             "column", "dot", "check_zero")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], names)
    n, state, cold, early, late, weights, kernel, Q, v, Kv, column, dot, check = (
        fixture[name] for name in names
    )
    assert (n, early, late) == (90, 2, 20)
    # The inherited interval elimination certifies P_Z^-=0 on this control.
    u = cold[late] - cold[early]
    z = Q*u
    d = [abs(u[i, 0]) for i in range(n)]
    depth = {j: -cold[late][j, 0] for j in state["S"]}
    theta = state["theta"]
    assert all(height.lower() > theta.upper() for height in depth.values())
    first_moment = sum((height*v[j, 0] for j, height in depth.items()), zero)
    terminal_norm = dot(cold[late], cold[late]).sqrt()
    assert first_moment.upper() < terminal_norm.lower()

    threshold = one/4
    usable, residual = [], []
    enlarged = []
    for i, weight in enumerate(weights):
        scaled = n*d[i]*d[i]
        displacement_weight = 2/(one+scaled+abs(one-scaled))
        enlarged_weight = (weight+displacement_weight+abs(weight-displacement_weight))/2
        enlarged.append(enlarged_weight)
        if enlarged_weight.lower() > threshold:
            usable.append(i)
        else:
            assert enlarged_weight.upper() < threshold
            residual.append(i)
    assert (len(usable), len(residual)) == (80, 10)

    A = arb("3.11")
    scale = A*theta*theta
    cutoffs = sorted(((scale/height, j) for j, height in depth.items()), key=lambda item: float(item[0]))
    assert all(stop.upper() < (A*theta).lower() for stop, j in cutoffs)
    kernel_ceiling = max(abs(value).upper() for value in kernel.entries())
    residual_displacement = column([d[i] for i in residual])
    remaining_mass = dot(residual_displacement, residual_displacement).sqrt()
    error_bound = kernel_ceiling*remaining_mass*first_moment/scale

    ramp, hard = [zero]*n, [zero]*n
    kept = 0
    for i in residual:
        for j, height in depth.items():
            argument = one-height*d[i]/scale
            ramp[i] += kernel[i, j]*v[j, 0]*(argument+abs(argument))/2
            if argument.lower() > 0:
                kept += 1
                hard[i] += kernel[i, j]*v[j, 0]
            else:
                assert argument.upper() < 0

        lower = d[i]
        integral = zero
        for index, (stop, _) in enumerate(cutoffs):
            upper = (stop+d[i]+abs(stop-d[i]))/2
            active = sum((kernel[i, j]*depth[j]*v[j, 0] for _, j in cutoffs[index:]), zero)
            integral += (upper-lower)*active
            lower = upper
        check(ramp[i]-integral/scale)

    assert 0 < kept < len(residual)*len(depth)
    tail = column([Kv[i, 0] if i in residual else zero for i in range(n)])
    good = Kv-tail
    check(dot(Kv, z)+dot(v, z))
    residual_energy = sum((weight*z[i, 0]*z[i, 0] for i, weight in enumerate(enlarged)), zero)
    assert abs(dot(good, z)).upper() < (residual_energy/threshold).sqrt().lower()

    smooth_tail = tail-column(ramp)
    hard_tail = tail-column(hard)
    for dropped in (smooth_tail, hard_tail):
        assert dot(dropped, dropped).sqrt().upper() < error_bound.lower()
        assert abs(dot(dropped, z)).upper() < (error_bound*dot(z, z).sqrt()).lower()
    check(dot(Kv, z)-dot(good, z)-dot(smooth_tail, z)-dot(column(ramp), z))

    print("actual pair", (early, late), "residual rows", len(residual), "kept edges", kept, "of", len(residual)*len(depth))
    print("illustrative A", A.str(13))
    print("hard and smooth omitted norms", dot(hard_tail, hard_tail).sqrt().str(13),
          dot(smooth_tail, smooth_tail).sqrt().str(13), "bound", error_bound.str(13))
    print("original and retained signed pairings", dot(Kv, z).str(13), dot(column(ramp), z).str(13))


if __name__ == "__main__":
    main()
