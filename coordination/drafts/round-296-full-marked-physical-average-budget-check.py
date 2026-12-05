"""Check the exact physical-average budget on the true p=181 cold path."""

from contextlib import redirect_stdout
from io import StringIO
from math import isqrt, log, sqrt
from runpy import run_path
from sys import argv

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    base = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    names = ("case", "u", "add", "dot", "mul", "equal", "advance")
    with redirect_stdout(StringIO()):
        data = observe(base["main"], names)
    case, initial, add, dot, mul, equal, advance = (data[name] for name in names)
    n, a, b, m, x, K, slopes = (case[key] for key in ("n", "a", "b", "m", "x", "K", "slopes"))
    root_n = arb(n).sqrt()

    def activation(row):
        return [(row[0]*row[0]+4).sqrt(), *map(abs, row[1:])]

    def square(row):
        return dot(row, row)

    phi = [activation(row) for row in x]
    mu = [sum(row, zero)/(2*root_n) for row in phi]
    delta = [add(x[s+1], x[s], -one) for s in range(b)]
    B_T = sum(((mu[s+j]-mu[s])*(mu[s+j]-mu[s])
               for j in range(1, a+1) for s in range(a, m)), zero)/a
    for left, right in ((0, b), (a, m), (a, m+a), (a+3, m-3)):
        length = right-left
        reference = [zero]*n
        for s in range(left, right):
            reference = add(reference, K(phi[s]), one/length)
        ref_phi = activation(reference)
        ref_mu = sum(ref_phi, zero)/(2*root_n)
        residual = [value/2 for value in add(K(ref_phi), reference, -one)]
        next_ref = add(reference, residual)
        displacement = add(x[right], x[left], -one)
        cancel = displacement
        for s in range(left, right):
            cancel = add(cancel, add(x[s+1], reference, -one))
        for value in cancel:
            equal(value)

        kinetic = mass_loss = scalar_loss = zero
        for s in range(left, right):
            lag_energy = square(add(x[s], reference, -one))
            next_energy = square(add(x[s+1], next_ref, -one))
            xi = lag_energy-square(add(phi[s], ref_phi, -one))
            assert xi.lower() >= -tolerance
            mean_gap = mu[s]-ref_mu
            equal(lag_energy-next_energy-square(add(delta[s], residual, -one))-2*mean_gap*mean_gap-xi/2)
            kinetic += square(delta[s])
            mass_loss += 2*mean_gap*mean_gap
            scalar_loss += xi/2
        residual_loss = 2*length*square(residual)
        D = square(add(x[left], reference, -one))-square(add(x[right], reference, -one))
        equal(D-kinetic-mass_loss-residual_loss-scalar_loss)

        lag_drop = zero
        for j in range(1, length+1):
            gap = square(add(x[left+j], x[left], -one))-square(add(x[right], x[right-j], -one))
            assert gap.lower() >= -tolerance
            lag_drop += gap/length
        equal(D-lag_drop-3*square(displacement)/length)
        mean_defect = sum(((mu[s]-1)*(mu[s]-1) for s in range(left, right)), zero)
        if left == a and right == m+a:
            assert (B_T-4*mean_defect).upper() < tolerance
        print(f"p=181 [{left},{right}) budget {D.str(15)} "
              f"kinetic {kinetic.str(15)} mean loss {mass_loss.str(15)}")
        print("static residual", residual_loss.str(15), "activation loss", scalar_loss.str(15),
              "lag contraction", lag_drop.str(15), "unit mean error squared", mean_defect.str(15))

    probe = [value-sum(initial, zero)/n for value in initial]
    start_probe = probe
    total_defect = [zero]*n
    mean = unit_mean_error = velocity = probe_loss = zero
    for s in range(a, m):
        next_probe = advance(probe, s)
        du = add(next_probe, probe, -one)
        defect = add(mul(slopes[s], probe), K(probe), -one)
        constant = dot(slopes[s], probe)/root_n
        mean += constant
        unit_mean_error += (mu[s]-1)*constant
        velocity += dot(delta[s], du)
        probe_loss += square(du)+constant*constant
        total_defect = add(total_defect, defect)
        probe = next_probe
    center_expected = K(add(probe, start_probe, -one))
    for row, component in zip(total_defect, center_expected, strict=True):
        equal(row-mean/root_n-2*component)
    data_energy = sum((square(delta[s])+(mu[s]-1)*(mu[s]-1) for s in range(a, m)), zero)
    combined = velocity+unit_mean_error
    assert (combined*combined-probe_loss*data_energy).upper() < tolerance
    print("constant mean", mean.str(15), "unit mean restoration", unit_mean_error.str(15),
          "signed velocity", velocity.str(15))


def large_diagnostic():
    import numpy as np

    model = run_path("research/paley-296-physical-sender-squared-receiver-mass-orbit.py")
    p, T = model["P"], 81
    n, a, b = (p-1)//2, isqrt(T), 4*T
    m = b-int(a/log(2+T))
    assert (T-1)**3 < n <= T**3
    generator, K = model["kernel"](n)
    x = np.zeros(n)
    output_sum = np.zeros(n)
    kinetic = unit_mean_error = 0.
    for s in range(m):
        if s == a:
            initial = x.copy()
        phi = abs(x)
        phi[0] = np.hypot(x[0], 2)
        output = K(phi)
        next_x = (x+output)/2
        if s >= a:
            output_sum += output
            velocity = next_x-x
            kinetic += float(velocity@velocity)
            unit_mean_error += (float(phi.sum())/(2*sqrt(n))-1)**2
        x = next_x
    reference = output_sum/(m-a)
    reference_phi = abs(reference)
    reference_phi[0] = np.hypot(reference[0], 2)
    residual = (K(reference_phi)-reference)/2
    displacement = x-initial
    budget = float(displacement@(2*reference-x-initial))
    residual_cost = 2*(m-a)*float(residual@residual)
    assert budget >= kinetic+residual_cost-1e-12
    print(f"binary64 p={p} generator={generator} budget/a={budget/a:.10g} "
          f"kinetic/a={kinetic/a:.10g} unit_mean_error/a={unit_mean_error/a:.10g} "
          f"static_residual/a={residual_cost/a:.10g}")


if __name__ == "__main__":
    main()
    if "--large" in argv:
        large_diagnostic()
