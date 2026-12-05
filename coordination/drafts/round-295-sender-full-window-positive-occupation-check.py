"""Replay the full-width endpoint occupation bound on the p=181 control."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    with redirect_stdout(StringIO()):
        state, fields, timing, project, _ = base["setup"]()
    n, T, a, b, x, y, K, U, W, v, H, symbol = (
        state[key] for key in ("n", "T", "a", "b", "x", "z", "K", "U", "W", "v", "H", "symbol")
    )
    mask = fields["mask"]
    assert (n, T, a, b, timing["lags"]) == (90, 5, 2, 20, [[1], [2]])
    check_zero, dot, mul, add, above = (base[key] for key in ("zero", "dot", "mul", "add", "above"))
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    q = 2
    M = 2
    windows = (range(a-q, a), range(b-q, b))
    orbits = (x, y)
    floor4 = (zero, 4*one/(n*T))
    activation = (
        [[(row[0]*row[0]+4).sqrt(), *map(abs, row[1:])] for row in x],
        [[(row[0]*row[0]+4).sqrt(), *((value*value+floor4[1]).sqrt() for value in row[1:])] for row in y],
    )
    minus = [[[(p-u)/2 for p, u in zip(phi, row, strict=True)] for phi, row in zip(acts, orbit, strict=True)]
             for acts, orbit in zip(activation, orbits, strict=True)]
    plus = [[[(p+u)/2 for p, u in zip(phi, row, strict=True)] for phi, row in zip(acts, orbit, strict=True)]
            for acts, orbit in zip(activation, orbits, strict=True)]
    sites = [i for i in range(1, n) if above(mask[i], zero)]
    assert sites

    def norm(row):
        return dot(row, row).sqrt()

    def sum_rows(rows):
        return [sum(column, zero) for column in zip(*rows, strict=True)]

    def bulk_pair(s, t, r):
        return dot(minus[0][t][1:], plus[r][s][1:])

    grouped_cases = 0
    overlaps = []
    for r, orbit in enumerate(orbits):
        for observations in windows:
            for references in windows:
                overlap = sum((bulk_pair(s, t, r) for s in observations for t in references), zero)
                offsets = range(references.start-observations.stop+1, references.stop-observations.start)
                grouped = zero
                for h in offsets:
                    interval = range(max(observations.start, references.start-h),
                                     min(observations.stop, references.stop-h))
                    initial = add(orbit[interval.start], x[interval.start+h], -one)
                    final = add(orbit[interval.stop], x[interval.stop+h], -one)
                    pair = sum((bulk_pair(s, s+h, r) for s in interval), zero)
                    grouped += pair
                    losses = zero
                    for s in interval:
                        d = add(orbit[s], x[s+h], -one)
                        d_next = add(orbit[s+1], x[s+h+1], -one)
                        phi = add(activation[r][s], activation[0][s+h], -one)
                        for i in range(1, n):
                            deficit = d[i]*d[i]+floor4[r]-phi[i]*phi[i]
                            factors = minus[0][s+h][i]*plus[r][s][i]+plus[0][s+h][i]*minus[r][s][i]
                            check_zero(deficit-4*factors)
                        assert (d[0]*d[0]-phi[0]*phi[0]).lower() >= -tolerance
                        mean = sum(phi, zero)
                        mean_loss = mean*mean/n
                        increment = add(d_next, d, -one)
                        losses += dot(increment, increment)+(dot(d, d)+(n-1)*floor4[r]-dot(phi, phi)+mean_loss)/2
                    budget = dot(initial, initial)-dot(final, final)+len(interval)*(n-1)*floor4[r]/2
                    check_zero(budget-losses)
                    assert (budget-2*pair).lower() >= -tolerance
                    grouped_cases += 1
                check_zero(overlap-grouped)
                overlaps.append(overlap/q)
    print("offset telescopes", grouped_cases, "largest averaged overlap",
          max(overlaps, key=lambda value: value.upper()).str(16))

    early, late = [sum_rows([plus[r][s] for r in range(2) for s in interval]) for interval in windows]
    P = [early[i]+late[i] if i in sites else zero for i in range(n)]
    A_early, A_late = [[value/q for value in sum_rows([minus[0][s] for s in interval])] for interval in windows]
    for i in sites:
        assert (W[i]-P[i]).lower() >= -tolerance
        assert (M**3*abs(U[i])-W[i]).lower() >= -tolerance
    direct = sum((P[i]*abs(U[i]) for i in sites), zero)
    assert (M**3*direct-dot(P, P)).lower() > 0
    averaged_bound = sum(overlaps, zero)
    averaged_bound += norm(P)*(norm(add(minus[0][a], A_early, -one))+norm(add(minus[0][b], A_late, -one)))
    assert (averaged_bound-direct).lower() > 0
    assert any(above(U[i], zero) for i in sites) and any(above(-U[i], zero) for i in sites)

    for floor in range(2):
        paired = [add(plus[floor][b-k], plus[floor][a-k], -one) for k in range(1, q+1)]
        signed = add(paired[0], paired[1], -one/2)
        assert (norm(P)**2-dot(mul(mask, signed), mul(mask, signed))).lower() > 0
        negative = project(signed, [sg == -1 for sg in symbol])
        positive = project(signed, [sg == 1 for sg in symbol])
        mean = [sum(signed, zero)/n]*n
        ks = add(add(signed, negative, -2), mean, -one)
        qs = add(add(signed, negative, -one), mean, -one)
        for first, second in ((K(signed), ks), (positive, qs)):
            for value in add(K(mul(mask, first)), K(mul(mask, second)), -one):
                check_zero(value)
    print("original sender sites", len(sites), "cumulative occupation norm", norm(P).str(16),
          "weighted occupation", direct.str(16))

    assert all(value == 0 for value in state["u2"])
    prefix = K(state["B"])
    price = [state["theta"]+state["beta"][i]-prefix[i] for i in range(n)]
    Y = [-value for value in K(mul(mask, U))]
    radius, margin = one/4, one/8

    def deficit_mass(field, delta):
        return sum((v[i]*v[i] for i in state["S"] if not above(field[i], price[i]+(one-delta)*H*v[i])), zero)

    partial_cuts = 0
    for factor in (one/16, one/4, one/2, one, 2*one, 4*one):
        retained = [i for i in sites if not above(P[i], factor*abs(U[i]))]
        if not 0 < len(retained) < len(sites):
            continue
        partial_cuts += 1
        restricted = [-value for value in K([mask[i]*U[i] if i in retained else zero for i in range(n)])]
        change = add(Y, restricted, -one)
        change_sq = dot(change, change)
        assert (norm(P)**2/factor**2-change_sq).lower() > 0
        for low, high in ((Y, restricted), (restricted, Y)):
            bound = deficit_mass(low, radius)+change_sq/(margin*H)**2
            assert (bound-deficit_mass(high, radius+margin)).lower() > 0
    assert partial_cuts
    print("nontrivial relative occupation cuts checked", partial_cuts)


if __name__ == "__main__":
    main()
