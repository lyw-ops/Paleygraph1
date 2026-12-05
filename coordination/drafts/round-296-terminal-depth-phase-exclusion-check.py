"""Replay the terminal phase lift and light-envelope bound in Arb."""

from runpy import run_path

from flint import acb_mat, arb, arb_mat, ctx


FILTER = run_path("coordination/drafts/round-296-receiver-time-filtered-price-check.py")
RESIDUAL = FILTER["RESIDUAL"]
ZERO, ONE = FILTER["ZERO"], FILTER["ONE"]
column, dot, norm, equal, at_most, check_zero, reflection_basis = (
    FILTER[name] for name in ("column", "dot", "norm", "equal", "at_most", "check_zero", "reflection_basis")
)
split, trace = RESIDUAL["split"], RESIDUAL["trace"]


def spectral_lift(matrix, probe, cutoff):
    values, left, right = acb_mat(matrix).eig(left=True, right=True)
    coefficients = left*acb_mat(probe)
    used, omitted = [], []
    rank = 0
    for i, eigenvalue in enumerate(values):
        assert eigenvalue.imag.contains(0)
        if eigenvalue.real < cutoff:
            rank += 1
            used.append([0])
            omitted.append([coefficients[i, 0]])
        else:
            assert eigenvalue.real > cutoff
            used.append([coefficients[i, 0]/eigenvalue])
            omitted.append([0])
    lifted = right*acb_mat(used)
    small = right*acb_mat(omitted)
    assert all(lifted[i, 0].imag.contains(0) and small[i, 0].imag.contains(0)
               for i in range(len(values)))
    z = column([lifted[i, 0].real for i in range(len(values))])
    low = column([small[i, 0].real for i in range(len(values))])
    check_zero(matrix*z+low-probe)
    equal(dot(matrix*z, low), ZERO)
    at_most(norm(z), norm(probe-low)/cutoff)
    return rank, z, low


def cap_envelope(weights, cap, mass):
    ordered = sorted(weights, key=lambda value: float(value.mid()), reverse=True)
    remaining = mass
    reward = ZERO
    for weight in ordered:
        amount = remaining.nonnegative_part().min(cap)
        reward += amount*weight
        remaining -= amount
    candidates = [ZERO, *ordered]
    def bound(level):
        return level*mass+cap*sum(((w-level).nonnegative_part() for w in ordered), ZERO)
    price = min((bound(level) for level in candidates), key=lambda value: float(value.mid()))
    equal(price, reward)
    return price


def replay(case, cutoff):
    n, b, a, x, K, ker, theta = (case[k] for k in ("n", "b", "a", "x", "K", "ker", "theta"))
    sites = set(case["S"])
    v = case["v"]
    tau = theta
    nroot = arb(n).sqrt()
    activation = trace(x, b+1, ZERO, nroot)[b]
    negative = activation[0]
    mu = sum(negative, ZERO)/nroot
    equal(mu, activation[2])
    deep = [i for i in range(1, n) if negative[i] >= tau]
    deep_set = set(deep)
    assert sites <= deep_set
    light = [i for i in range(1, n) if i not in deep_set and x[b][i] < ZERO]
    for i in range(1, n):
        if i not in deep_set:
            at_most(negative[i], tau)
    light_mass = nroot*mu-negative[0]-tau*len(deep)
    at_most(sum((negative[i] for i in light), ZERO), light_mass)
    radius = norm(column(x[b]))
    at_most(norm(column([negative[i] for i in deep])), radius)

    basis = reflection_basis(deep, n)
    D = arb_mat([[(int(i == j)+ker[(i-j) % n]-ONE/n)/2 for j in deep] for i in deep])
    f = column([v[i] for i in deep])
    compressed = basis.transpose()*D*basis
    rank, z_even, slow_even = spectral_lift(compressed, basis.transpose()*f, cutoff)
    z = basis*z_even
    slow = basis*slow_even
    assert rank
    check_zero(D*z+slow-f)
    embedded = [ZERO]*n
    for j, i in enumerate(deep):
        embedded[i] = z[j, 0]
    lifted = split(embedded, K)[0]
    check_zero(column([lifted[i] for i in deep])-D*z)
    lift_norm = norm(column(lifted))
    at_most(lift_norm, norm(f-slow)/cutoff.sqrt())

    phi_b = [activation[0][i]+activation[1][i] for i in range(n)]
    velocity = [(u-w)/2 for u, w in zip(K(phi_b), x[b], strict=True)]
    delta = split(velocity, K)[0]
    for u, w in zip(split(negative, K)[0], delta, strict=True):
        equal(u, w)
    sigma = norm(column(delta))
    actual = dot(column(v), column(negative))
    floor_price = theta*sum(v, ZERO)
    prefix_price = sum((v[i]*abs(x[a][i]) for i in sites), ZERO)
    warm_price = sum((v[i]*case["omega"][i] for i in sites), ZERO)
    equal(actual-floor_price-prefix_price-warm_price, case["H"])

    checks = []
    for gamma_index in range(41):
        gamma = arb(gamma_index)/20
        u = [w+gamma/nroot for w in lifted]
        equal(dot(column(u), column(negative)), gamma*mu+dot(column(lifted), column(delta)))
        residual = column([(slow[j, 0]-gamma/nroot).nonnegative_part() for j in range(len(deep))])
        shallow = cap_envelope([(-u[i]).nonnegative_part() for i in light], tau, light_mass)
        at_most(sum(((-u[i]).nonnegative_part()*negative[i] for i in light), ZERO), shallow)
        slow_payment = radius*norm(residual)
        upper = gamma*mu+sigma*lift_norm-u[0]*negative[0]+slow_payment+shallow
        at_most(actual, upper)
        checks.append((upper-floor_price-prefix_price-warm_price, gamma, slow_payment, shallow))
    zero = checks[0][0]
    best, gamma, slow_payment, shallow = min(checks, key=lambda item: float(item[0].mid()))
    print(f"p={case['p']} deep={len(deep)} slow_even_rank={rank}", "zero-mean-shift upper", zero.str(11),
          "best sampled gamma and upper", gamma.str(11), best.str(11), "slow and light payments",
          slow_payment.str(11), shallow.str(11), "phase payment", (sigma*lift_norm).str(11),
          "true hinge", case["H"].str(11), flush=True)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    replay(setup(dict(p=181, T=5, eta="119/1000")), ONE/8)
    replay(setup(dict(p=389, T=6, eta="1/200")), 3*ONE/50)
