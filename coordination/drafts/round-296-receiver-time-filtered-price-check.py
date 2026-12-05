"""Replay the warm receiver's time-filtered price on genuine Paley paths."""

from runpy import run_path

from flint import acb_mat, arb, arb_mat, ctx


RECEIVER = run_path("coordination/drafts/round-296-persistent-receiver-spectral-reduction-check.py")
RESIDUAL = run_path("coordination/drafts/round-296-chronological-occupation-residual-check.py")
ZERO, ONE = RECEIVER["ZERO"], RECEIVER["ONE"]
column, dot, norm, equal, at_most, check_zero = (
    RECEIVER[name] for name in ("column", "dot", "norm", "equal", "at_most", "check_zero")
)
trace, split, add = (RESIDUAL[name] for name in ("trace", "split", "add"))


def reflection_basis(sites, n):
    positions = {i: j for j, i in enumerate(sites)}
    groups = [{i, (-i) % n} for i in sites if i <= (-i) % n]
    basis = arb_mat(len(sites), len(groups))
    for j, group in enumerate(groups):
        weight = ONE/arb(len(group)).sqrt()
        for i in group:
            basis[positions[i], j] = weight
    assert sum(map(len, groups)) == len(sites)
    return basis


def bands(C, v, low, high):
    values, left, right = acb_mat(C).eig(left=True, right=True)
    coefficients = left*acb_mat(v)
    selections = [[[0] for _ in values] for _ in range(3)]
    ranks = [0]*3
    for j, value in enumerate(values):
        assert value.imag.contains(0)
        eigenvalue = value.real
        if eigenvalue < low:
            which = 0
        elif eigenvalue < high:
            assert eigenvalue > low
            which = 1
        else:
            assert eigenvalue > high
            which = 2
        selections[which][j] = [coefficients[j, 0]]
        ranks[which] += 1
    parts = []
    for selection in selections:
        part = right*acb_mat(selection)
        assert all(part[j, 0].imag.contains(0) for j in range(len(values)))
        parts.append(column([part[j, 0].real for j in range(len(values))]))
    check_zero(sum(parts[1:], parts[0])-v)
    for i in range(3):
        for j in range(i):
            equal(dot(parts[i], parts[j]), ZERO)
    return ranks, parts


def maximum_norm(rows):
    return norm(column([max(abs(row[i, 0]).upper() for row in rows)
                        for i in range(rows[0].nrows())]))


def powers(B, probe, length):
    rows = [probe]
    for _ in range(length):
        rows.append(B*rows[-1])
    return rows


