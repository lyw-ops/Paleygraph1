"""Replay the early-lag velocity bound and its affine obstruction."""

from contextlib import redirect_stdout
from io import StringIO
from math import cos, isqrt, log, pi, sin, sqrt
from runpy import run_path
from sys import argv

from flint import arb, ctx


def physical_interval():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    base = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    names = ("case", "u", "add", "dot", "advance")
    with redirect_stdout(StringIO()):
        data = observe(base["main"], names)
    case, initial, add, dot, advance = (data[key] for key in names)
    a, b, m, n, x = (case[key] for key in ("a", "b", "m", "n", "x"))
    delta = [add(x[s+1], x[s], -one) for s in range(b)]
    root_n = arb(n).sqrt()
    mu = [((row[0]*row[0]+4).sqrt()+sum((abs(z) for z in row[1:]), zero))/(2*root_n) for row in x]

    def square(v):
        return dot(v, v)

    def displacement(s, j):
        return add(x[s+j], x[s], -one)

    energy = {j: square(displacement(a, j)) for j in range(1, a+1)}
    lag_checks = 0
    for j in range(1, a+1):
        for s in range(a, m):
            lost = square(displacement(s, j))-square(displacement(s+1, j))
            change = square(add(delta[s+j], delta[s], -one))
            gap = mu[s+j]-mu[s]
            assert (change+2*gap*gap-lost).upper() < tolerance
            lag_checks += 1

    kinetic = sum((square(delta[s]) for s in range(a, m)), zero)
    bound = zero
    for h in range(1, a+1):
        moving = [[value/h for value in displacement(s, h)] for s in range(a, m)]
        discrepancy = sum((square(add(delta[s], moving[s-a], -one)) for s in range(a, m)), zero)
        moving_energy = sum((square(v) for v in moving), zero)
        discrepancy_bound = sum((energy[j] for j in range(1, h)), zero)/h
        moving_bound = (m-a)*energy[h]/h**2
        assert (discrepancy-discrepancy_bound).upper() < tolerance
        assert (moving_energy-moving_bound).upper() < tolerance
        bound = 2*(discrepancy_bound+moving_bound)
        assert (kinetic-bound).upper() < tolerance

    u = [value-sum(initial, zero)/n for value in initial]
    signed = probe_loss = zero
    for s in range(a, m):
        next_u = advance(u, s)
        du = add(next_u, u, -one)
        signed += dot(delta[s], du)
        probe_loss += square(du)
        u = next_u
    assert (signed*signed-kinetic*probe_loss).upper() < tolerance
    print(f"p=181 lag loss checks={lag_checks} A_T={((sum(energy.values(), zero))/a**2).str(15)} "
          f"kinetic={kinetic.str(15)} bound_at_a={bound.str(15)} signed={signed.str(15)}")


def affine_model():
    for a in (16, 64, 256):
        b = 4*a*a
        m = b-int(a/log(2+a*a))
        angle = 2*pi/a
        r = cos(angle)
        eigenvalue = r*complex(cos(angle), sin(angle))
        steady = sqrt(a)/4
        first_speed = (1-eigenvalue)*eigenvalue**a*steady
        u = -1j*first_speed/abs(first_speed)
        delta = first_speed
        signed = 0.
        for _ in range(a, m):
            next_u = eigenvalue*u
            signed += (delta.conjugate()*(next_u-u)).real
            delta *= eigenvalue
            u = next_u
        predicted = steady*r**(a+1)*(1-r**(2*(m-a)))
        assert abs(signed-predicted) < 1e-9
        mean_lag = steady**2*sum(abs(eigenvalue**a-eigenvalue**(a+j))**2
                                for j in range(1, a+1))/a**2
        single_lag = abs(steady*(eigenvalue**a-eigenvalue**(2*a)))**2
        print(f"affine a={a} single_lag_square={single_lag:.9g} A_T={mean_lag:.9g} signed/N={signed/sqrt(a):.9g}")


def large_diagnostic():
    import numpy as np

    model = run_path("research/paley-296-physical-sender-squared-receiver-mass-orbit.py")
    p, T = model["P"], 81
    n, a = (p-1)//2, isqrt(T)
    assert (T-1)**3 < n <= T**3
    generator, K = model["kernel"](n)
    x = np.zeros(n)
    lag_energies = []
    for s in range(2*a+1):
        if s == a:
            early = x.copy()
        elif s > a:
            difference = x-early
            lag_energies.append(float(difference@difference))
        if s < 2*a:
            activation = np.abs(x)
            activation[0] = np.hypot(x[0], 2)
            x = (x+K(activation))/2
    print(f"binary64 p={p} generator={generator} a={a} A_T={sum(lag_energies)/a**2:.10g} "
          f"single_lag_square={lag_energies[-1]:.10g}")


if __name__ == "__main__":
    physical_interval()
    affine_model()
    if "--large" in argv:
        large_diagnostic()
