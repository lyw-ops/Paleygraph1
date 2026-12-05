"""Check the late exterior readout and earlier price on genuine receiver rows."""

from runpy import run_path

from flint import arb, arb_mat, ctx


LOSS = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
GATES = run_path("coordination/drafts/round-296-shallow-floor-price-transport-check.py")
ZERO, ONE, trace, equal, at_most = (LOSS[k] for k in ("ZERO", "ONE", "trace", "equal", "at_most"))


def column(values):
    return arb_mat([[value] for value in values])


def norm(vec):
    return (vec.transpose() * vec)[0, 0].nonnegative_part().sqrt()


def same(left, right):
    assert left.nrows() == right.nrows() and left.ncols() == right.ncols() == 1
    for row in range(left.nrows()):
        equal(left[row, 0], right[row, 0])


def choose_sites(state, start):
    n, b, theta = (state[k] for k in ("n", "b", "theta"))
    paths = (state["x"], state["z"])
    options = []
    for i in state["S"]:
        j = (-i) % n
        if i >= j or j not in state["S"]:
            continue
        sites = (i, j)
        if all(path[t][k] < -theta / 2 for path in paths for t in range(start, b + 1) for k in sites):
            options.append(sites)
    assert options, "no original pair with negative real states on the illustrative late strip"
    return max(options, key=lambda pair: sum(state["beta"][i].mid() for i in pair))


def exterior_readout(state, sites, factors, start):
    n, b, K, kernel = (state[k] for k in ("n", "b", "K", "ker"))
    size = len(sites)
    outside = [i for i in range(n) if i not in sites]
    K_inside = arb_mat([[kernel[(i - j) % n] for j in sites] for i in sites])
    K_outside = arb_mat([[kernel[(i - j) % n] for j in outside] for i in sites])
    I = arb_mat([[ONE if i == j else ZERO for j in range(size)] for i in range(size)])
    system = I + K_inside
    projected_terminal = None
    largest_error = ZERO
    for path, fact in zip((state["x"], state["z"]), factors, strict=True):
        for t in range(start, b + 1):
            A, C, _ = fact[t]
            activation = [a + c for a, c in zip(A, C, strict=True)]
            nxt_field = K(activation)
            delta = column([(nxt_field[i] - path[t][i]) / 2 for i in sites])
            current = column([path[t][i] for i in sites])
            if t < b:
                same(delta, column([path[t + 1][i] - path[t][i] for i in sites]))
            local_c = column([C[i] for i in sites])
            external = K_outside * column([activation[i] for i in outside])
            approx = system.solve(external)
            correction = system.solve(2 * (K_inside * local_c - delta))
            same(current, approx + correction)
            largest_error = largest_error.max(norm(correction))
            if path is state["x"]:
                same(local_c, column([ZERO] * size))
                if t == b:
                    projected_terminal = approx
    assert projected_terminal is not None
    return projected_terminal, largest_error


def gated_price(state, sites, factors, stop, allowance, depth_window):
    a, b, T = (state[k] for k in ("a", "b", "T"))
    x_factor, y_factor = factors
    cold, warm = state["x"], state["z"]
    first = a + 1
    gates = {s: GATES["original_gate"](state, s) for s in range(first, b)}
    warm_total = {i: ZERO for i in sites}
    original = {i: ZERO for i in sites}
    cut = {i: ZERO for i in sites}
    deep = low_height = contact = ZERO
    depth_cap = allowance / T
    positive_min = ONE / (allowance * arb(T)**arb("1.5"))
    for t in range(first, b):
        width = min(depth_window, t - first, b - 1 - t)
        lags = range(t - width, t + width + 1)
        for i in sites:
            positive = warm[t][i].nonnegative_part()
            c = y_factor[t][1][i]
            warm_total[i] += c
            if t >= stop:
                equal(positive, ZERO)
                at_most(c, 2 / (state["n"] * T * state["theta"]))
            if i not in gates[t]:
                continue
            original[i] += positive
            if t >= stop:
                continue
            avg_a = [
                sum((path[s][0][i] for s in lags), ZERO) / len(lags)
                for path in (x_factor, y_factor)
            ]
            for s in lags:
                equal(x_factor[s][0][i], abs(cold[s][i]))
            contact += sum(avg_a, ZERO) * c
            if max(avg_a) > depth_cap:
                deep += positive
            elif positive < positive_min:
                low_height += positive
            else:
                assert max(avg_a) <= depth_cap and positive >= positive_min
                cut[i] += positive
    equal(sum(original.values(), ZERO) - sum(cut.values(), ZERO), deep + low_height)
    at_most(depth_cap * deep, contact)
    at_most(low_height, positive_min * len(sites) * (stop - first))
    for i in sites:
        equal(original[i], state["beta"][i])
        equal(warm_total[i], state["omega"][i])
        equal(state["gap"][i], -cold[b][i] - abs(cold[a][i]) - warm_total[i] - state["theta"])
    return sum(warm_total.values(), ZERO), sum(original.values(), ZERO), sum(cut.values(), ZERO)


def replay(state):
    n, b, T, x, y = (state[k] for k in ("n", "b", "T", "x", "z"))
    stop = b - 2
    sites = choose_sites(state, stop)
    floor = ONE / (n * T)
    factors = (trace(x, b + 1, ZERO, arb(n).sqrt()), trace(y, b + 1, floor, arb(n).sqrt()))
    station, error = exterior_readout(state, sites, factors, stop)
    omega, beta, cut = gated_price(state, sites, factors, stop, arb(128), 1)
    strict_omega, strict_beta, strict_cut = gated_price(state, sites, factors, stop, ONE, 1)
    equal(omega, strict_omega)
    equal(beta, strict_beta)
    if state["p"] == 2069:
        assert beta > ZERO and cut > strict_cut
    terminal = column([x[b][i] for i in sites])
    print(
        f"p={state['p']} rows={sites}", "late readout error", error.str(12),
        "terminal velocity correction norm", norm(terminal - station).str(12),
        "warm occupation", omega.str(12), "original debit", beta.str(12),
        "retained at L=1 and L=128", strict_cut.str(12), cut.str(12),
    )


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((389, 6), (2069, 11)):
        replay(setup(dict(p=prime, T=T, eta="1/200")))
