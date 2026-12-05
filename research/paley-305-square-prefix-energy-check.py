"""Outward finite checks of the ordinary-side cap and its rectangular mass."""
from math import comb

from flint import acb, arb, ctx, fmpz, fq_default_ctx


def square_symbol(p, degree):
    field = fq_default_ctx(p, degree, "u")
    g = field.gen()
    q = p**degree
    n = (q - 1) // 2
    assert g**(2*n) == field.one()
    assert all(g**(2*n // int(prime)) != field.one()
               for prime, _ in fmpz(2*n).factor())
    square_generator = g**2
    element = field.one()
    symbol = []
    for _ in range(n):
        value = (field.one() - element)**n
        if value == field.zero():
            symbol.append(0)
        elif value == field.one():
            symbol.append(1)
        else:
            assert value == -field.one()
            symbol.append(-1)
        element *= square_generator
    assert symbol[0] == 0 and sum(symbol) == -1
    assert symbol[1:] == symbol[:0:-1]
    return symbol


def prefix(symbol, kernel, h):
    n = len(symbol)
    root_n = arb(n).sqrt()
    row = [arb(0)] * n
    radius = arb(0)
    amounts = [arb(0)] * n
    energies = [arb(0)]
    mean_mu = arb(0)
    mean_mark = arb(0)
    budget = arb(0)
    for _ in range(h):
        phi = [abs(x) for x in row]
        phi[0] = (row[0]**2 + 4).sqrt()
        mu = sum(phi)/(2*root_n) + arb(0, radius/2)
        mark_image = sum(k*x for k, x in zip(kernel, row)) + arb(0, radius)
        mean_mu += mu/h
        mean_mark += (phi[0] + arb(0, radius))/h
        budget += (mark_image - 2*mu)/h
        for i, x in enumerate(row):
            # The scalar positive component is 1-Lipschitz.
            amounts[i] += ((phi[i] + x)/2 + arb(0, radius))/h
        transformed = acb.dft(phi)
        image = acb.dft([s*z for s, z in zip(symbol, transformed)], inverse=True)
        updated = [(x + z.real)/2 for x, z in zip(row, image)]
        # Recenter with a counting-norm enclosure using nonexpansiveness.
        radius = (radius + root_n*max(x.rad() for x in updated)).upper()
        row = [x.mid() for x in updated]
        norm = sum(x*x for x in row).sqrt() + arb(0, radius)
        energies.append(norm**2)
    endpoint = sum(k*x for k, x in zip(kernel, row)) + arb(0, radius)
    corrected = mean_mark - 2*mean_mu - 2*mean_mu/root_n - 2*endpoint/h
    assert budget.overlaps(corrected)
    assert sum(amounts).overlaps(mean_mu*root_n)
    return amounts, energies, budget


def check(p, degree):
    r = p**(degree//2)
    q = r*r
    symbol = square_symbol(p, degree)
    n = len(symbol)
    root_n = arb(n).sqrt()
    T = 1
    while T**3 < n:
        T += 1
    b = 4*T
    # Inverse DFT includes 1/n. The exceptional root is removed here.
    column = acb.dft(symbol, inverse=True)
    good = [z.real*n/r for z in column[1:]]
    assert (column[0].real*n + 1).contains(0)
    assert all(z.imag.contains(0) for z in column)
    # The mean over the two lifts is real by conjugate pairing. Chebyshev
    # moments give the real parts of their powers, up to the global sign.
    previous, current = [arb(1)]*(n-1), good
    for m in range(1, 9):
        assert abs(sum(current)/(n-1)) < arb(m)/r + arb(4)/(q-1)
        previous, current = current, [2*x*t - s for x, t, s
                                      in zip(good, current, previous)]

    amounts, energies, budget = prefix(symbol, [z.real for z in column], b)
    print(f"q={q} S_b/b={budget.str(11)}", flush=True)
    total = sum(amounts)
    for d in (2, 4, 8):
        epsilon = 1/arb(d)
        D = [i for i, x in enumerate(good, 1) if x > 1-epsilon]
        assert all(x > 1-epsilon or x < 1-epsilon for x in good)
        assert D
        mass = sum(amounts[i] for i in D)
        assert mass > 0
        poly = sum(((1+x)/2)**d for x in good)/(n-1)
        haar = arb(comb(2*d, d))/4**d
        assert abs(poly-haar) < arb(d)/r + arb(4)/(q-1)
        assert arb(len(D))/(n-1)*(1-epsilon/2)**d < poly
        off_weight = sum((1-x)*u for x, u in zip(good, amounts[1:]))
        outside = total-amounts[0]-mass
        assert outside*epsilon < off_weight
        max_lower = max(e.lower() for e in energies)
        assert mass**2/len(D) < max_lower+2
        print(f"q={q} b={b} eps=1/{d} count={len(D)}/{n} "
              f"mass/sqrt(n)={(mass/root_n).str(11)} "
              f"fraction={(mass/total).str(11)} "
              f"poly={poly.str(11)}", flush=True)


if __name__ == "__main__":
    ctx.prec = 192
    for characteristic, extension_degree in ((3, 4), (5, 4), (3, 6), (31, 2), (103, 2)):
        check(characteristic, extension_degree)
