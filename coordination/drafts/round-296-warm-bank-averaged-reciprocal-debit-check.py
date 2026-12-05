"""Check the reciprocal identity and the signed debit from genuine block averages."""

from runpy import run_path

from flint import arb, ctx


CONTACT = run_path("coordination/drafts/round-296-warm-bank-block-contact-budget-check.py")
ZERO, ONE = CONTACT["ZERO"], CONTACT["ONE"]
at_most, equal = CONTACT["at_most"], CONTACT["equal"]


def verify(case):
    n, T, b, x, y, dot = (case[key] for key in ("n", "T", "b", "x", "z", "dot"))
    q, center = 8, 3
    power = next(k for k in range(1, q) if pow(case["gen"], k*(case["p"]-1)//q, case["p"]) == 47)
    assert case["symbol"][power*(n//q)] == -1
    sites = [i for i in range(1, n)
             if (power*i) % q in (2, 3, 4) and i not in case["S"]]
    root_n = arb(n).sqrt()
    f = ONE/(n*T)
    cold = CONTACT["trace"](x, b, ZERO, root_n)
    warm = CONTACT["trace"](y, b, f, root_n)
    weights = {i: (arb(q)/n).sqrt()*(2*arb.pi()*((power*i) % q-center)/q).cos()
               for i in sites}
    eta = (arb(q)/n).sqrt()/2
    for weight in weights.values():
        at_most(eta, weight)
    left, right = 3, 15
    actual_debit = sum((weights[i]*warm[s][1][i] for s in range(left, right)
                        for i in sites), ZERO)
    raw_root = sum(((weights[i]*cold[s][1][i]).nonnegative_part().sqrt()
                    for s in range(left, right) for i in sites), ZERO)

    for width in (1, 3, 6):
        cross_budget = cold_budget = ZERO
        for lag in range(1-width, width):
            lo, hi = max(left, left-lag), min(right, right-lag)
            cross, _ = CONTACT["losses"](cold, warm, x, y, lo, hi, lag, (n-1)*f, dot)
            same, _ = CONTACT["losses"](cold, cold, x, x, lo, hi, lag, ZERO, dot)
            cross_budget += cross/width
            cold_budget += same/width
        linear = reciprocal = loss = simplified = products = root_sum = ZERO
        total_c = outside_mass = clipped = ZERO
        inside_count = 0
        a, rho = ONE/2, ONE/4
        cutoff, negative_cap = a*f.sqrt(), rho/root_n
        cold_cap = ONE/root_n
        for start in range(left, right, width):
            block = range(start, start+width)
            for i in sites:
                positive = sum((cold[s][1][i] for s in block), ZERO).nonnegative_part()/width
                negative = sum((cold[s][0][i] for s in block), ZERO).nonnegative_part()/width
                entries = [warm[s][1][i] for s in block]
                mean = sum(entries, ZERO)/width
                inverse = sum((ONE/value for value in entries), ZERO)/width
                variation = sum(((value-mean)*(value-mean)/value
                                 for value in entries), ZERO)/(width*mean*mean)
                equal(inverse, 1/mean+variation)
                total_c += width*weights[i]*mean
                linear += width*negative*mean
                products += width*positive*negative
                reciprocal += width*f*positive*inverse
                simplified += width*f*positive/mean
                loss += width*f*positive*variation
                root_sum += width*(weights[i]*positive).nonnegative_part().sqrt()
                clipped += width*positive.min(cold_cap)
                if mean < cutoff or negative > negative_cap:
                    outside_mass += width*positive
                else:
                    assert mean >= cutoff and negative <= negative_cap
                    inside_count += width
        equal(total_c, actual_debit)
        equal(reciprocal, simplified+loss)
        at_most(linear+reciprocal, cross_budget)
        at_most(products, cold_budget)
        at_most(raw_root, root_sum)
        lower = f*root_sum**2/(cross_budget-linear-loss)
        at_most(lower, actual_debit)
        at_most(f*eta*clipped**2/(cold_cap*cross_budget), lower)
        at_most(inside_count*eta*cutoff, actual_debit)
        at_most(outside_mass, a*cross_budget/f.sqrt()+root_n*cold_budget/rho)
        print(f"p={case['p']} width={width} cold root gain={(root_sum/raw_root).str(9)}",
              f"warm variation cost={loss.str(9)} debit lower={lower.str(9)}",
              f"actual debit={actual_debit.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    verify(setup(dict(p=97, T=4, eta="1/200")))
