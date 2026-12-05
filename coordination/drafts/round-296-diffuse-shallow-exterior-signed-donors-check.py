"""Check the original endpoint difference and its signed exterior donors."""

from runpy import run_path

from flint import arb, arb_mat, ctx


STRIP = run_path("coordination/drafts/round-296-diffuse-priced-receiver-negative-strip-check.py")
ZERO, ONE, trace, equal = (STRIP[k] for k in ("ZERO", "ONE", "trace", "equal"))
column, choose_sites = STRIP["column"], STRIP["choose_sites"]
TOL = arb("1e-50")


def dot(left, right):
    return sum((u * v for u, v in zip(left, right, strict=True)), ZERO)


def trace_difference(case, factors, sites):
    n, K, a, b, kernel = (case[k] for k in ("n", "K", "a", "b", "ker"))
    x = case["x"]
    weight = ONE / arb(len(sites)).sqrt()
    block = arb_mat([
        [(ONE if i == j else ZERO) + kernel[(i - j) % n] for j in sites]
        for i in sites
    ])
    for i in sites:
        assert sum((abs(kernel[(i - j) % n]) for j in sites), ZERO) < ONE / 4
    solved = block.solve(column([weight] * len(sites)))
    probe = [ZERO] * n
    for k, i in enumerate(sites):
        probe[i] = solved[k, 0]
        assert 2 * weight / 3 < probe[i] < 4 * weight / 3
    R = [-value for value in K(probe)]
    early, late = factors[a], factors[b]
    U = [t - s for s, t in zip(early[0], late[0], strict=True)]
    delta = []
    for t, (depth, positive, _) in zip((a, b), (early, late), strict=True):
        force = K([u + v for u, v in zip(depth, positive, strict=True)])
        delta.append([(v - x[t][j]) / 2 for j, v in enumerate(force)])
    delta_gap = [v - u for u, v in zip(*delta, strict=True)]
    mean_gap = (sum(U, ZERO) - sum(delta_gap, ZERO)) / n
    phase = [mean_gap + u + v for u, v in zip(delta_gap, K(delta_gap), strict=True)]
    exterior = [j for j in range(n) if j not in sites]
    difference_work = sum((R[j] * U[j] for j in exterior), ZERO)
    original_demand = weight * sum(
        (case["gap"][i] + case["theta"] + case["omega"][i] for i in sites), ZERO
    )
    equal(
        difference_work,
        original_demand + weight * sum((early[1][i] for i in sites), ZERO) - dot(probe, phase),
    )
    contact = dot(late[0], early[1]) + dot(late[1], early[0])
    equal(contact, dot(delta[1], x[a]) + dot(x[b], delta[0])
          + 2 * dot(*delta) + 2 * late[2] * early[2])
    return R, U, exterior, difference_work, original_demand


def favorable_donors(case, paths, negative_factors, R, U, exterior):
    a, b, T = (case[k] for k in ("a", "b", "T"))
    fibers = {-1: [], 1: []}
    lower, upper = ONE / (100 * T), 2 / arb(T).sqrt()
    for i in exterior:
        if i == 0 or not R[i] * U[i] > ZERO or not lower < abs(U[i]) < upper:
            continue
        if not max(negative_factors[0][t][0][i] for t in (a, b)) < upper:
            continue
        sigma = 1 if U[i] > ZERO else -1
        samples = []
        for path, factors in zip(paths, negative_factors, strict=True):
            for k in (1, 2):
                left, right = path[a - k][i], path[b - k][i]
                A_left, C_left, _ = factors[a - k]
                A_right, C_right, _ = factors[b - k]
                delta_x = left - right
                delta_A = A_right[i] - A_left[i]
                phi_gap = (A_left[i] + C_left[i]) - (A_right[i] + C_right[i])
                active = right if sigma > 0 else left
                samples.append((delta_x, delta_A, phi_gap, active))
        if all(sigma * gx > abs(U[i]) / 4 and sigma * ga > abs(U[i]) / 4
               and -active > abs(U[i]) / 4 for gx, ga, _, active in samples):
            secants = [ga / gx for gx, _, ga, _ in samples]
            assert all(s.lower() >= -ONE - TOL and s.upper() <= ONE + TOL for s in secants)
            if all(abs(ONE + s) < 3 * ONE / 4 for s in secants):
                fibers[sigma].append((i, samples, secants))

    sigma = max(fibers, key=lambda sign: sum((R[i] * U[i] for i, _, _ in fibers[sign]), ZERO).mid())
    donors = fibers[sigma]
    assert donors
    work = sum((R[i] * U[i] for i, _, _ in donors), ZERO)
    shifted = [
        sum((R[i] * values[k][1] for i, values, _ in donors), ZERO)
        for k in range(4)
    ]
    assert work > ZERO and all(value > work / 4 for value in shifted)
    defect = max(abs(ONE + secant).upper() for _, _, secants in donors for secant in secants)
    return sigma, len(donors), work, min(value.lower() for value in shifted), defect


def replay(case):
    n, T, b, x, y = (case[k] for k in ("n", "T", "b", "x", "z"))
    sites = choose_sites(case, b - 2)
    cold = trace(x, b + 1, ZERO, arb(n).sqrt())
    warm = trace(y, b + 1, ONE / (n * T), arb(n).sqrt())
    R, U, exterior, physical, demand = trace_difference(case, cold, sites)
    sign, count, work, shifted_min, defect = favorable_donors(case, (x, y), (cold, warm), R, U, exterior)
    print(f"p={case['p']} rows={sites}", "exterior signed difference", physical.str(12),
          "hinge with full warm occupation", demand.str(12))
    print("sign", sign, "persistent exterior rows", count, "original work", work.str(12),
          "least shifted work", shifted_min.str(12), "largest secant defect", defect.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((389, 6), (2069, 11)):
        replay(setup(dict(p=prime, T=T, eta="1/200")))
