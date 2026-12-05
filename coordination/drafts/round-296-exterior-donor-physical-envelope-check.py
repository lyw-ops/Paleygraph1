"""Certify an exterior mask envelope at fixed p=389 receiver prices."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def dot(left, right):
    return sum((x*y for x, y in zip(left, right, strict=True)), ZERO)


def multiplier_bounds(D, water_lower, water_upper):
    if D > ZERO:
        return ONE, ONE
    if D < ZERO:
        depth = -D
        return (water_lower/depth).min(ONE), (water_upper/depth).min(ONE)
    if D == ZERO:
        return ZERO, ZERO
    return ZERO, ONE


def exterior_envelope(state, M, relative_slack):
    n, T, a, b, sites = (state[k] for k in ("n", "T", "a", "b", "S"))
    budget = state["theta"]*arb(n).sqrt()/(4*state["flat"])
    water_lower = (state["excess"][11]-budget).max(ZERO)
    water_upper = ZERO
    for depth in state["excess"]:
        water_upper = water_upper.max(depth)
    assert water_lower < state["level"] < water_upper
    q0, q1 = ONE/(M**3*T), M/(4*arb(T).sqrt())
    kappa = arb(T)**(-3*ONE/40)
    tight, loose = ONE-relative_slack, ONE+relative_slack
    lower, upper = [ZERO]*n, [ZERO]*n
    for j in range(1, n):
        if j in sites:
            continue
        d, u, occupancy = state["diff"][j], abs(state["U"][j]), state["W"][j]
        height = ZERO
        # These are the finite fixture's lag choices, with only k=2 kept.
        for t in (a-2, b-2):
            height = height.max(state["cold"][t][j]).max(state["warm"][t][j])
        lo, hi = multiplier_bounds(d, water_lower, water_upper)
        if (u > loose*q0 and u <= tight*q1 and occupancy <= tight*M**3*u
                and height <= tight*kappa*u and abs(d)*lo > loose*q0):
            lower[j] = lo
        if not (u <= tight*q0 or u > loose*q1 or occupancy > loose*M**3*u
                or height > loose*kappa*u or abs(d)*hi <= tight*q0):
            upper[j] = hi
    print("water bracket", water_lower.str(13), water_upper.str(13))
    return lower, upper


def main():
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fixture = run_path("coordination/drafts/round-296-positive-sector-translated-price-contrast-check.py")
    with redirect_stdout(StringIO()):
        case = observe(fixture["main"], ("state", "psi", "mask", "M", "price"))
    state, source, mask, M, price = (case[k] for k in ("state", "psi", "mask", "M", "price"))
    n, K, sites, U, g, H, v = (state[k] for k in ("n", "K", "S", "U", "gap", "H", "v"))
    lower, upper = exterior_envelope(state, M, ONE/4)
    fixed = [z if i in sites else ZERO for i, z in enumerate(source)]
    outside = [j for j in range(1, n) if j not in sites]
    assert all((lower[j]-mask[j]).upper() < TOL
               and (mask[j]-upper[j]).upper() < TOL for j in outside)
    assert sum(lower[j] > ZERO for j in outside) == 38
    assert sum(upper[j] > ZERO for j in outside) == 62
    new_pairs = {j for j in outside if j <= n//2 and upper[j] > ZERO and mask[j] == ZERO}
    assert new_pairs == {16, 20, 33}
    old_deletions = {25, 31, 36, 56, 87}
    assert {j for j in old_deletions if lower[j] == ONE} == {25, 31, 56, 87}

    outside_set = set(outside)
    pairs = [(j, (-j) % n) for j in outside if j <= (-j) % n]
    for j, k in pairs:
        assert k in outside_set
        assert abs(U[j]-U[k]).upper() < TOL

    delta = ONE/32
    certified_sites = (48, 146)
    duals = []
    for row in certified_sites:
        f = [v[i] if i == row else ZERO for i in range(n)]
        Kf = K(f)
        price_moment = f[row]*(price[row]+g[row])
        exterior_moment = ZERO
        for j, k in pairs:
            slope = Kf[j]*U[j]
            if k != j:
                slope += Kf[k]*U[k]
            lo, hi = lower[j].max(lower[k]), upper[j].min(upper[k])
            exterior_moment += (lo*slope).min(hi*slope)
        full = price_moment+dot(Kf, fixed)+exterior_moment
        lowered = full-delta*g[row]*f[row]
        assert full > arb("0.0110") and lowered > arb("0.00715")
        duals.append(full)
        print("row", row, "weighted full-price residual", full.str(13),
              "weighted residual at delta=1/32", lowered.str(13))

    assert sum(duals, ZERO) > arb("0.022")
    mass = sum((v[i]*v[i] for i in certified_sites), ZERO)
    assert mass > arb("0.85")
    print("squared receiver mass", mass.str(13), "receiver norm", H.str(13))


if __name__ == "__main__":
    ctx.prec = 1024
    main()
