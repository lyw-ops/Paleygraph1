"""Replay the warm probe correction and one shared exterior-price upper test."""

from runpy import run_path

from flint import arb, ctx


CONTACT = run_path("coordination/drafts/round-296-warm-bank-block-contact-budget-check.py")
ZERO, ONE = CONTACT["ZERO"], CONTACT["ONE"]
equal, at_most = CONTACT["equal"], CONTACT["at_most"]


def check(case):
    n, T, b, K, dot, x, y = (case[key] for key in ("n", "T", "b", "K", "dot", "x", "z"))
    f = ONE/(n*T)
    root_n = arb(n).sqrt()
    cold = CONTACT["trace"](x, b, ZERO, root_n)
    warm = CONTACT["trace"](y, b, f, root_n)
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())

    def sector(row, sign):
        average = sum(row, ZERO)/n
        return [(value+sign*kvalue-average)/2
                for value, kvalue in zip(row, K(row), strict=True)]

    q0 = sector([ONE]+[ZERO]*(n-1), -1)

    def anchored(row):
        negative = sector(row, -1)
        return [value-negative[0]*marked/q0[0] for value, marked in zip(negative, q0, strict=True)]

    frequency = next(j for j in range(1, n//2) if case["symbol"][j] == -1)
    g = anchored([(2*arb.pi()*(frequency*i % n)/n).cos()/root_n for i in range(n)])
    changed = {s: g.copy() for s in range(lo, hi)}
    candidate = [i for i in range(1, n) if i not in case["S"] and g[i] < ZERO]
    l = hi-12
    blocks = [range(l, l+7), range(l+3, l+10)]
    max_lag = 6
    budget = ZERO
    for lag in range(-max_lag, max_lag+1):
        left, right = max(l, l-lag), min(hi, hi-lag)
        contact, _ = CONTACT["losses"](cold, warm, x, y, left, right, lag, (n-1)*f, dot)
        budget += 2*contact/7

    reciprocal = ZERO
    correction = ZERO
    bulk_total = ZERO
    D = arb(2)
    for block in blocks:
        weights = {s: ONE-arb(abs(s-block.start-3))/3 for s in block}
        mass = {i: sum((cold[s][1][i] for s in block), ZERO)/len(block) for i in candidate}
        sites = sorted(candidate, key=lambda i: mass[i].mid(), reverse=True)[:2]
        d = [mass[i] if i in sites else ZERO for i in range(n)]
        c = [sum((weights[s]*warm[s][1][i] for s in block), ZERO)/len(block)
             if i in sites else ZERO for i in range(n)]
        reciprocal += sum((d[i]*warm[s][0][i] for s in block for i in sites), ZERO)
        gram_c = anchored(c)
        amounts = [(D*d[i]).min(abs(gram_c[i])/2) if i in sites else ZERO for i in range(n)]
        capacity = sum((amounts[i]*abs(gram_c[i]) for i in sites), ZERO)
        a = -dot(g, c)
        assert a > ZERO and capacity > ZERO
        scale = ONE.min(a/capacity)
        eta = [-scale*amounts[i]*(ONE if gram_c[i] > ZERO else -ONE)
               if i in sites else ZERO for i in range(n)]
        for i in sites:
            assert gram_c[i] > ZERO or gram_c[i] < ZERO
            at_most(abs(eta[i]), D*d[i])
        p = anchored(eta)
        gamma = dot(q0, eta)/q0[0]
        v = [value-gamma if i == 0 else value for i, value in enumerate(eta)]
        p_plus = sector(v, 1)

        equal(p[0], ZERO)
        equal(dot([u-z for u, z in zip(g, p, strict=True)], c), -(a-capacity).nonnegative_part())
        bulk = ZERO
        for s, weight in weights.items():
            changed[s] = [value-weight*part for value, part in zip(changed[s], p, strict=True)]
            dA = [a1-a0 for a1, a0 in zip(warm[s][0], warm[s-1][0], strict=True)]
            curvature = [y1-y0-(y0-y_prev)
                         for y1, y0, y_prev in zip(y[s+1], y[s], y[s-1], strict=True)]
            mean_change = warm[s][2]-warm[s-1][2]
            paired = dot(p, warm[s][1])
            equal(paired, dot(eta, dA)-gamma*dA[0]-dot(p_plus, curvature)
                  -mean_change*sum(v, ZERO)/root_n)
            bulk += weight*dot(eta, dA)
            correction += weight*paired
        bulk_by_parts = sum(((weights[s]-weights.get(s+1, ZERO))*dot(eta, warm[s][0])
                             for s in block), ZERO)
        equal(bulk, bulk_by_parts)
        bulk_total += abs(bulk)
    at_most(reciprocal, budget)
    at_most(bulk_total, D*reciprocal/3)
    warm_bank = sum((dot(g, warm[s][1]) for s in range(lo, hi)), ZERO)
    corrected = sum((dot(changed[s], warm[s][1]) for s in range(lo, hi)), ZERO)
    equal(warm_bank, corrected+correction)

    # Use the true nonzero receiver price in the joint off-mark certificate.
    beta = dot(case["v"], case["beta"])
    receiver_occupation = sum((dot(case["v"], warm[s][1]) for s in range(lo, hi)), ZERO)
    at_most(beta, receiver_occupation)
    contact, _ = CONTACT["losses"](cold, warm, x, y, lo, hi, 0, (n-1)*f, dot)
    multiplier, mass_multiplier = ONE/16, ONE/64
    support = multiplier*contact
    for s in range(lo, hi):
        support += mass_multiplier*sum(warm[s][1][1:], ZERO)
        for i in range(1, n):
            z = warm[s][1][i]
            assert z > ZERO
            lower, upper = (z/2).lower(), (2*z).upper()
            linear = (changed[s][i]-case["v"][i]-mass_multiplier-multiplier*cold[s][0][i]).upper()
            reciprocal_weight = (f*multiplier*cold[s][1][i]).lower()
            if reciprocal_weight < ZERO:
                reciprocal_weight = ZERO
            if linear < ZERO:
                best = (reciprocal_weight/(-linear)).sqrt().max(lower).min(upper)
            else:
                assert linear >= ZERO
                best = upper
            support += linear*best-reciprocal_weight/best
    linear_readout = corrected-receiver_occupation
    at_most(linear_readout, support)
    at_most(warm_bank-beta, support+correction+(receiver_occupation-beta))
    print(f"p={case['p']} clocks=[{lo},{hi}) warm correction={correction.str(9)}",
          f"reciprocal contact={reciprocal.str(9)} price={beta.str(9)}",
          f"price replacement error={(receiver_occupation-beta).str(9)}",
          f"joint linear readout={linear_readout.str(9)} upper={support.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((97, 4), (2069, 11)):
        check(setup(dict(p=prime, T=T, eta="1/200")))
