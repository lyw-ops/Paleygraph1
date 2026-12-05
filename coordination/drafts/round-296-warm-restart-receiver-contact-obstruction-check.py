"""Replay the scalar and hinge-capped contact obstructions in Arb."""

from runpy import run_path

from flint import arb, ctx


RESTART = run_path("coordination/drafts/round-296-warm-bank-chronological-price-support-check.py")
ZERO, ONE, add, activation, trace, equal, at_most = (
    RESTART[key] for key in ("ZERO", "ONE", "add", "activation", "trace", "equal", "at_most")
)


def check(case):
    n, T, b, K, x, y, v, sites = (case[key] for key in ("n", "T", "b", "K", "x", "z", "v", "S"))
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())
    f, root_n = ONE/(n*T), arb(n).sqrt()
    budget = lo*(n-1)*f
    bulk_per_row = (hi-lo)*f
    bulk_receiver = bulk_per_row*len(sites)
    assert sites and budget > bulk_receiver
    restarted = [x[lo]]
    for _ in range(lo, hi):
        row = restarted[-1]
        restarted.append([value/2 for value in add(row, K(activation(row, f)))])
    w = [fs[1] for fs in trace(restarted, hi-lo, f, root_n)]
    warm = [fs[1] for fs in trace(y, b, f, root_n)]
    W = {i: sum((row[i] for row in w), ZERO) for i in sites}
    U = {i: -x[b][i]-abs(x[lo-1][i])-case["theta"]-case["gap"][i] for i in sites}
    for i in sites:
        equal(U[i], sum((row[i] for row in warm[lo:b]), ZERO))
        assert U[i] > ZERO
        at_most(sum((row[i] for row in warm[lo:hi]), ZERO), U[i])

    price = sum((v[i]*W[i] for i in sites), ZERO)
    assert price > ZERO
    lower_bound = (ONE-bulk_receiver/budget)*price
    for k in range(-12, 5):
        t = price*bulk_receiver/budget**2*arb(2)**k
        root = (t*f).sqrt()
        bound = t*budget
        for row in w:
            for i in sites:
                a = v[i]*row[i]
                difference = a/((t*f+a).sqrt()+root)
                bound += difference*difference
        at_most(lower_bound, bound)

    def witness(factors):
        contact = ZERO
        for row in w:
            for i in sites:
                reference = row[i]
                scaled = reference*factors[i]
                change = scaled-reference
                contact += f*change*change/(scaled*reference)
        at_most(contact, budget)
        drop = sum((v[i]*W[i]*(ONE-factors[i]) for i in sites), ZERO)
        return contact, drop

    scale = bulk_receiver/(budget+bulk_receiver)
    contact, drop = witness({i: scale for i in sites})
    equal(contact, budget**2/(budget+bulk_receiver))
    equal(drop/price, budget/(budget+bulk_receiver))

    k = {i: (W[i]/U[i]-ONE).nonnegative_part() for i in sites}
    cap_cost = bulk_per_row*sum(k.values(), ZERO)
    assert cap_cost < budget
    lam = (budget-cap_cost)/bulk_receiver
    row_scales = {i: ONE/(ONE+lam.max(k[i])) for i in sites}
    for i in sites:
        at_most(row_scales[i]*W[i], U[i])
    capped_contact, capped_drop = witness(row_scales)
    at_most(lam*price/(ONE+lam), capped_drop)
    exterior = set(range(1, n)).difference(sites)
    extra_contact = ZERO
    for s, row in zip(range(lo, hi), w, strict=True):
        mass = sum(warm[s][1:], ZERO)
        kept = sum((row[i]*row_scales[i] for i in sites), ZERO)
        available = sum((row[i] for i in exterior), ZERO)
        factor = (mass-kept)/available
        assert factor > ZERO
        restored_mass = kept+sum((factor*row[i] for i in exterior), ZERO)
        equal(restored_mass, mass)
        additional = sum((f*(factor*row[i]-row[i])**2/(factor*row[i]**2) for i in exterior), ZERO)
        equal(additional, len(exterior)*f*(factor-ONE)**2/factor)
        extra_contact += additional
    at_most(capped_contact+extra_contact, budget)
    print(f"p={case['p']} I=[{lo},{hi}) receivers={len(sites)}",
          f"B/D0={(bulk_receiver/budget).str(9)} Ccap/D0={(cap_cost/budget).str(9)}",
          f"restart price={price.str(9)} capped drop fraction={(capped_drop/price).str(9)}",
          f"capped contact/D0={(capped_contact/budget).str(9)}",
          f"first-mass restoration/D0={(extra_contact/budget).str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((97, 4), (2069, 11)):
        check(setup(dict(p=prime, T=T, eta="1/200")))
