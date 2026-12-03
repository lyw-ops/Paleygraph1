"""Verify the full debit and pressure-row identities on the p=181 fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "m", "length", "x", "F", "s", "tests", "mark_test", "cap", "K", "ua", "xi",
              "gneg", "gpos", "heavy", "physical_mark", "retained")
    with redirect_stdout(StringIO()):
        data = observe(base["run"], fields)
    n, a, b, m, width, cold, marked, state = (data[key] for key in fields[:8])
    assert (n, a, b, m, width, data["retained"]) == (90, 2, 20, 18, 2, [(2, 1)])
    add, dot_list, positive, check_zero = (base[key] for key in ("add", "dot", "above", "zero"))
    price = dot_list(state["v"], [state["theta"]+value for value in state["beta"]])
    bare_tests = list(data["mark_test"])
    bare_tests[b] = add(bare_tests[b], data["cap"], -one)
    ub = bare_tests[b]
    mark_error = sum((dot_list(probe, add(f, x, -one)) for probe, f, x in
                      zip(bare_tests, marked, cold, strict=True)), zero)
    lag_error = dot_list(data["xi"], add(add(cold[0], cold[a], -one), add(cold[m], cold[b], -one), -one))
    negative_window = [sum(col, zero)/width for col in zip(*cold[a-width+1:a+1], strict=True)]
    negative_late = [sum(col, zero)/width for col in zip(*cold[b-width+1:b+1], strict=True)]
    neg_window_error = dot_list(data["gneg"], add(add(negative_window, cold[a], -one),
                                                 add(negative_late, cold[b], -one), -one))
    plus_edge = dot_list(data["gpos"], add(add(cold[a], cold[a-width], -one),
                                           add(cold[b], cold[b-width], -one), -one))/width
    cold_comparator = [zero]*n
    for i in state["S"]:
        amount = state["theta"]+state["beta"][i]
        cold_comparator[i] = state["v"][i]*amount/(-cold[b][i])
        assert cold_comparator[i] > 0 and cold_comparator[i] < state["v"][i]
    for i in state["S"]:
        check_zero(cold_comparator[i]*cold[b][i]+state["v"][i]*(state["theta"]+state["beta"][i]))
    check_zero(price+dot_list(cold_comparator, cold[b]))

    combined_minus = add(data["xi"], data["gneg"])
    endpoint_early = add(combined_minus, data["ua"])
    endpoint_late = add(add(ub, combined_minus, -one), cold_comparator)
    endpoint = dot_list(endpoint_early, cold[a])+dot_list(endpoint_late, cold[b])
    original = data["heavy"]+data["physical_mark"]
    check_zero(original-endpoint-mark_error-lag_error-neg_window_error-plus_edge)

    def column(values):
        return arb_mat([[v] for v in values])

    def dot(x, y):
        return (x.transpose()*y)[0, 0]

    def same(x, y):
        for entry in (x-y).entries():
            check_zero(entry)

    identity = arb_mat([[int(i == j) for j in range(n)] for i in range(n)])
    origin = column([one]+[zero]*(n-1))
    constant = column([one/arb(n).sqrt()]*n)
    q_values = data["K"]([one]+[zero]*(n-1))
    kernel = arb_mat([[q_values[(i-j) % n] for j in range(n)] for i in range(n)])
    q = column(q_values)
    p = origin-constant/arb(n).sqrt()
    normalized_p = p/dot(p, p).sqrt()
    q_perp = q-normalized_p*dot(normalized_p, q)
    normalized_q = q_perp/dot(q_perp, q_perp).sqrt()
    P0 = identity-constant*constant.transpose()
    P = P0-normalized_p*normalized_p.transpose()-normalized_q*normalized_q.transpose()
    minus = (P-kernel*P)/2
    full_plus = (P0+kernel)/2
    bulk = identity-origin*origin.transpose()
    E = arb_mat([[constant[i, 0], normalized_q[i, 0]] for i in range(n)])

    negative_work = projection_work = plus_work = zero
    base_total = rank_exact = rank_pressure = rank_velocity = root_removed = zero
    for j, probe in ((a, endpoint_early), (b, endpoint_late)):
        x, test = column(cold[j]), column(probe)
        phi = column([(cold[j][0]*cold[j][0]+4).sqrt()]+[abs(v) for v in cold[j][1:]])
        mu = dot(constant, phi)/2
        velocity = (kernel*phi-x)/2
        if j < b:
            same(velocity, column(cold[j+1])-x)
        same(full_plus*x, (phi+x)/2-mu*constant-kernel*velocity)
        z, h, w = P*x, x-P*x, minus*test
        same(minus*z, -minus*((phi-x)/2+velocity))
        negative_work += dot(w, z)
        projection_work += dot(test, h)
        plus_work += dot((P-minus)*test, z)

        d = [-1]+[1 if positive(v, zero) else -1 for v in cold[j][1:]]
        D = arb_mat([[d[i] if i == k else 0 for k in range(n)] for i in range(n)])
        B = (kernel-D)*P
        pressure = bulk*((D-kernel)*h-2*mu*constant)
        velocity_row = -2*bulk*kernel*velocity
        same(B*z, pressure+velocity_row)
        same(B*w, -(identity+D)*w)

        sigma = one/(8 if j == a else 16)
        row_shift = B*B.transpose()+sigma*sigma*identity
        row_metric = E.transpose()*row_shift.solve(E)
        test_readout = E.transpose()*row_shift.solve(B*w)
        exact_work = dot(test_readout, row_metric.solve(E.transpose()*row_shift.solve(B*z)))
        pressure_work = dot(test_readout, row_metric.solve(E.transpose()*row_shift.solve(pressure)))
        velocity_work = dot(test_readout, row_metric.solve(E.transpose()*row_shift.solve(velocity_row)))
        check_zero(exact_work-pressure_work-velocity_work)
        rank_exact += exact_work
        rank_pressure += pressure_work
        rank_velocity += velocity_work

        sign_gram = B.transpose()*B
        negative_gram = minus*sign_gram*minus
        base_work = dot(w, (negative_gram+sigma*sigma*identity).solve(sigma*sigma*minus*z))
        base_total += base_work
        H = P*(kernel-D)*P
        root = P*D*normalized_p
        shifted = H*H+sigma*sigma*identity
        direct_two = (shifted+root*root.transpose()).solve(sigma*sigma*z)
        check_zero(dot(w, direct_two)-base_work-exact_work)
        root_removed += dot(w, shifted.solve(sigma*sigma*z)-direct_two)

    check_zero(endpoint-negative_work-projection_work-plus_work)
    for name, value in (("full original warm debit", price), ("original joint work before spatial term", original),
                        ("joint work at a and b", endpoint), ("negative-sector endpoint work", negative_work),
                        ("positive-sector pairing", plus_work), ("projection pairing", projection_work),
                        ("filtered Gram base", base_total), ("exact rank-two work", rank_exact),
                        ("row pressure work", rank_pressure), ("row velocity work", rank_velocity),
                        ("one-coordinate restoration", root_removed)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
