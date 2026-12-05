"""Verify the common smooth block filter and receiver overlaps on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-lag-sign-gram-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "cold", "state", "probe", "full_price", "identity", "kernel", "minus", "plus",
              "activation", "column", "dot", "same", "check_zero", "positive")
    with redirect_stdout(StringIO()):
        data = observe(prior["main"], fields)
    n, a, b, cold, state, probe, full_price, identity, K, minus, plus, activate, column, dot, same, check_zero, above = (
        data[key] for key in fields)
    assert (n, a, b) == (90, 2, 20)
    # Both illustrative blocks contain one genuine pair on the old fixture.
    ell, kappa, delta = b-a, one/16, one/8
    states = [column(row) for row in cold]
    u = states[b]-states[a]
    reference = minus*u
    persistent_negative = {i for i in range(1, n)
                           if all(not above(cold[s][i], zero) for s in range(a+1, b))}
    assert set(state["S"]).issubset(persistent_negative)
    deficits, masks, state_bounds = [], [], []
    for s in (1, 0):
        early, late = states[s], states[s+ell]
        lag = late-early
        v = states[s+ell+1]-states[s+1]-lag
        dissipation = -dot(lag, v)
        phi_a, phi_b = activate(cold[s]), activate(cold[s+ell])
        slopes = []
        for i in range(n):
            denom = phi_b[i, 0]+phi_a[i, 0]
            slopes.append((late[i, 0]+early[i, 0])/denom if denom != 0 else -one)
        D = arb_mat([[slopes[i] if i == j else 0 for j in range(n)] for i in range(n)])
        same(2*v, K*D*lag-lag)
        exposed = [int(i not in persistent_negative and above(slopes[i], zero)) for i in range(n)]
        mask = arb_mat([[exposed[i] if i == j else 0 for j in range(n)] for i in range(n)])
        gram = minus*mask*minus
        state_s = minus*lag
        assert (2*dissipation-dot(state_s, gram*state_s)).lower() > 0
        selected = (gram+kappa*identity).solve(kappa*minus)
        deficits.append(minus-selected)
        masks.append(mask)
        drift = reference-state_s
        state_bounds.append(4*dissipation/kappa+2*dot(drift, drift))

    common = (deficits[0]+deficits[1])/2
    energy = dot(reference, common*reference)
    assert energy.upper() < (sum(state_bounds, zero)/2).lower()
    smooth = (common+delta*identity).solve(delta*minus)
    kept = smooth*reference
    tail = reference-kept
    assert (energy/(4*delta)-dot(tail, tail)).lower() > 0
    assert (delta*dot(reference, reference)/4-dot(kept, common*kept)).lower() > 0
    for mask in masks:
        assert ((2*kappa+delta)*dot(reference, reference)-dot(kept, mask*kept)).lower() > 0

    receiver = column(state["v"])
    raw_receiver = -dot(receiver, u)
    folded_receiver = smooth*minus*receiver
    common_receiver = -dot(folded_receiver, reference)
    check_zero(raw_receiver-common_receiver+dot(receiver, plus*u+tail))
    assert (dot(folded_receiver, folded_receiver)*dot(reference, reference)-common_receiver*common_receiver).lower() > 0
    original = -full_price-dot(probe, reference)
    filtered = -full_price-dot(probe, kept)
    check_zero(original-filtered+dot(probe, tail))
    print("persistent negative coordinates", len(persistent_negative))
    for name, value in (("common quadratic loss", energy), ("raw receiver pairing", raw_receiver),
                        ("filtered receiver pairing", common_receiver),
                        ("filtered receiver norm", dot(folded_receiver, folded_receiver).sqrt()),
                        ("full-price comparison", filtered), ("signed restoration", -dot(probe, tail))):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
