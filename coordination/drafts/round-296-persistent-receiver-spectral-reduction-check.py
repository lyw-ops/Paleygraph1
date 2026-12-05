"""Replay the persistent-receiver compression on genuine physical price rows."""

from runpy import run_path

from flint import arb, arb_mat, ctx


BASE = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
ZERO, ONE = BASE["ZERO"], BASE["ONE"]
equal, at_most = BASE["equal"], BASE["at_most"]


def column(values):
    return arb_mat([[value] for value in values])


def dot(v, w):
    return (v.transpose() * w)[0, 0]


def norm(v):
    return dot(v, v).nonnegative_part().sqrt()


def check_zero(matrix):
    for i in range(matrix.nrows()):
        for j in range(matrix.ncols()):
            equal(matrix[i, j], ZERO)


def replay(state):
    n, a, b, kernel = (state[key] for key in ("n", "a", "b", "ker"))
    x, K = state["x"], state["K"]
    sites = sorted(state["S"])
    exterior = [i for i in range(n) if i not in sites]
    l, count = a+1, len(sites)
    diagonal = arb_mat([[ONE if i == j else ZERO for j in sites] for i in sites])
    K_internal = arb_mat([[kernel[(i-j) % n] for j in sites] for i in sites])
    A = arb_mat([[kernel[(i-j) % n]/2 for j in exterior] for i in sites])
    C = (diagonal+K_internal)/2
    B = diagonal-C
    constant = column([ONE]*count)
    check_zero(A*A.transpose()-C*B+constant*constant.transpose()/(4*n))
    v = column([state["v"][i] for i in sites])
    equal(norm(v), ONE)

    phi = {s: BASE["activation"](x[s], ZERO) for s in range(l, b+1)}
    outer = {s: column([phi[s][i] for i in exterior]) for s in phi}
    depth = {s: column([-x[s][i] for i in sites]) for s in phi}
    for s in range(l, b+1):
        assert all(depth[s][j, 0] > ZERO for j in range(count))
    for s in range(l, b):
        check_zero(depth[s+1]-B*depth[s]+A*outer[s])
    terminal_velocity = column([(m-x[b][i])/2 for i, m in enumerate(K(phi[b])) if i in sites])
    check_zero(C*depth[b]+A*outer[b]-terminal_velocity)

    history_work = observed_energy = ZERO
    w = v
    for s in reversed(range(l, b)):
        observed = A.transpose()*w
        history_work -= dot(observed, outer[s])
        observed_energy += dot(observed, observed)
        w = B*w
    at_most(observed_energy, ONE/2)
    displacement = dot(v, depth[b]-depth[l])
    equal(displacement, dot(w-v, depth[l])+history_work)

    z = C.solve(v)
    high_weight = A.transpose()*z
    equal(dot(high_weight, high_weight),
          dot(v, z-v)-dot(constant, z)**2/(4*n))
    stationary = -dot(high_weight, outer[b])-dot(v, depth[l])
    terminal_error = dot(z, terminal_velocity)
    equal(displacement, stationary+terminal_error)
    at_most(abs(terminal_error), norm(z)*norm(terminal_velocity))

    initial = column([abs(x[a][i]) for i in sites])
    prefix_delta = dot(v, depth[l]-initial)
    cold_step = column([x[l][i]-x[a][i] for i in sites])
    at_most(abs(prefix_delta), norm(cold_step))
    warm = column([state["omega"][i] for i in sites])
    gated = column([state["beta"][i] for i in sites])
    threshold = state["theta"]*dot(v, constant)
    H = state["H"]
    equal(H, displacement-threshold-dot(v, warm)+prefix_delta)
    exact_restore = terminal_error+prefix_delta-dot(v, warm-gated)
    equal(H, stationary-threshold-dot(v, gated)+exact_restore)
    print(f"p={state['p']} receiver rows={count}", "hinge", H.str(12),
          "stationary displacement", stationary.str(12),
          "terminal velocity correction", terminal_error.str(12),
          "original gated warm charge", dot(v, gated).str(12))

    if count == 2:
        # Reflection symmetry of the two receiver rows makes the real v an eigenvector.
        eigenvalue = dot(v, C*v)
        check_zero(C*v-eigenvalue*v)
        assert ZERO < eigenvalue < ONE
        h = b-l
        first = eigenvalue*(ONE-eigenvalue)-dot(constant, v)**2/(4*n)
        geometric = (ONE-(ONE-eigenvalue)**(2*h))/(eigenvalue*(2-eigenvalue))
        equal(first*geometric, observed_energy)
        ratio = (ONE-eigenvalue)/(2-eigenvalue)
        at_most(observed_energy, ratio)
        crude_low = h*eigenvalue*norm(depth[l]) + eigenvalue.sqrt()*sum(
            (norm(outer[s]) for s in range(l, b)), ZERO
        )
        at_most(abs(displacement), crude_low)
        print("receiver direction eigenvalue", eigenvalue.str(12),
              "cumulative observation energy", observed_energy.str(12),
              "infinite spectral upper", ratio.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for control in (dict(p=181, T=5, eta="119/1000"),
                    dict(p=389, T=6, eta="1/200"),
                    dict(p=2069, T=11, eta="1/200")):
        replay(setup(control))
