"""Check the cold tail and warm debit on a genuine negative-band control."""

from runpy import run_path

from flint import arb, ctx


BAND = run_path("coordination/drafts/round-296-warm-bank-fejer-occupation-transfer-check.py")
CONTACT = run_path("coordination/drafts/round-296-warm-bank-block-contact-budget-check.py")
ZERO, ONE = CONTACT["ZERO"], CONTACT["ONE"]
at_most, equal = CONTACT["at_most"], CONTACT["equal"]


def check_negative_neighborhood(case):
    q, width, center, radius = 8, 3, 3, 1
    n, b, T, G = (case[key] for key in ("n", "b", "T", "G"))
    x, y, dot = (case[key] for key in ("x", "z", "dot"))
    floor = ONE/(n*T)
    cold = CONTACT["trace"](x, b, ZERO, arb(n).sqrt())
    warm = CONTACT["trace"](y, b, floor, arb(n).sqrt())
    m = b-int((arb(case["a"])/G).floor().unique_fmpz())
    l, r = case["a"]+1, m-1
    J = range(l, r)
    h = len(J)
    charged = CONTACT["prices"](case, range(l, m))
    contact, _ = CONTACT["losses"](cold, warm, x, y, l, r, 0, (n-1)*floor, dot)
    mark = sum((cold[s][0][0]*warm[s][1][0]+cold[s][1][0]*warm[s][0][0]-2
                for s in J), ZERO)
    price = sum((dot(cold[s][0], charged[s]) for s in J), ZERO)
    budget = contact-mark-price
    assert budget.lower() > ZERO

    root = 47
    groups, signs = BAND["fold"](case, q, root)
    assert all(signs[u] == -1 for u in range(q) if 0 < min(u, q-u) < width)
    kernel, _, band = BAND["fejer"](q, width)
    mean = BAND["mean"]([groups(cold[s][1]) for s in J])
    drift = band(groups(BAND["sub"](x[r], x[l])))
    smooth = band(mean)
    for average, delta in zip(smooth, drift, strict=True):
        equal(average, sum(mean, ZERO)/q-delta/h)

    base = pow(case["gen"], (case["p"]-1)//q, case["p"])
    power = next(k for k in range(1, q) if pow(base, k, case["p"]) == root)
    neighborhood = {(center+j) % q for j in range(-radius, radius+1)}
    sites = [i for i in range(1, n) if (power*i) % q in neighborhood and i not in case["S"]]
    assert 0 not in neighborhood and sites
    mass = sum((cold[s][1][i] for s in J for i in sites), ZERO)
    equal(mass, h*arb(n//q).sqrt()*sum((mean[c] for c in neighborhood), ZERO))
    tail_weight = sum((k for j, k in enumerate(kernel) if min(j, q-j) > radius), ZERO)
    peak = max(value.upper() for value in smooth)/kernel[0]
    class_floor = (smooth[center]-tail_weight*peak)/kernel[0]
    certified_mass = h*arb(n//q).sqrt()*class_floor
    assert certified_mass.lower() > ZERO
    at_most(certified_mass, mass)

    scale = (arb(q)/n).sqrt()
    g = [-scale*(2*arb.pi()*((power*i) % q-center)/q).cos() for i in range(n)]
    eta = scale/2
    for i in sites:
        at_most(eta, -g[i])
    actual = sum((-g[i]*warm[s][1][i] for s in J for i in sites), ZERO)
    actual_contact = sum((cold[s][1][i]*warm[s][0][i] for s in J for i in sites), ZERO)
    at_most(actual_contact, budget)
    exact_roots = sum(((cold[s][1][i]).nonnegative_part().sqrt()
                      for s in J for i in sites), ZERO)
    root_debit = floor*eta*exact_roots**2/budget
    at_most(root_debit, actual)
    print(f"p={case['p']} q={q} interval=[{l},{r}) sites={len(sites)}",
          "cold mass", mass.str(12), "Fejer mass floor", certified_mass.str(12),
          "reciprocal cap", budget.str(12), "actual negative work", actual.str(12))
    for A in (arb(1)/2, ONE, arb(2)):
        u = A/arb(n).sqrt()
        tail = sum(((cold[s][1][i]-u).nonnegative_part() for s in J for i in sites), ZERO)
        clipped = sum((cold[s][1][i].min(u) for s in J for i in sites), ZERO)
        equal(mass-tail, clipped)
        lower = floor*eta*clipped**2/(budget*u)
        at_most(lower, root_debit)
        normalized_floor = q*certified_mass/(h*arb(n).sqrt())
        bracket = (normalized_floor-q*tail/(h*arb(n).sqrt())).nonnegative_part()
        class_lower = (eta/scale)*h**2*bracket**2/(budget*T*A*arb(q).sqrt()*q)
        equal(class_lower, floor*eta*(certified_mass-tail).nonnegative_part()**2/(budget*u))
        at_most(class_lower, lower)
        print("cap multiplier", A.str(5), "cold tail", tail.str(12),
              "truncated-mass debit", lower.str(12), "Fejer debit", class_lower.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    check_negative_neighborhood(setup(dict(p=97, T=4, eta="1/200")))
