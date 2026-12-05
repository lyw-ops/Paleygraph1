"""Replay the shared square moment on genuine warm trajectories."""

from runpy import run_path

from flint import acb, arb, ctx


BAND = run_path("coordination/drafts/round-296-warm-bank-fejer-occupation-transfer-check.py")
CONTACT = run_path("coordination/drafts/round-296-warm-bank-block-contact-budget-check.py")
ZERO, ONE = CONTACT["ZERO"], CONTACT["ONE"]
at_most, equal = CONTACT["at_most"], CONTACT["equal"]


def sector_projection(values, symbol, sign):
    transform = acb.dft(values)
    restricted = [coef if eigenvalue == sign else acb(0)
                  for coef, eigenvalue in zip(transform, symbol, strict=True)]
    return [coef.real for coef in acb.dft(restricted, inverse=True)]


def replay(case, probe, label, positive_square_expected):
    n, T, b, a, G = (case[key] for key in ("n", "T", "b", "a", "G"))
    y, dot, symbol = (case[key] for key in ("z", "dot", "symbol"))
    floor = ONE/(n*T)
    l, r = a+1, b-int((arb(a)/G).floor().unique_fmpz())
    trace = CONTACT["trace"](y, b, floor, arb(n).sqrt())
    occupation = [sum(column, ZERO) for column in zip(*(trace[s][1] for s in range(l, r)), strict=True)]
    delta = BAND["sub"](y[r], y[l])
    excluded = {0, *case["S"]}
    omitted = sum((occupation[i] for i in excluded), ZERO)

    for actual, component in zip(probe, sector_projection(probe, symbol, -1), strict=True):
        equal(actual, component)
    square = [value**2 for value in probe]
    positive_square = sector_projection(square, symbol, 1)
    if positive_square_expected:
        assert dot(positive_square, positive_square).lower() > ZERO
    else:
        for component in positive_square:
            equal(component, ZERO)
    mean_part = sum(occupation, ZERO)*sum(square, ZERO)/n
    positive_coupling = dot(positive_square, occupation)
    cap = max(abs(value).upper() for value in probe)
    assert cap > ZERO

    works = {}
    for sign in (-1, 1):
        weight = [s+sign*cap*g for s, g in zip(square, probe, strict=True)]
        drift = dot(sector_projection(weight, symbol, -1), delta)
        lower = (mean_part+positive_coupling-drift)/(2*cap)-cap*omitted
        symmetric_part = sum(((sign*g).nonnegative_part()*mass
                              for i, (g, mass) in enumerate(zip(probe, occupation, strict=True))
                              if i not in excluded), ZERO)
        equal(dot(weight, occupation), mean_part+positive_coupling-drift)
        at_most(lower, symmetric_part)
        works[sign] = symmetric_part
        print(label, f"sign={sign:+d}", "measured work", symmetric_part.str(12),
              "square-moment lower", lower.str(12))

    omitted_pairing = sum((probe[i]*occupation[i] for i in excluded), ZERO)
    equal(works[1]-works[-1], -dot(probe, delta)-omitted_pairing)
    at_most(abs(works[1]-works[-1]), BAND["norm"](probe)*BAND["norm"](delta)+cap*omitted)
    print(label, "square constant", mean_part.str(12), "positive-sector coupling", positive_coupling.str(12),
          "signed difference", (works[1]-works[-1]).str(12))
    return sum(occupation, ZERO)


def check_static_pair(case, probe, total_mass):
    n, T, dot, symbol = (case[key] for key in ("n", "T", "dot", "symbol"))
    length = BAND["norm"](probe)
    scale = arb(T).sqrt().sqrt()/(4*length)
    square = [value**2 for value in probe]
    absolute = [abs(value) for value in probe]
    first, second = ([total_mass/n+sign*scale*g for g in probe] for sign in (1, -1))
    for field, sign in ((first, 1), (second, -1)):
        assert min(value.lower() for value in field) > ZERO
        equal(sum(field, ZERO), total_mass)
        for component in sector_projection(field, symbol, 1):
            equal(component, ZERO)
        for component, source in zip(sector_projection(field, symbol, -1), probe, strict=True):
            equal(component, sign*scale*source)
        equal(dot(probe, field), sign*scale*length**2)
    equal(dot(square, first), dot(square, second))
    equal(dot(absolute, first), dot(absolute, second))
    print("static pair on genuine symbol", "equal square moment", dot(square, first).str(12),
          "signed spreads", dot(probe, first).str(12), dot(probe, second).str(12))


def negative_band_cases(case):
    q, root, center = 8, 47, 3
    n, p = case["n"], case["p"]
    base = pow(case["gen"], (p-1)//q, p)
    power = next(k for k in range(1, q) if pow(base, k, p) == root)
    _, signs = BAND["fold"](case, q, root)
    assert signs[1] == signs[2] == -1
    phases = [2*arb.pi()*((power*i) % q-center)/q for i in range(n)]
    scale = (arb(q)/n).sqrt()
    single = [-scale*phase.cos() for phase in phases]
    total_mass = replay(case, single, "p=97 fundamental", False)
    check_static_pair(case, single, total_mass)
    double = [g+scale*(2*phase).cos()/3 for phase, g in zip(phases, single, strict=True)]
    replay(case, double, "p=97 two harmonics", signs[3] == 1 or signs[4] == 1)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    negative_band_cases(setup(dict(p=97, T=4, eta="1/200")))
