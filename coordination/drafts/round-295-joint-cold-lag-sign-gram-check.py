"""Verify the common cold lag Gram and full-price placement on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-negative-gram-budget-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "cold", "state", "price", "endpoint", "combined_minus",
              "identity", "kernel", "P0", "ub", "dot", "same", "check_zero", "positive")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], fields)
    n, a, b, cold, state, price, endpoint, hrow, identity, kernel, P0, ub, dot, same, check_zero, positive = (
        fixture[key] for key in fields)
    assert (n, a, b) == (90, 2, 20)
    plus, minus = (P0+kernel)/2, (P0-kernel)/2

    def column(values):
        return arb_mat([[value] for value in values])

    def activation(row):
        mark = row[0]*row[0]
        return column([(mark+4).sqrt()]+list(map(abs, row[1:])))

    early, late, probe = column(cold[a]), column(cold[b]), column(hrow)
    phi_a, phi_b = activation(cold[a]), activation(cold[b])
    x, v = late-early, (kernel*(phi_b-phi_a)-late+early)/2
    same(minus*probe, probe)
    secant = []
    for i in range(n):
        denominator = phi_b[i, 0]+phi_a[i, 0]
        secant.append((late[i, 0]+early[i, 0])/denominator if denominator != 0 else -one)
    D = arb_mat([[secant[i] if i == j else 0 for j in range(n)] for i in range(n)])
    same(D*x, phi_b-phi_a)
    same(2*v, kernel*D*x-x)
    same((kernel-P0*D*P0)*x, -2*kernel*v)
    weighted_plus, weighted_minus = plus*(identity-D)*plus/2, minus*(identity+D)*minus/2
    wave_plus, wave_minus = plus*x, minus*x
    work = -dot(x, v)
    check_zero(work-dot(wave_plus, weighted_plus*wave_plus)-dot(wave_minus, weighted_minus*wave_minus))

    hard_positive = [int(positive(d, zero)) for d in secant]
    assert all(hard_positive[i] == 0 for i in state["S"])
    positive_mask = arb_mat([[hard_positive[i] if i == j else 0 for j in range(n)] for i in range(n)])
    negative_mask = identity-positive_mask
    hard_minus = minus*positive_mask*minus
    hard_mass = dot(wave_minus, hard_minus*wave_minus)
    hard_total = hard_mass+dot(wave_plus, negative_mask*wave_plus)
    assert (2*work-hard_total).lower() > 0
    persistent_negative = [i for i in range(1, n) if not hard_positive[i]
                           and all(not positive(cold[s][i], zero) for s in range(a+1, b))]
    assert set(state["S"]).issubset(persistent_negative)
    occupation = sum(((activation(cold[s])+column(cold[s]))/2 for s in range(a, b)), arb_mat(n, 1))
    same(wave_minus, -minus*occupation)
    early_positive = (phi_a+early)/2
    for i in persistent_negative:
        check_zero(occupation[i, 0]-early_positive[i, 0])
    first_velocity = column(cold[a+1])-early
    boundary_sq = sum((early_positive[i, 0]*early_positive[i, 0] for i in persistent_negative), zero)
    assert (dot(first_velocity, first_velocity)-boundary_sq).lower() > 0

    active_early = (phi_a-early)/2
    Kv = kernel*column(state["v"])
    l_B = column([clip*Kv[i, 0]/active_early[i, 0] if clip != 0 else zero
                  for i, clip in enumerate(state["B"])])
    assert all(value == 0 for value in state["u2"])
    for value in ub:
        check_zero(value)
    prefix_return = dot(l_B, active_early)
    full_price = price-prefix_return
    soft_origin = active_early[0, 0] - (abs(early[0, 0])-early[0, 0])/2
    endpoint_error = soft_origin*l_B[0, 0]
    check_zero(endpoint + full_price + dot(probe, x) + endpoint_error)

    delta_comparator = [zero]*n
    for i in state["S"]:
        delta_comparator[i] = state["v"][i]*(state["theta"]+state["beta"][i])/(-x[i, 0])
        assert delta_comparator[i] > 0 and delta_comparator[i] < state["v"][i]
    delta_comparator = column(delta_comparator)
    check_zero(dot(delta_comparator, x)+price)
    comparator_plus = dot(delta_comparator, wave_plus)
    assert (dot(delta_comparator, delta_comparator)*dot(wave_plus, negative_mask*wave_plus)
            - comparator_plus*comparator_plus).lower() > 0

    kappa = one/16
    smooth_wave = (hard_minus+kappa*identity).solve(kappa*wave_minus)
    tail = wave_minus-smooth_wave
    assert (hard_mass/(4*kappa)-dot(tail, tail)).lower() > 0
    detector = probe-minus*delta_comparator
    original = -dot(probe, wave_minus)-full_price
    filtered = -dot(probe, smooth_wave)-full_price
    matched = prefix_return-dot(detector, smooth_wave)
    check_zero(original-filtered+dot(probe, tail))
    check_zero(filtered-matched-comparator_plus-dot(delta_comparator, tail))

    print("negative receiver rows", len(state["S"]), "persistent negative coordinates", len(persistent_negative))
    for name, value in (("complete price", full_price), ("lag energy", work), ("hard mismatch energy", hard_total),
                        ("unfiltered full-price test", original), ("filtered full-price test", filtered),
                        ("matched full-price test", matched), ("signed filter tail", -dot(probe, tail))):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
