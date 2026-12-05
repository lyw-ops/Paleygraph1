"""Check the ordinary-sign coset gap and the large forward square hinge."""

import argparse
from math import gcd, isqrt, sqrt
from runpy import run_path

from flint import acb, arb, ctx


def check_cosets(control):
    ctx.prec = 1024
    zero, tolerance = arb(0), arb("1e-50")
    checked = {"prime_forward": 0, "square_forward": 0}
    identities = 0
    for kind, bases in (("prime", (181, 389, 433, 1009, 2069)),
                        ("square", (13, 41, 103, 317))):
        for base in bases:
            q = base if kind == "prime" else base**2
            symbol = control[f"{kind}_symbol"](base)
            n = len(symbol)
            for d in range(1, n+1):
                if n % d or not sqrt(q)/3 <= d <= 3*sqrt(q):
                    continue
                signs = [int(value) for value in symbol[::n//d]]
                assert len(signs) == d and signs[0] == 0
                positive = signs.count(1)
                gap = arb(1+2*positive)/d
                if d % 2 == 0:
                    for j, sign in enumerate(signs):
                        assert sign*signs[(j+d//2) % d] == signs[2*j % d]
                        identities += 1
                    assert 2*(1+2*positive) >= d
                else:
                    double = [int(value) for value in symbol[::n//(2*d)]]
                    assert double[::2] == signs
                    for j, sign in enumerate(double):
                        assert sign*double[(j+d) % (2*d)] == double[2*j % (2*d)]
                        identities += 1
                    overlap = sum(signs[j] == signs[2*j % d] == 1 for j in range(1, d))
                    twisted = sum((1 if j % 2 else -1)*value for j, value in enumerate(double))
                    assert twisted == 2*d-2+double[d]-6*positive+4*overlap
                    assert twisted**2 <= q
                    lower = (2*d+1+double[d]+4*overlap-arb(q).sqrt())/(3*d)
                    assert lower-gap < tolerance
                normalized_kernel = acb.dft(signs)[0].real/d
                error = 1+normalized_kernel-gap
                assert error.contains(0) and abs(error) < tolerance
                checked[f"{kind}_forward"] += 1
    for r in (13, 41, 101):
        symbol = control["square_symbol"](r)
        n = len(symbol)
        subfield_order = r-1
        norm_one_half_order = (r+1)//2
        subfield = [int(value) for value in symbol[::n//subfield_order]]
        half_torus = [int(value) for value in symbol[::n//norm_one_half_order]]
        assert subfield == [0]+[1]*(subfield_order-1)
        assert half_torus == [0]+[-1]*(norm_one_half_order-1)
        assert r % 4 == 1
        assert n//norm_one_half_order == r-1
        print(f"square {r}^2: reverse critical subfield and forward doubled-size half-torus")
    print(f"{checked}, {identities} exact doubling identities")

    def squared_magnitude(value):
        return value.real*value.real+value.imag*value.imag

    for q, symbol, orders in ((181, control["prime_symbol"](181), (5, 6)),
                              (169, control["square_symbol"](13), (3, 4))):
        n = len(symbol)
        supports = [set(range(offset, n, n//order)) for offset, order in enumerate(orders)]
        means = [acb.dft([1 if j in sites else 0 for j in range(n)]) for sites in supports]
        first, second = orders
        normalization = arb(first*second).sqrt()
        cross = sum(((a.conjugate()*b).real*int(sign)
                     for a, b, sign in zip(*means, symbol, strict=True)), zero)/(n*normalization)
        assert abs(cross)-arb(gcd(first, second))/normalization < tolerance
        for m, sites, mean in zip(orders, supports, means, strict=True):
            f = [j % 7+1 if j in sites else 0 for j in range(n)]
            transformed = acb.dft(f)
            positive = 2*sum((squared_magnitude(value)
                              for value, sign in zip(transformed, symbol, strict=True)
                              if sign == 1), zero)/n
            kappa = sum((squared_magnitude(value)*int(sign)
                         for value, sign in zip(mean, symbol, strict=True)), zero)/(m*n)
            density = arb(m)*arb(q).sqrt()/n
            lower = (1+kappa-arb(m)/n)/(1+kappa+density)*sum(value**2 for value in f)
            assert lower-positive < tolerance
    print("Two mixed-coset cross bounds and four uneven-depth cone bounds checked with Arb")


def forward_square_hinge(control, r):
    import numpy as np

    cyclic = run_path("research/paley-219-mass-trajectory-run.py")["cyclic"]
    symbol = control["square_symbol"](r)
    multiplicity, K, application_error = cyclic(symbol)
    n = len(symbol)
    T = control["window"](n)
    a, b = isqrt(T), 4*T
    x = np.zeros(len(multiplicity))
    y = np.zeros(len(multiplicity))
    occupation = np.zeros(len(multiplicity))
    floor = np.full(len(multiplicity), 1/(n*T))
    floor[0] = 1
    scale = 2*np.sqrt(floor)
    visited = np.zeros(len(multiplicity), dtype=bool)
    for t in range(b):
        if t == a:
            prefix = x.copy()
        phi_x = np.abs(x)
        phi_x[0] = np.hypot(x[0], 2)
        phi_y = np.hypot(y, scale)
        if t > a:
            occupation += control["R296"]["warm_positive"](y, phi_y, floor)
            visited |= x > 0
        x = (x+K(phi_x))/2
        y = (y+K(phi_y))/2
    theta = (b-a)/(200*sqrt(n))
    hinge = np.maximum(-x-np.abs(prefix)-occupation-theta, 0)
    hinge[0] = 0
    S = hinge > 0
    h = sqrt(float(np.dot(multiplicity, hinge**2)))
    energy = float(np.dot(multiplicity, x**2))
    print(f"square {r}^2 forward T={T} H/N={h/T**0.25:.12g} "
          f"E/sqrt(T)={energy/sqrt(T):.12g} receivers={int(multiplicity[S].sum())} "
          f"receiving_labels_with_cold_positives={int(multiplicity[S & visited].sum())} "
          f"operator_comparison_error={application_error:.3g}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--forward-square", type=int, nargs="+")
    inputs = parser.parse_args()
    control = run_path("coordination/drafts/round-296-square-order-control-check.py")
    if inputs.forward_square is None:
        check_cosets(control)
    else:
        for base in inputs.forward_square:
            forward_square_hinge(control, base)
