"""Replay the anchored negative endpoint defect and exterior price transfer."""

from runpy import run_path

from flint import arb, arb_mat, ctx


RESTART = run_path("coordination/drafts/round-296-warm-bank-chronological-price-support-check.py")
ZERO, ONE, add, split, activation, trace, equal = (
    RESTART[key] for key in ("ZERO", "ONE", "add", "split", "activation", "trace", "equal")
)


def verify(case):
    n, T, b, K, dot, x, y, v, sites = (case[key] for key in ("n", "T", "b", "K", "dot", "x", "z", "v", "S"))
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())
    off_receiver = set(range(1, n)).difference(sites)
    receiver = set(sites)
    f, root_n = ONE/(n*T), arb(n).sqrt()
    u = [x[lo]]
    for _ in range(lo, hi):
        row = u[-1]
        u.append([value/2 for value in add(row, K(activation(row, f)))])
    w, c = ([row[1] for row in trace(path, hi-lo, f, root_n)] for path in (u, y[lo:hi]))
    q0 = split([ONE]+[ZERO]*(n-1), K)[1]

    def qstar(row):
        projected = split(row, K)[1]
        return add(projected, q0, -projected[0]/q0[0])

    def mask(row, selected):
        return [value if i in selected else ZERO for i, value in enumerate(row)]

    def total(rows):
        return [sum(column, ZERO) for column in zip(*rows, strict=True)]

    def equal_rows(left, right):
        for error in add(left, right, -1):
            equal(error, ZERO)

    elapsed = hi-lo
    budget = lo*(n-1)*f
    unit_charge = elapsed*f
    bulk = unit_charge*len(receiver)
    W = total(w)
    cap = {i: -x[b][i]-abs(x[lo-1][i])-case["theta"]-case["gap"][i] for i in receiver}
    excess = {i: (W[i]/cap[i]-ONE).nonnegative_part() for i in receiver}
    cap_cost = unit_charge*sum(excess.values(), ZERO)
    ratio = (budget-cap_cost)/bulk
    assert ratio > ZERO
    scale = {i: ONE/(ONE+ratio.max(excess[i])) for i in receiver}
    deletion = [[(ONE-scale[i])*value if i in receiver else ZERO for i, value in enumerate(row)] for row in w]
    uniform, uniform_act, rearrangement, full_trial = [], [], [], []
    weighted_velocity, weighted_receiver = [], []
    for s, (w_s, c_s, d_s) in enumerate(zip(w, c, deletion, strict=True)):
        positive_mass_gap = sum((a-b for a, b in zip(c_s[1:], w_s[1:], strict=True)), ZERO)
        M = sum((w_s[i] for i in off_receiver), ZERO)
        tau = (positive_mass_gap+sum(d_s, ZERO))/M
        uniform.append(mask([tau*a for a in w_s], off_receiver))
        full_trial.append(add(add(w_s, d_s, -1), uniform[-1]))
        equal(sum(full_trial[-1][1:], ZERO), sum(c_s[1:], ZERO))
        velocity = add(u[s+1], u[s], -1)
        weighted_velocity.append([-tau*z for z in velocity])
        weighted_receiver.append(mask([-tau*z for z in w_s], receiver))
        tau_act = sum((c_s[i]-w_s[i] for i in off_receiver), ZERO)/M
        uniform_act.append(mask([tau_act*a for a in w_s], off_receiver))
        rearrangement.append(add(mask(add(c_s, w_s, -1), off_receiver), uniform_act[-1], -1))
        equal(sum(rearrangement[-1], ZERO), ZERO)

    true_endpoint = qstar(add(y[lo], y[hi], -1))
    reference_endpoint = qstar(add(u[0], u[-1], -1))
    endpoint_change = add(true_endpoint, reference_endpoint, -1)
    equal_rows(qstar(total(c)), true_endpoint)
    equal_rows(qstar(W), reference_endpoint)
    deletion_probe = qstar(total(deletion))
    uniform_probe = qstar(total(uniform))
    equal_rows(uniform_probe, qstar(add(total(weighted_velocity), total(weighted_receiver))))
    defect = add(qstar(total(full_trial)), true_endpoint, -1)
    equal_rows(defect, add(add(uniform_probe, deletion_probe, -1), endpoint_change, -1))
    assert dot(defect, defect) > ZERO

    order = sorted(receiver)
    gram_columns = [qstar([ONE if j == i else ZERO for j in range(n)]) for i in order]
    gram = arb_mat([[column[i] for column in gram_columns] for i in order])
    coefficients = gram.solve(arb_mat([[v[i]] for i in order]))
    psi = [sum((column[j]*coefficients[k, 0] for k, column in enumerate(gram_columns)), ZERO) for j in range(n)]
    for i in order:
        equal(psi[i], v[i])
    equal_rows(qstar(psi), psi)
    actual_drop = dot(v, add(W, total(c), -1))
    exterior_pairing = dot(psi, total(rearrangement))
    restoration = dot(psi, add(total(uniform_act), endpoint_change, -1))
    equal(actual_drop, exterior_pairing+restoration)
    print(f"p={case['p']} selected removal={dot(v, total(deletion)).str(9)}",
          f"Q* removal norm={dot(deletion_probe, deletion_probe).sqrt().str(9)}",
          f"Q* exterior refill norm={dot(uniform_probe, uniform_probe).sqrt().str(9)}",
          f"Q* endpoint defect norm={dot(defect, defect).sqrt().str(9)}",
          f"actual price change={actual_drop.str(9)} exterior pairing={exterior_pairing.str(9)}",
          f"finite restoration={restoration.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((97, 4), (2069, 11)):
        verify(setup(dict(p=prime, T=T, eta="1/200")))
