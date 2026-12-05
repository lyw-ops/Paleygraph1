"""Replay the anchored negative probe and its signed cold phase correction."""

from runpy import run_path

from flint import arb, arb_mat, ctx


CONTACT = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
ZERO, ONE = CONTACT["ZERO"], CONTACT["ONE"]
equal = CONTACT["equal"]


def verify(case):
    n, K, dot, x = (case[key] for key in ("n", "K", "dot", "x"))
    cold = CONTACT["trace"](x, case["b"], ZERO, arb(n).sqrt())

    def projection(row, sign):
        mean = sum(row, ZERO)/n
        return [(part+sign*image-mean)/2
                for part, image in zip(row, K(row), strict=True)]

    def basis(i):
        return [ONE if j == i else ZERO for j in range(n)]

    q0 = projection(basis(0), -1)
    frequency = next(j for j in range(1, n//2) if case["symbol"][j] == -1)
    g = [(2*arb.pi()*((frequency*i) % n)/n).cos()/arb(n).sqrt() for i in range(n)]
    g_star = [value-g[0]*column/q0[0] for value, column in zip(g, q0, strict=True)]
    equal(g_star[0], ZERO)
    for value, image in zip(g_star, projection(g_star, -1), strict=True):
        equal(value, image)

    lo, hi = 3, 15
    velocity = [[b-a for a, b in zip(x[s], x[s+1], strict=True)] for s in range(2, hi)]
    weight_numerators = {s: 0 for s in range(lo, hi)}
    removed = ZERO
    exterior = ZERO
    for block_index, start in enumerate((3, 6)):
        block = range(start, start+7)
        numerators = {s: 3-abs(s-start-3) for s in block}
        weights = {s: arb(value)/3 for s, value in numerators.items()}
        for s, value in numerators.items():
            weight_numerators[s] += value

        candidates = [i for i in range(1, n) if g[i] < ZERO and i not in case["S"]]
        ranked = sorted(candidates, key=lambda i: sum(cold[s][1][i].mid() for s in block),
                        reverse=True)
        sites = tuple(sorted(ranked[block_index:block_index+2]))
        cols = []
        for i in sites:
            col = projection(basis(i), -1)
            cols.append([value-col[0]*marked/q0[0]
                         for value, marked in zip(col, q0, strict=True)])
        gram = arb_mat([[col[i] for col in cols] for i in sites])
        target = arb_mat([[g_star[i]] for i in sites])
        coefficients = gram.solve(target)
        trace = gram[0, 0]+gram[1, 1]
        gap = ((gram[0, 0]-gram[1, 1])*(gram[0, 0]-gram[1, 1])
               +4*gram[0, 1]*gram[1, 0]).sqrt()
        high, low = (trace+gap)/2, (trace-gap)/2
        assert high > low and low > ZERO
        high_column = (gram*target-low*target)/gap
        cutoff_coefficients = high_column/high
        for row, i in enumerate(sites):
            represented = sum((col[i]*cutoff_coefficients[j, 0]
                               for j, col in enumerate(cols)), ZERO)
            equal(g_star[i]-represented, target[row, 0]-high_column[row, 0])
        # The residual is exactly in the lower eigenspace.
        low_column = target-high_column
        residual = gram*low_column-low*low_column
        for row in range(len(sites)):
            equal(residual[row, 0], ZERO)
        eta = [ZERO]*n
        for j, i in enumerate(sites):
            eta[i] = coefficients[j, 0]
        gamma = dot(q0, eta)/q0[0]
        anchored = [value-gamma if i == 0 else value for i, value in enumerate(eta)]
        p = projection(anchored, -1)
        p_plus = projection(anchored, 1)
        remaining = [value-change for value, change in zip(g_star, p, strict=True)]
        for i in (0, *sites):
            equal(remaining[i], ZERO)
        negative_term = marked_term = speed_term = mean_term = actual = ZERO
        for s in block:
            a_diff = [b-a for a, b in zip(cold[s-1][0], cold[s][0], strict=True)]
            dv = [b-a for a, b in zip(velocity[s-3], velocity[s-2], strict=True)]
            left = dot(eta, a_diff)
            mark = -gamma*a_diff[0]
            speed = -dot(p_plus, dv)
            mean = -(cold[s][2]-cold[s-1][2])*sum(anchored, ZERO)/arb(n).sqrt()
            current = dot(p, cold[s][1])
            equal(current, left+mark+speed+mean)
            negative_term += weights[s]*left
            marked_term += weights[s]*mark
            speed_term += weights[s]*speed
            mean_term += weights[s]*mean
            actual += weights[s]*current
            exterior += weights[s]*dot(remaining, cold[s][1])
        parts = sum(((weights[s]-weights.get(s+1, ZERO))*dot(eta, cold[s][0])
                     for s in block), ZERO)
        equal(parts, negative_term)
        equal(actual, negative_term+marked_term+speed_term+mean_term)
        removed += actual
        print(f"p={case['p']} block={start}:{block.stop} sites={sites}",
              f"correction={actual.str(9)} marked part={marked_term.str(9)}",
              f"low Gram eigenvalue={low.str(8)}")

    assert all(value <= 3 for value in weight_numerators.values())
    unselected = sum((arb(3-weight_numerators[s])/3*dot(g_star, cold[s][1])
                      for s in range(lo, hi)), ZERO)
    anchored_total = sum((dot(g_star, cold[s][1]) for s in range(lo, hi)), ZERO)
    original = sum((dot(g, cold[s][1]) for s in range(lo, hi)), ZERO)
    boundary = dot([a-b for a, b in zip(g, g_star, strict=True)],
                   [a-b for a, b in zip(x[lo], x[hi], strict=True)])
    equal(anchored_total, unselected+exterior+removed)
    equal(original, anchored_total+boundary)
    print("original signed readout", original.str(9),
          "adjusted readout", (unselected+exterior).str(9),
          "anchoring correction", boundary.str(9))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    verify(setup(dict(p=97, T=4, eta="1/200")))
