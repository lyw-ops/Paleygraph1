"""Replay the reciprocal support bound against the original physical price."""

from runpy import run_path

from flint import arb, ctx


CONTACT = run_path("coordination/drafts/round-296-warm-bank-block-contact-budget-check.py")
EXTENSION = run_path("coordination/drafts/round-296-priced-receiver-positive-sector-extension-check.py")
ZERO, ONE = CONTACT["ZERO"], CONTACT["ONE"]
equal, at_most, trace, losses = (CONTACT[key] for key in ("equal", "at_most", "trace", "losses"))
sector = EXTENSION["sector"]


def scalar_bound(probe, weight, mass, budget, kappa):
    root_sum = sum((q*(kappa-w).nonnegative_part().sqrt()
                    for w, q in zip(probe, weight, strict=True)), ZERO)
    return kappa*mass-root_sum**2/budget


def support_bracket(probe, weight, mass, budget, peak):
    def fitted(kappa):
        roots = [(kappa-w).sqrt() for w in probe]
        total = sum((q*root for q, root in zip(weight, roots, strict=True)), ZERO)
        coefficients = [total*q/(budget*root) for q, root in zip(weight, roots, strict=True)]
        return coefficients, sum(coefficients, ZERO)

    left, right = peak, peak+16
    assert fitted(right)[1] < mass
    for _ in range(55):
        middle = (left+right)/2
        if fitted(middle)[1] < mass:
            right = middle
        else:
            left = middle
    base, fitted_mass = fitted(right)
    remainder = mass-fitted_mass
    assert remainder.lower() > ZERO
    chosen = max(range(len(probe)), key=lambda j: float(probe[j].mid()))
    witness = sum((w*c for w, c in zip(probe, base, strict=True)), ZERO)+remainder*probe[chosen]
    upper = scalar_bound(probe, weight, mass, budget, right)
    equal(upper-witness, (right-probe[chosen])*remainder)
    assert (upper-witness).upper() < arb("1e-9")
    return witness, upper


def exact_models():
    probe, occupation = [ONE, ZERO], [arb(2), ONE]
    mass = sum(occupation, ZERO)
    work = sum((w*c for w, c in zip(probe, occupation, strict=True)), ZERO)
    for weight, kappa in (([ONE, ONE], arb(4)/3), ([ZERO, ONE], ONE)):
        budget = sum((q*q/c for q, c in zip(weight, occupation, strict=True)), ZERO)
        equal(scalar_bound(probe, weight, mass, budget, kappa), work)


def replay(case):
    n, T, a, b, x, y, dot, K = (case[key] for key in ("n", "T", "a", "b", "x", "z", "dot", "K"))
    sites = set(case["S"])
    exterior = [i for i in range(1, n) if i not in sites]
    l = a+1
    clocks = range(l, b)
    floor = ONE/(n*T)
    cold = trace(x, b, ZERO, arb(n).sqrt())
    warm = trace(y, b, floor, arb(n).sqrt())
    charged = CONTACT["prices"](case, clocks)
    contact, _ = losses(cold, warm, x, y, l, b, 0, (n-1)*floor, dot)
    mark = sum((cold[s][0][0]*warm[s][1][0]+cold[s][1][0]*warm[s][0][0]-2
                for s in clocks), ZERO)
    paid = sum((dot(cold[s][0], charged[s]) for s in clocks), ZERO)
    budget = contact-mark-paid
    assert budget.lower() > ZERO

    H = [sum((warm[s][1][i] for s in clocks), ZERO) for i in range(n)]
    q = [floor.sqrt()*sum((cold[s][1][i].nonnegative_part().sqrt() for s in clocks), ZERO)
         for i in exterior]
    aggregate = sum((weight**2/H[i] for i, weight in zip(exterior, q, strict=True)), ZERO)
    reciprocal = sum((cold[s][1][i]*warm[s][0][i] for i in exterior for s in clocks), ZERO)
    at_most(aggregate, reciprocal)
    at_most(reciprocal, budget)

    v = case["v"]
    p = [f-u for f, u in zip(v, sector(v, -1, K), strict=True)]
    probe = [-p[i] for i in exterior]
    observation = sum((w*H[i] for i, w in zip(exterior, probe, strict=True)), ZERO)
    mass = sum((H[i] for i in exterior), ZERO)
    peak = max(w.upper() for w in probe)
    baseline = peak*mass
    at_peak = scalar_bound(probe, q, mass, budget, peak)
    assert (baseline-at_peak).lower() > ZERO
    tests = [peak, *(peak+arb(2)**k for k in range(-16, 5))]
    controls = [scalar_bound(probe, q, mass, budget, kappa) for kappa in tests]
    for upper in controls:
        at_most(observation, upper)
    witness, best = support_bracket(probe, q, mass, budget, peak)
    at_most(observation, best)

    dx = [after-before for after, before in zip(x[b], x[l], strict=True)]
    cross = [after-before-delta for after, before, delta in zip(y[b], y[l], dx, strict=True)]
    plus_dx, minus_cross = sector(dx, 1, K), sector(cross, -1, K)
    error = sum((v[i]*(-x[l][i]-abs(x[a][i])-plus_dx[i]+minus_cross[i]) for i in sites), ZERO)
    charged_receiver = sum((p[i]*H[i] for i in sites), ZERO)
    threshold = case["theta"]*sum(v, ZERO)
    full_price = threshold+charged_receiver+p[0]*H[0]-error
    equal(case["H"], observation-full_price)
    at_most(case["H"], best-full_price)
    assert (witness-full_price).lower() > ZERO
    print(f"p={case['p']} rows={len(sites)}", "contact cap", budget.str(11),
          "collapsed reciprocal cost", aggregate.str(11), "priced exterior observation", observation.str(11),
          "single-site upper", baseline.str(11), "contact-aware upper", best.str(11),
          "priced hinge witness", (witness-full_price).str(11),
          "support bracket width", (best-witness).upper().str(5))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    exact_models()
    replay(setup(dict(p=389, T=6, eta="1/200")))
    replay(setup(dict(p=2069, T=11, eta="1/200")))
