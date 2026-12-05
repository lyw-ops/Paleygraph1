"""Replay the translated price contrast on the genuine p=389 trajectory."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import acb, arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    r279 = run_path("research/paley-279-signed-retention-rate-gap-check.py")
    with redirect_stdout(StringIO()):
        state = r279["setup"]()(dict(p=389, T=6, eta="1/200"))
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    add, dot, mul, above, check_zero = (base[k] for k in ("add", "dot", "mul", "above", "zero"))
    n, T, a, b, x, U, S, H, v, K, symbol = (
        state[k] for k in ("n", "T", "a", "b", "x", "U", "S", "H", "v", "K", "symbol")
    )
    assert (n, a, b, len(S)) == (194, 2, 24, 18)
    assert all(value == 0 for value in state["u2"])
    M, q, prefix_cut, cap_factor = 4, 2, 1, one/128
    gamma = arb(T)**(-3*one/40)
    threshold = one/(M**3*T)
    upper = M/(4*arb(T).sqrt())
    receiver = set(S)
    mask = [zero]*n
    full = set()
    for i in range(1, n):
        depth = -x[b][i] if i in receiver else abs(U[i])
        if (above(state["W"][i], M**3*abs(U[i])) or not above(depth, threshold)
                or above(depth, upper) or not above(abs(state["F"][i]), threshold)):
            continue
        height = zero
        for k in range(prefix_cut+1, q+1):
            for t in (a-k, b-k):
                height = height.max(state["cold"][t][i]).max(state["warm"][t][i])
        if above(height, gamma*abs(U[i])):
            continue
        if state["B"][i] == zero:
            mask[i] = one
            if i in receiver and not above(-x[b][i], state["t1"]):
                full.add(i)
        else:
            mask[i] = state["F"][i]/state["diff"][i]
    assert len(full) == 16

    psi = mul(mask, U)
    Y = [-value for value in K(psi)]
    theta = state["theta"]
    prefix = K(state["B"])
    price = [theta+beta-clip for beta, clip in zip(state["beta"], prefix, strict=True)]
    target = add(state["gap"], price)
    error = add(Y, target, -one)
    residual = add(target, psi, -one)
    signed_price = [-value for value in prefix]
    weighted_error = sum((v[i]*abs(error[i]) for i in S), zero)
    counting_error = sum((error[i]*error[i] for i in S), zero).sqrt()
    weighted_warm = zero
    for i in full:
        extra = state["omega"][i]-state["beta"][i]+x[a][i].max(zero)
        assert extra.lower() >= -tol
        check_zero(signed_price[i]-residual[i]-extra)
        weighted_warm += v[i]*extra

    # Keep the actual shift of the largest signed-price difference on these receivers.
    def contrast(d):
        diffs = [signed_price[i]-signed_price[(i+d) % n] for i in full if (i+d) % n in full]
        return sum((x*x for x in diffs), zero)

    d = max(range(1, n), key=lambda shift: contrast(shift).lower())
    assert contrast(d) > 0
    pairs = [(i, (i+d) % n) for i in sorted(full) if (i+d) % n in full]
    assert pairs
    frequency = acb.dft(psi)

    def project(keep):
        arr = acb.dft([value if allowed else acb(0) for value, allowed in zip(frequency, keep, strict=True)], inverse=True)
        assert all(value.imag.contains(0) for value in arr)
        return [value.real for value in arr]

    exact_plus = project([sg == 1 for sg in symbol])
    mean = sum(psi, zero)/n
    for value in add(add(add(Y, psi, -one), [mean]*n), exact_plus, 2):
        check_zero(value)

    def harmonic_weight(k):
        phase = (2*((k*d) % n)*one/n).sin_pi()
        cosine = (2*((k*d) % n)*one/n).cos_pi()
        return ((phase*phase)+(one-cosine)*(one-cosine)).nonnegative_part().sqrt()

    def shifted(row):
        return [value-row[(i+d) % n] for i, value in enumerate(row)]

    def capped_difference(row, allowance):
        score = zero
        for i, j in pairs:
            height = (abs(row[i]-row[j])-allowance).max(zero)
            cap = cap_factor*H*v[i].min(v[j])
            clipped = height.min(cap)
            score += clipped*clipped
        return score

    def uncapped_difference(row, allowance):
        values = [(abs(row[i]-row[j])-allowance).max(zero) for i, j in pairs]
        return dot(values, values).nonnegative_part().sqrt()

    example_order = next(k for k in range(1, n//2) if symbol[k] == 1 and (k*d) % n)
    c = dot(psi, U)/dot(U, U)
    assert zero < c < one
    mean_U = sum(U, zero)/n
    positive_U = [(u-mean_U+ku)/2 for u, ku in zip(U, K(U), strict=True)]
    mask_change = shifted(add(psi, U, -c))
    mask_bound = 2*dot(mask_change, mask_change).sqrt()+4*dot(positive_U, positive_U).sqrt()
    for removed in (set(), {example_order, (-example_order) % n}):
        z = [-2*value for value in shifted(project([sg == 1 and k not in removed for k, sg in enumerate(symbol)]))]
        leakage = 2*sum((harmonic_weight(k)*abs(frequency[k]) for k in removed), zero)/arb(n).sqrt()
        for difference, filtered in zip(shifted(add(Y, psi, -one)), z, strict=True):
            assert (leakage-abs(difference-filtered)).lower() >= -tol
        energy = 4*sum((harmonic_weight(k)*harmonic_weight(k)*abs(f)*abs(f)
                        for k, f in enumerate(frequency) if symbol[k] == 1 and k not in removed), zero)/n
        check_zero(dot(z, z)-energy)
        assert (mask_bound-energy.sqrt()).lower() > 0
        paired = capped_difference(residual, leakage)
        priced = capped_difference(signed_price, leakage)
        assert (energy+4*cap_factor*H*weighted_error-paired).lower() > 0
        assert (energy+4*cap_factor*H*(weighted_error+weighted_warm)-priced).lower() > 0
        assert (energy.sqrt()+2*counting_error-uncapped_difference(residual, leakage)).lower() > 0
        if not removed:
            assert priced > 0
            print("shift", d, "fully retained pairs", len(pairs), "positive sector energy", energy.str(16),
                  "capped price contrast", priced.str(16), "unclipped price contrast", contrast(d).str(16))
        else:
            assert leakage > 0
            print("discarded frequencies", sorted(removed), "pointwise field allowance", leakage.str(16))


if __name__ == "__main__":
    main()