def replay(case, low_cut, high_cut):
    n, T, a, b, K, ker, x, y = (case[k] for k in ("n", "T", "a", "b", "K", "ker", "x", "z"))
    sites = sorted(case["S"])
    site_set = set(sites)
    exterior = [i for i in range(n) if i not in site_set]
    l = a+1
    h = b-l
    basis = reflection_basis(sites, n)
    restrict = basis.transpose()
    identity = arb_mat([[int(i == j) for j in range(basis.ncols())] for i in range(basis.ncols())])
    Kss = restrict*arb_mat([[ker[(i-j) % n] for j in sites] for i in sites])*basis
    A = restrict*arb_mat([[ker[(i-j) % n]/2 for j in exterior] for i in sites])
    C = (identity+Kss)/2
    B = identity-C
    v_raw = column([case["v"][i] for i in sites])
    v = restrict*v_raw
    check_zero(basis*v-v_raw)
    ranks, (v_low, v_mid, v_high) = bands(C, v, low_cut, high_cut)
    assert all(ranks)
    unit = restrict*column([ONE]*len(sites))
    threshold = case["theta"]*dot(v, unit)

    cold = trace(x, b, ZERO, arb(n).sqrt())
    warm = trace(y, b, ONE/(n*T), arb(n).sqrt())
    raw_debit = RESIDUAL["CONTACT"]["prices"](case, range(l, b))
    c, debit, outside_y, outside_delta = {}, {}, {}, {}
    R_y = {s: restrict*column([-y[s][i] for i in sites]) for s in range(l, b+1)}
    R_x = {s: restrict*column([-x[s][i] for i in sites]) for s in range(l, b+1)}
    for s in range(l, b):
        c[s] = restrict*column([warm[s][1][i] for i in sites])
        debit[s] = restrict*column([raw_debit[s][i] for i in sites])
        for i in range(basis.ncols()):
            at_most(debit[s][i, 0], c[s][i, 0])
        outside_y[s] = column([warm[s][0][i]+warm[s][1][i] for i in exterior])
        outside_delta[s] = outside_y[s]-column([cold[s][0][i]+cold[s][1][i] for i in exterior])
        check_zero(R_y[s+1]-B*R_y[s]+A*outside_y[s]+Kss*c[s])
    omega = sum(c.values(), column([ZERO]*basis.ncols()))
    beta = sum(debit.values(), column([ZERO]*basis.ncols()))
    phase = dot(v, R_x[b]-R_y[b]+R_y[l]-restrict*column([abs(x[a][i]) for i in sites]))

    def evaluate(probe):
        samples = powers(B, probe, h)
        prefix = dot(samples[h]-probe, R_y[l])
        work = price = filtered = missed = correction = ZERO
        filter_rows, curvature_rows = [], []
        for s in range(l, b):
            field = samples[b-1-s]
            filtered_row = probe-field
            curvature = C*field
            work -= dot(A.transpose()*field, outside_y[s])
            price += dot(probe+Kss*field, c[s])
            filtered += dot(filtered_row, debit[s])
            missed += dot(filtered_row, c[s]-debit[s])
            correction += 2*dot(curvature, c[s])
            filter_rows.append(filtered_row)
            curvature_rows.append(curvature)
        equal(price, filtered+missed+correction)
        at_most(abs(missed), maximum_norm(filter_rows)*norm(omega-beta))
        at_most(abs(correction), 2*maximum_norm(curvature_rows)*norm(omega))
        equal(dot(probe, R_y[b]-R_y[l]), prefix+work-price+dot(probe, omega))
        return prefix, work, price, filtered

    prefix, work, price, filtered = evaluate(v)
    equal(prefix+work-threshold-price+phase, case["H"])
    lo, mid = evaluate(v_low), evaluate(v_mid)
    terminal_phi = RECEIVER["BASE"]["activation"](x[b], ZERO)
    velocity = restrict*column([(u-x[b][i])/2 for i, u in enumerate(K(terminal_phi)) if i in site_set])
    inverse = C.solve(v_high)
    stationary = -dot(A.transpose()*inverse, column([terminal_phi[i] for i in exterior]))-dot(v_high, R_x[l])
    high_endpoint = dot(v_high, R_y[b]-R_y[l]-(R_x[b]-R_x[l]))
    high_gated = dot(v_high, beta)
    reduced = stationary+mid[0]+lo[1]+mid[1]-threshold-high_gated-mid[3]
    restoration = (phase+lo[0]-lo[2]+mid[3]-mid[2]+dot(inverse, velocity)+high_endpoint
                   -dot(v_high, omega-beta))
    equal(reduced+restoration, case["H"])

    moments = powers(B, v_low+v_mid, h)
    warm_exterior = positive_occupation = other = lagged_debit = ZERO
    return_restoration = dot(moments[h], R_y[l]-R_x[l])-dot(moments[0], R_y[b]-R_x[b])
    for s in range(l, b):
        field = moments[b-1-s]
        exterior_probe = A.transpose()*field
        warm_exterior += dot(exterior_probe, outside_delta[s])
        full_probe = [ZERO]*n
        for j, i in enumerate(exterior):
            full_probe[i] = exterior_probe[j, 0]
        positive_probe = column(split(full_probe, K)[0])
        delta_positive = column(add(warm[s][1], cold[s][1], -1))
        delta_negative = column(add(warm[s][0], cold[s][0], -1))
        negative_probe, mean_probe = column(split(full_probe, K)[1]), sum(full_probe, ZERO)/n
        positive_occupation += dot(positive_probe, delta_positive)
        other += (dot(positive_probe, delta_negative)+dot(negative_probe, delta_positive+delta_negative)
                  +mean_probe*sum((warm[s][0][i]+warm[s][1][i]-cold[s][0][i]-cold[s][1][i]
                                   for i in range(n)), ZERO))
        lagged_debit += dot(field, debit[s])
        return_restoration += dot(field, c[s]-debit[s])-2*dot(C*field, c[s])
    equal(warm_exterior, positive_occupation+other)
    equal(warm_exterior, lagged_debit+return_restoration)
    print(f"p={case['p']} ranks={ranks}", "full and filtered price", price.str(11), filtered.str(11),
          "intermediate filtered price", mid[3].str(11), "warm exterior change and positive part",
          warm_exterior.str(11), positive_occupation.str(11), "lagged debit", lagged_debit.str(11),
          "restored hinge", case["H"].str(11), flush=True)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    replay(setup(dict(p=389, T=6, eta="1/200")), ONE/4, 9*ONE/20)
    replay(setup(dict(p=2069, T=11, eta="1/200")), ONE/4, 2*ONE/5)
