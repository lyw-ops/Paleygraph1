"""Replay the signed endpoint band and the original masks on genuine fixtures."""

from runpy import run_path

from flint import arb, ctx


RESIDUAL = run_path("coordination/drafts/round-296-chronological-occupation-residual-check.py")
MASK = run_path("coordination/drafts/round-296-persistent-donor-depth-band-check.py")["original_mask"]
ZERO, ONE = RESIDUAL["ZERO"], RESIDUAL["ONE"]
add, trace, split, equal, at_most = (RESIDUAL[key] for key in ("add", "trace", "split", "equal", "at_most"))


def norm(values):
    return sum((value*value for value in values), ZERO).nonnegative_part().sqrt()


def replay(state, M):
    n, a, b, T, K, x, y, U = (state[k] for k in ("n", "a", "b", "T", "K", "x", "z", "U"))
    nroot, root_T = arb(n).sqrt(), arb(T).sqrt()
    cold = trace(x, b+1, ZERO, nroot)
    warm = trace(y, b, ONE/(n*T), nroot)
    amplitude = ONE/(20*T)
    mask = MASK(state, M)
    # At these small T the two illustrated lags exercise the actual keep rule.
    clocks = [a-1, a-2, b-1, b-2]
    keep_level = arb(T)**(-3*ONE/40)
    kept = list(mask)
    kept[0] = ZERO
    for j in range(1, n):
        top = max(record[s][1][j] for record in (cold, warm) for s in clocks)
        if not top <= keep_level*abs(U[j]):
            kept[j] = ZERO
    psi = [value*m for value, m in zip(U, kept, strict=True)]
    shifted = add(cold[b-1][0], cold[a-1][0], -1)
    early_gap = add(x[a], x[a-1], -1)
    late_gap = add(x[b], x[b-1], -1)
    at_most(norm(add(U, shifted, -1)), norm(early_gap)+norm(late_gap))
    for weights in ([ONE]*n, kept):
        original = [v*m for v, m in zip(U, weights, strict=True)]
        reference = [v*m for v, m in zip(shifted, weights, strict=True)]
        clipped = norm(abs(value).min(amplitude) for value in original)
        bound = norm(add(original, reference, -1))+(amplitude*sum(map(abs, reference), ZERO)).sqrt()
        at_most(clipped, bound)

    cold_at_b = [a+c for a, c in zip(cold[b][0], cold[b][1], strict=True)]
    velocity_at_b = [value/2 for value in add(K(cold_at_b), x[b], -1)]
    velocity_at_a = add(x[a+1], x[a], -1)
    positive = split(U, K)[0]
    exact_phase = split(add(velocity_at_b, velocity_at_a, -1), K)[0]
    for actual, expected in zip(positive, exact_phase, strict=True):
        equal(actual, expected)

    flat = max(abs(ker_entry-ONE/n).upper() for ker_entry in state["ker"])
    head_count = int((1/(2*flat)).floor().unique_fmpz())
    ordered = sorted((abs(value) for value in U[1:]), key=lambda value: float(value.mid()), reverse=True)
    high_cut = (ordered[head_count-1]+ordered[head_count])/2
    high = {i for i in range(1, n) if abs(U[i]) > high_cut}
    middle = {i for i in range(1, n) if amplitude <= abs(U[i]) <= high_cut}
    light = set(range(1, n))-high-middle
    assert high and middle and light
    at_most(len(high)*flat, ONE/2)
    head = [value if i in high else ZERO for i, value in enumerate(U)]
    projected_head = norm(split(head, K)[0])
    at_most(norm(head)/2, projected_head)
    mid_norm, light_norm = norm(U[i] for i in middle), norm(U[i] for i in light)
    at_most(projected_head, norm(positive)+abs(U[0])+mid_norm+light_norm)

    q0, q1 = ONE/(M**3*T), M/(4*root_T)
    E = {i for i in range(n) if state["W"][i] <= M**3*abs(U[i])
         and q0 < (-x[b][i] if i in state["S"] else abs(U[i])) <= q1}
    deep = {i for i in E & middle if state["u2"][i] > ZERO}
    tame = E & middle-deep
    clipped_out = {i for i in tame if abs(state["F"][i]) <= q0}
    theta = state["theta"]
    L_K = nroot*max(abs(value).upper() for value in state["ker"])
    # Use the cap and norm comparisons in (2), allowing exact fixture ties.
    u0, B_clip = state["u0"], state["B"]
    for i in tame:
        at_most(B_clip[i], abs(U[i])+u0[i])
        extra = q0 if i in clipped_out else ZERO
        at_most(abs((1-mask[i])*U[i]), B_clip[i]+u0[i]+extra)
    if deep:
        t1 = (ONE/(T*state["G"]*state["G"])).max(2*L_K*norm(cold[b][0])**2/theta/nroot)
        at_most(norm(U[i] for i in deep), high_cut*norm(cold[b][0])/t1)
    lost_keep = norm((mask[i]-kept[i])*U[i] for i in middle)
    difference = norm(psi[i]-U[i] for i in middle)
    error = norm(U[i] for i in middle-E)+norm(U[i] for i in deep)+norm(B_clip[i] for i in tame)
    error += norm(u0[i] for i in tame)+q0*arb(len(clipped_out)).sqrt()+lost_keep
    at_most(difference, error)
    assert norm(psi[i] for i in middle) > ZERO
    print(f"p={state['p']} M={M} high={len(high)} middle={len(middle)}",
          "U and kept band norms", mid_norm.str(11), norm(psi[i] for i in middle).str(11),
          "measured transfer loss and upper bound", difference.str(11), error.str(11),
          "measured keep deletion", lost_keep.str(11), flush=True)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    replay(setup(dict(p=389, T=6, eta="1/200")), 4)
    replay(setup(dict(p=2069, T=11, eta="1/200")), 4)
