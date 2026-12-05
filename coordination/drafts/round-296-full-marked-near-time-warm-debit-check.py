"""Verify the shifted physical losses and reconstruct the original warm debit."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


COMMON = run_path("coordination/drafts/round-296-full-marked-warm-debit-cold-depth-check.py")
ZERO, ONE = COMMON["ZERO"], COMMON["ONE"]
activation, equal, at_most, sub, average = (
    COMMON[name] for name in ("activation", "equal", "at_most", "sub", "average")
)


def trace(path, b, floor, root_n):
    result = []
    for row in path[:b]:
        phi = activation(row, floor)
        A = [(p-u)/2 for p, u in zip(phi, row, strict=True)]
        C = [(p+u)/2 for p, u in zip(phi, row, strict=True)]
        result.append((A, C, sum(phi, ZERO)/(2*root_n)))
    return result


def losses(cold, warm, x, y, left, right, j, floor_gap, dot):
    initial = sub(y[left], x[left+j])
    final = sub(y[right], x[right+j])
    contacts, increments, fluctuations = ZERO, ZERO, ZERO
    for s in range(left, right):
        A, C, mean_x = cold[s+j]
        A_y, C_y, mean_y = warm[s]
        contact = dot(A, C_y)+dot(C, A_y)-2
        at_most(ZERO, contact)
        contacts += contact
        delta = sub(sub(y[s+1], y[s]), sub(x[s+j+1], x[s+j]))
        increments += dot(delta, delta)
        gap = mean_y-mean_x
        fluctuations += gap*gap
    total = increments + 2*fluctuations + 2*contacts
    equal(total, dot(initial, initial)-dot(final, final)+2*(right-left)*floor_gap)
    return contacts, total


def local_charges(cold, warm, x, y, K, dot, a, m, floor_gap):
    h = m-a
    mean_A = average([A for A, _, _ in cold[a:m]])
    mean_C = average([C for _, C, _ in cold[a:m]])
    mean = sum((mu for _, _, mu in cold[a:m]), ZERO)/h
    w = K([u+v for u, v in zip(mean_A, mean_C, strict=True)])
    d = sub(x[m], x[a])
    for factors, path, gap in ((cold, x, ZERO), (warm, y, floor_gap)):
        for s in range(a, m):
            A, C, mu = factors[s]
            step = sub(path[s+1], path[s])
            left, right = sub(path[s], w), sub(path[s+1], w)
            contact = dot(A, mean_C)+dot(C, mean_A)-2
            charge = contact+dot(step, step)/2+(mu-mean)*(mu-mean)
            at_most(ZERO, charge)
            equal(charge, (dot(left, left)-dot(right, right))/2
                  + mean*mean+gap-1+dot(path[s], d)/h)


def shifted_contacts(state, width):
    n, a, b, T, G = (state[key] for key in ("n", "a", "b", "T", "G"))
    x, y, dot = (state[key] for key in ("x", "z", "dot"))
    root_n = arb(n).sqrt()
    cold, warm = trace(x, b, ZERO, root_n), trace(y, b, ONE/(n*T), root_n)
    floor_gap = (n-1)*ONE/(n*T)
    q = int((arb(a)/G).floor().unique_fmpz())
    m = b-q
    local_charges(cold, warm, x, y, state["K"], dot, a, m, floor_gap)
    budget_contact = ZERO
    for j in range(-width, width+1):
        left, right = max(0, -j), min(b, b-j)
        contact, _ = losses(cold, warm, x, y, left, right, j, floor_gap, dot)
        at_most(contact, abs(j)*(ONE+floor_gap)+b*floor_gap)
        budget_contact += contact
    cold_short, cold_far = ZERO, ZERO
    displacement = sub(x[m], x[a])
    endpoint_norm = dot(displacement, displacement).sqrt()
    for j in range(1, width+1):
        _, loss = losses(cold, cold, x, x, a, m-j, j, ZERO, dot)
        at_most(loss, arb(2*j))
        cold_short += loss/(m-a)
        far_lag = m-a-j
        _, loss = losses(cold, cold, x, x, a, m-far_lag, far_lag, ZERO, dot)
        at_most(loss, 4*endpoint_norm*arb(2*j).sqrt()+4*j)
        cold_far += loss/(m-a)
    at_most(cold_short, arb(width*(width+1))/(m-a))

    # Use the existing original debit controls before forming any new observations.
    root_T = arb(T).sqrt()
    window = max(1, int((root_T/(G*G*G)).floor().unique_fmpz()))
    cutoff = b-int((root_T/G).floor().unique_fmpz())
    assert cutoff <= m
    exact_width = max(1, int((arb(a)/(G*G)).floor().unique_fmpz()))
    beta, v, H = (state[key] for key in ("beta", "v", "H"))
    overlap, weighted, selected, forward = ZERO, ZERO, ZERO, ZERO
    count = 0
    for i in state["S"]:
        depth = -x[b][i]
        debit = ZERO
        for s in range(a+1, cutoff):
            mean = sum((abs(x[s+j][i]) for j in range(window)), ZERO)/window
            if abs(x[s][i]) < G*G*depth/root_T and mean < depth/G and y[s][i] > ZERO:
                count += 1
                debit += y[s][i]
                nearby = sum((cold[s+j][0][i] for j in range(-width, width+1)
                              if 0 <= s+j < b), ZERO)/(2*width+1)
                assert s+exact_width <= b
                forward_mean = sum((abs(x[s+j][i]) for j in range(exact_width)), ZERO)/exact_width
                equal(forward_mean, sum((cold[s+j][0][i] for j in range(exact_width)),
                                        ZERO)/exact_width)
                overlap += y[s][i]*nearby
                weighted += v[i]*y[s][i]*nearby/depth
                if nearby >= depth/16:
                    selected += v[i]*y[s][i]
                if forward_mean >= depth/G:
                    forward += v[i]*y[s][i]
        equal(debit, beta[i])
    at_most(overlap, budget_contact/(2*width+1))
    at_most(H*weighted, overlap)
    at_most(H*selected/16, overlap)
    at_most(forward, dot(v, beta))
    if state["p"] == 2069:
        assert count > 0 and overlap > ZERO
    print(f"p={state['p']}, signed lags -{width} to {width}",
          "cold short-lag budget", cold_short.str(12),
          "cold far-lag budget", cold_far.str(12),
          "admitted warm visits", count, "warm price", dot(v, beta).str(12),
          "two-sided cold-depth overlap", overlap.str(12),
          "two-sided debit above r/16", selected.str(12),
          "longer forward gate charge", forward.str(12))


def main():
    ctx.prec = 1024
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    marked = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]
    with redirect_stdout(StringIO()):
        case = observe(marked["main"], ("case",))["case"]
        warm = setup()(dict(p=2069, T=11, eta="1/200"))
    shifted_contacts(case["s"], 4)
    shifted_contacts(warm, 8)


if __name__ == "__main__":
    main()
