"""Replay the signed activation alignment and its two shallow cuts."""

from contextlib import redirect_stdout
from io import StringIO
from math import isqrt, log
from runpy import run_path
from sys import argv

from flint import arb, ctx


def physical_interval():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    base = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    names = ("case", "add", "dot", "equal")
    with redirect_stdout(StringIO()):
        data = observe(base["main"], names)
    case, add, dot, equal = (data[name] for name in names)
    n, a, m, x, K = (case[key] for key in ("n", "a", "m", "x", "K"))
    h, T = m-a, case["s"]["T"]
    root_n = arb(n).sqrt()

    def square(row):
        return dot(row, row)

    def average(rows):
        return [sum(site, zero)/len(rows) for site in zip(*rows, strict=True)]

    phi = [[(row[0]*row[0]+4).sqrt(), *map(abs, row[1:])] for row in x]
    A = [[v/2 for v in add(row, state, -one)] for row, state in zip(phi, x, strict=True)]
    C = [[v/2 for v in add(row, state)] for row, state in zip(phi, x, strict=True)]
    mu = [sum(row, zero)/(2*root_n) for row in phi]
    delta = [add(current, past, -one) for past, current in zip(x[:-1], x[1:], strict=True)]
    mid_phi, mid_A, mid_C = (average(rows[a:m]) for rows in (phi, A, C))
    mid_mu = sum(mu[a:m], zero)/h
    d = add(x[m], x[a], -one)
    J = square(x[a])-square(x[m])+2*dot(d, K(mid_phi))

    kinetic = sum((square(row) for row in delta[a:m]), zero)
    variance = 2*sum(((value-mid_mu)*(value-mid_mu) for value in mu[a:m]), zero)
    activation_contact = 2*h*(dot(mid_A, mid_C)-1)
    direct_contact = zero
    for s in range(a, m):
        for t in range(s+1, m):
            gap = square(add(x[t], x[s], -one))-square(add(phi[t], phi[s], -one))
            equal(gap-4*(dot(A[s], C[t])+dot(C[s], A[t])-2))
            direct_contact += gap/(2*h)
    equal(activation_contact-direct_contact)
    equal(J-kinetic-variance-2*square(d)/h-activation_contact)

    phase = -8*(mu[m]-mu[a])*mid_mu-4*dot(add(delta[m], delta[a], -one), K(mid_phi))
    U = add(phi[m], phi[a], -one)
    Z = add(mid_phi, [(u+v)/2 for u, v in zip(phi[a], phi[m], strict=True)], -one)
    mark_score = 2*U[0]*Z[0]
    bulk = 2*dot(U[1:], Z[1:])
    equal(J-phase-mark_score-bulk)
    same_factor = sum((square(factor[a])-square(factor[m])
                       +2*dot(add(factor[m], factor[a], -one), mean)
                       for factor, mean in ((A, mid_A), (C, mid_C))), zero)
    cross = 2*(dot(add(A[m], A[a], -one), mid_C)+dot(add(C[m], C[a], -one), mid_A))
    equal(J-phase-same_factor-cross)

    # Use a one-clock preceding reference on this small fixture.
    early_ref = a-1
    early_lag = add(x[m-1], x[early_ref], -one)
    assert (2*(mu[m-1]-mu[early_ref])*(mu[m-1]-mu[early_ref])
            -square(early_lag)+square(d)).upper() < tolerance
    reference_error = square(add(x[early_ref], x[a], -one)).sqrt()
    bulk_abs_mean = sum(mid_phi[1:], zero)
    endpoint_first_norm = sum(phi[m][1:], zero)+sum(phi[early_ref][1:], zero)
    endpoint_norm_sq = sum(((old+new)*(old+new)
                            for old, new in zip(phi[a][1:], phi[m][1:], strict=True)), zero)

    for alpha in (one/8, one/16, one/32):
        shallow = [i for i in range(1, n) if abs(U[i]) <= alpha/T]
        stable = [i for i in range(1, n) if i not in shallow
                  and abs(Z[i]) <= alpha*(phi[a][i]+phi[m][i])]
        retained = [i for i in range(1, n) if i not in shallow and i not in stable]
        shallow_norm = sum((U[i]*U[i] for i in shallow), zero).sqrt()
        shallow_bound = alpha/T*(bulk_abs_mean+endpoint_first_norm/2)+shallow_norm*reference_error/2
        assert (sum((abs(U[i]*Z[i]) for i in shallow), zero)-shallow_bound).upper() < tolerance
        balanced_bound = alpha*square(U[1:]).sqrt()*endpoint_norm_sq.sqrt()
        assert (sum((abs(U[i]*Z[i]) for i in stable), zero)-balanced_bound).upper() < tolerance
        reconstructed = sum((2*U[i]*Z[i] for i in shallow+stable+retained), zero)
        equal(bulk-reconstructed)
        print("p=181 alpha", alpha.str(6), "retained", len(retained),
              "signed retained", sum((2*U[i]*Z[i] for i in retained), zero).str(15))
    print("joint budget", J.str(15), "kinetic", kinetic.str(15),
          "centered mean variance", variance.str(15), "two-time contact", activation_contact.str(15))
    print("bulk radial term", bulk.str(15), "endpoint phase", phase.str(15),
          "marked alignment", mark_score.str(15), "cross-factor alignment", cross.str(15))


def large_diagnostic():
    import numpy as np

    model = run_path("research/paley-296-physical-sender-squared-receiver-mass-orbit.py")
    p, T = model["P"], 81
    n, a, b = (p-1)//2, isqrt(T), 4*T
    m = b-int(a/log(2+T))
    assert (T-1)**3 < n <= T**3
    generator, K = model["kernel"](n)
    x = np.zeros(n)
    outputs = np.zeros(n)
    mean_height = np.zeros(n)
    for s in range(m):
        if s == a:
            early = x.copy()
        height = abs(x)
        phi = height.copy()
        phi[0] = np.hypot(x[0], 2)
        output = K(phi)
        if s >= a:
            outputs += output
            mean_height += height
        x = (x+output)/2
    d = x-early
    J = float(d@(2*outputs/(m-a)-x-early))
    U = abs(x[1:])-abs(early[1:])
    midpoint = (abs(x[1:])+abs(early[1:]))/2
    Z = mean_height[1:]/(m-a)-midpoint
    signed_work = 2*U*Z/a
    print(f"binary64 p={p} generator={generator} J/a={J/a:.10g} radial/a={signed_work.sum():.10g}")
    for alpha in (1/8, 1/16, 1/32):
        retained = (abs(U) > alpha/T) & (abs(Z) > 2*alpha*midpoint)
        kept = signed_work[retained]
        gain = kept[(U[retained] > 0) & (kept > 0)].sum()
        decay = kept[(U[retained] < 0) & (kept > 0)].sum()
        print(f"alpha={alpha:g} retained={retained.sum()} "
              f"gain/a={gain:.10g} decay/a={decay:.10g} negative/a={kept[kept<0].sum():.10g}")


if __name__ == "__main__":
    physical_interval()
    if "--large" in argv:
        large_diagnostic()
