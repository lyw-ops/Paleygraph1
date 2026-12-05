"""Replay the finite-rank receiver and the one-field occupation formulas."""

from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx


RECEIVER = run_path("coordination/drafts/round-296-persistent-receiver-spectral-reduction-check.py")
ZERO, ONE = RECEIVER["ZERO"], RECEIVER["ONE"]
column, dot, norm, equal, at_most = (
    RECEIVER[key] for key in ("column", "dot", "norm", "equal", "at_most")
)


def entries(v):
    return [v[i, 0] for i in range(v.nrows())]


def sector(row, sign, K):
    mean = sum(row, ZERO)/len(row)
    return [(x-mean+sign*y)/2 for x, y in zip(row, K(row), strict=True)]


def slow_part(C, v, cutoff):
    eigenvalues, left, right = acb_mat(C).eig(left=True, right=True)
    coeff = left*acb_mat(v)
    selected = []
    rank = 0
    for i, eigenvalue in enumerate(eigenvalues):
        assert eigenvalue.imag.contains(0)
        if eigenvalue.real < cutoff:
            rank += 1
            selected.append([coeff[i, 0]])
        else:
            assert eigenvalue.real > cutoff
            selected.append([acb(0)])
    slow = right*acb_mat(selected)
    return rank, column([slow[i, 0].real for i in range(slow.nrows())])


def replay(state, cutoff):
    p, T, n, a, b = (state[k] for k in ("p", "T", "n", "a", "b"))
    x, y, K, ker = (state[k] for k in ("x", "z", "K", "ker"))
    sites = sorted(state["S"])
    site_set = set(sites)
    exterior = [i for i in range(n) if i not in site_set]
    one = column([ONE]*len(sites))
    l = a+1
    Kss = arb_mat([[ker[(i-j) % n] for j in sites] for i in sites])
    A = arb_mat([[ker[(i-j) % n]/2 for j in exterior] for i in sites])
    C = (arb_mat([[ONE if i == j else ZERO for j in sites] for i in sites])+Kss)/2
    v = column([state["v"][i] for i in sites])
    rank, vL = slow_part(C, v, cutoff)
    assert rank > 0 and norm(vL).lower() > ZERO
    vH = v-vL
    equal(dot(vL, vH), ZERO)
    frobenius_square = sum((u*u for row in Kss.tolist() for u in row), ZERO)
    at_most(arb(rank)*(ONE-2*cutoff)**2, frobenius_square)
    flat = max(abs(value).upper() for value in ker)
    infinity = max(abs(value).upper() for value in entries(vL))
    at_most(infinity, flat*arb(len(sites)).sqrt()*norm(vL)/(ONE-2*cutoff))
    weight = A.transpose()*vL
    at_most(norm(weight), cutoff.sqrt()*norm(vL))

    trace = RECEIVER["BASE"]["trace"]
    cold = trace(x, b, ZERO, arb(n).sqrt())
    warm = trace(y, b, ONE/(n*T), arb(n).sqrt())
    hx = [sum((cold[s][1][i] for s in range(l, b)), ZERO) for i in range(n)]
    hy = [sum((warm[s][1][i] for s in range(l, b)), ZERO) for i in range(n)]
    for i in sites:
        equal(hx[i], ZERO)
        equal(hy[i], state["omega"][i])
    cx = column([hx[i] for i in exterior])
    cy = column([hy[i] for i in exterior])
    omega = column([hy[i] for i in sites])
    avg_warm = sum(hy, ZERO)/n
    total_cold = sum(hx, ZERO)
    f_by_site = dict(zip(sites, entries(vL), strict=True))
    f_full = [f_by_site.get(i, ZERO) for i in range(n)]
    negative_f = column(sector(f_full, -1, K))
    dx = [v-u for u, v in zip(x[l], x[b], strict=True)]
    dy = [v-u for u, v in zip(y[l], y[b], strict=True)]
    positive_dx = sector(dx, 1, K)
    phase_error = -dot(vL, column([positive_dx[i] for i in sites]))
    slow_measured = -dot(vL, column([dx[i] for i in sites]))
    slow_cold = -dot(weight, cx)-total_cold*dot(one, vL)/(2*n)
    equal(slow_measured, slow_cold+phase_error)

    floor_error = dot(negative_f, column([u-v for u, v in zip(hx, hy, strict=True)]))
    equal(floor_error, dot(negative_f, column([v-u for u, v in zip(dx, dy, strict=True)])))
    r_l = column([-x[l][i] for i in sites])
    phi_b = RECEIVER["BASE"]["activation"](x[b], ZERO)
    terminal_velocity = column([(v-x[b][i])/2 for i, v in enumerate(K(phi_b)) if i in site_set])
    z = C.solve(vH)
    stationary = -dot(A.transpose()*z, column([phi_b[i] for i in exterior]))-dot(vH, r_l)
    prefix_error = dot(v, r_l-column([abs(x[a][i]) for i in sites]))
    restore = phase_error+dot(z, terminal_velocity)+prefix_error
    threshold = state["theta"]*dot(one, v)
    H = state["H"]
    equal(H, stationary+slow_cold-threshold-dot(v, omega)+restore)

    warm_test = (stationary-threshold-dot(vH, omega)-dot(C*vL, omega)
                 -dot(weight, cy)-avg_warm*dot(one, vL)/2)
    equal(H, warm_test+restore+floor_error)
    warm_plus = sector(hy, 1, K)
    warm_minus = sector(hy, -1, K)
    covariance = dot(weight, column([warm_plus[i] for i in exterior]))
    reduced = stationary-threshold-dot(vH, omega)-avg_warm*dot(one, vL)-covariance
    omitted = (-dot(C*vL, omega)+avg_warm*dot(one, C*vL)
               -dot(weight, column([warm_minus[i] for i in exterior])))
    equal(H, reduced+omitted+restore+floor_error)
    mean_restore = cutoff*norm(vL)*(norm(omega)+avg_warm*norm(one))
    at_most(abs(omitted), mean_restore+cutoff.sqrt()*norm(vL)*norm(column(warm_minus)))
    print(f"p={p} rows={len(sites)} cutoff={cutoff.str(5)} slow rank={rank}",
          "slow receiver overlap", norm(vL).str(11),
          "cold slow displacement", slow_measured.str(11),
          "positive-sector exterior pairing", covariance.str(11),
          "warm restoration", floor_error.str(11), "hinge", H.str(11))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    replay(setup(dict(p=181, T=5, eta="119/1000")), arb(9)/20)
    replay(setup(dict(p=389, T=6, eta="1/200")), ONE/4)
