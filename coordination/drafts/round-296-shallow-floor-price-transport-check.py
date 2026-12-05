"""Certify clipped warm-floor price transport on actual Paley fixtures."""

from runpy import run_path

from flint import arb, ctx


RESIDUAL = run_path("coordination/drafts/round-296-chronological-occupation-residual-check.py")
ZERO, ONE = RESIDUAL["ZERO"], RESIDUAL["ONE"]
add, trace, equal, at_most = (RESIDUAL[key] for key in ("add", "trace", "equal", "at_most"))


def root(value, floor):
    return (value*value+4*floor).sqrt()


def excess(value, floor):
    return 4*floor/(root(value, floor)+abs(value))


def scaled(row, factor):
    return [factor*value for value in row]


def secant(x, z):
    slopes = [(x[0]+z[0])/(root(x[0], ONE)+root(z[0], ONE))]
    for left, right in zip(x[1:], z[1:], strict=True):
        if left >= ZERO and right >= ZERO:
            slopes.append(ONE)
        elif left <= ZERO and right <= ZERO:
            slopes.append(-ONE)
        else:
            assert not (right-left).contains(0), (left, right)
            slopes.append((abs(right)-abs(left))/(right-left))
    return slopes


def original_gate(case, s):
    b, T, G, x = (case[key] for key in ("b", "T", "G", "x"))
    root_T = arb(T).sqrt()
    if s >= b-int((root_T/G).floor().unique_fmpz()):
        return set()
    forward = max(1, int((root_T/G**3).floor().unique_fmpz()))
    accepted = set()
    for i in case["S"]:
        r = -x[b][i]
        depth = sum((abs(x[s+j][i]) for j in range(forward)), ZERO)/forward
        if abs(x[s][i]) < G*G*r/root_T and depth < r/G:
            accepted.add(i)
    return accepted


def transport(forces, slopes, probes, K, dot):
    n = len(probes[0])
    p = [ZERO]*n
    positive, negative = ZERO, ZERO
    for forcing, diagonal, probe in zip(reversed(forces), reversed(slopes), reversed(probes), strict=True):
        rotated = K(p)
        for term, amount in zip(rotated, forcing, strict=True):
            work = term*amount/2
            positive += work.nonnegative_part()
            negative += (-work).nonnegative_part()
        p = [(old+d*new+(1+d)*weight)/2
             for old, d, new, weight in zip(p, diagonal, rotated, probe, strict=True)]
    return positive, negative


def check(case, rho):
    n, T, a, b, x, y, K, dot = (case[k] for k in ("n", "T", "a", "b", "x", "z", "K", "dot"))
    first = a+1
    floor = ONE/(n*T)
    cap = excess(rho, floor)
    z = [[ZERO]*n]
    slopes, forces = [], []
    error_budget = [ZERO]
    active, cold_rows = 0, 0
    for s in range(b):
        state = z[s]
        raw = [excess(value, floor) for value in state[1:]]
        force = [ZERO]+[(value-cap).nonnegative_part() for value in raw]
        forces.append(force)
        for value, amount in zip(state[1:], force[1:], strict=True):
            if abs(value) >= rho:
                equal(amount, ZERO)
                cold_rows += 1
            if amount > ZERO:
                assert abs(value) < rho
                active += 1
        actual_gap = [value-amount for value, amount in zip(raw, force[1:], strict=True)]
        for value in actual_gap:
            at_most(value, cap)
        activation = [root(state[0], ONE)]+[abs(u)+delta for u, delta in zip(state[1:], force[1:], strict=True)]
        updated = scaled(add(state, K(activation)), ONE/2)
        z.append(updated)
        slopes.append(secant(x[s], state))
        delta = add(state, x[s], -1)
        linearized = [d*u+t for d, u, t in zip(slopes[-1], delta, force, strict=True)]
        prediction = scaled(add(delta, K(linearized)), ONE/2)
        for actual, predicted in zip(add(updated, x[s+1], -1), prediction, strict=True):
            equal(actual, predicted)
        error_budget.append(error_budget[-1]+dot(actual_gap, actual_gap).sqrt()/2)
        gap = add(y[s+1], z[s+1], -1)
        at_most(dot(gap, gap).nonnegative_part().sqrt(), error_budget[-1])
        at_most(error_budget[-1], (s+1)/(T*arb(n).sqrt()*rho))

    sites = set(case["S"])
    v = case["v"]
    gates = [original_gate(case, s) if s >= first else set() for s in range(b)]
    physical_gates = RESIDUAL["CONTACT"]["prices"](case, range(first, b))
    all_gated = [[v[i] if i in gates[s] else ZERO for i in range(n)] for s in range(b)]
    all_receiver = [[v[i] if i in sites and s >= first else ZERO for i in range(n)] for s in range(b)]
    warm = trace(y, b, floor, arb(n).sqrt())
    witnessed = ZERO
    for s in range(first, b):
        for i in sites:
            equal(physical_gates[s][i], y[s][i].nonnegative_part() if i in gates[s] else ZERO)
            equal(x[s][i].nonnegative_part(), ZERO)
        fake = [excess(value, floor)/2 for value in x[s][1:]]
        same_state_contact = sum((a*c for a, c in zip(map(abs, x[s][1:]), fake, strict=True)), ZERO)
        at_most(same_state_contact, (n-1)*floor)
        witnessed += sum((v[i]*fake[i-1] for i in sites), ZERO)
    at_most(witnessed, len(range(first, b))*floor.sqrt()*sum(v, ZERO))
    assert active and cold_rows

    gated_price = sum((dot(v, physical_gates[s]) for s in range(first, b)), ZERO)
    full_price = sum((dot(v, warm[s][1]) for s in range(first, b)), ZERO)
    for label, probes, true_price, smoothing in (
        ("gated", all_gated, gated_price, ZERO),
        ("full", all_receiver, full_price, len(range(first, b))*floor.sqrt()*sum(v, ZERO)),
    ):
        surrogate = sum((dot(w, [value.nonnegative_part() for value in state])
                         for w, state in zip(probes, z[:-1], strict=True)), ZERO)
        plus, minus = transport(forces, slopes, probes, K, dot)
        equal(surrogate, plus-minus)
        if case["p"] == 2069:
            assert surrogate > ZERO and plus > ZERO and minus > ZERO
        allowance = sum((dot(w, w).nonnegative_part().sqrt()*budget
                         for w, budget in zip(probes, error_budget[:-1], strict=True)), ZERO)
        at_most(abs(surrogate-true_price), allowance+smoothing)
        print(f"p={case['p']} {label}", "cold rows", cold_rows, "active forcing rows", active,
              "true", true_price.str(11), "clipped", surrogate.str(11),
              "positive and negative work", plus.str(11), minus.str(11),
              "same-state receiver occupation", witnessed.str(11), flush=True)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    check(setup(dict(p=389, T=6, eta="1/200")), ONE/12)
    check(setup(dict(p=2069, T=11, eta="1/200")), ONE/10)
