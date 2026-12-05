"""Check the selected lag energy and frozen price on the p=181 control."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-lag-sign-gram-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "cold", "state", "price", "full_price", "prefix_return", "delta_comparator",
              "probe", "identity", "kernel", "minus", "plus", "activation", "column", "dot", "same",
              "check_zero", "positive")
    with redirect_stdout(StringIO()):
        replay = observe(prior["main"], fields)
    n, a, b, cold, state, price, full_price, prefix, comparator, probe, identity, K, minus, plus, activation, column, dot, same, check_zero, above = (
        replay[key] for key in fields)
    assert (n, a, b) == (90, 2, 20)
    q, ell = 2, b-a
    states = [column(row) for row in cold]
    lag = [states[s+ell]-states[s] for s in range(a+1)]
    check_zero(price+dot(comparator, lag[a]))
    exact = -full_price-dot(probe, lag[a])
    kappa = one/16

    for label, starts in (("original late block", tuple(range(a-q, a-(3*q+3)//4+1))),
                          ("illustrative two-pair block", (0, 1))):
        energies = {}
        for s in starts:
            v = lag[s+1]-lag[s]
            loss = dot(lag[s], lag[s])-dot(lag[s+1], lag[s+1])
            dissipation = -dot(lag[s], v)
            check_zero(2*dissipation-loss-dot(v, v))
            assert loss > dot(v, v) and dissipation > zero
            energies[s] = dissipation
        norm_drop = dot(lag[starts[0]], lag[starts[0]])-dot(lag[starts[-1]+1], lag[starts[-1]+1])
        assert sum(energies.values(), zero).upper() < norm_drop.lower()
        s = max(starts)
        for candidate in starts:
            if energies[candidate].upper() < energies[s].lower():
                s = candidate
        assert all(s == t or energies[s].upper() < energies[t].lower() for t in starts)

        early, late = states[s], states[s+ell]
        phi_a, phi_b = activation(cold[s]), activation(cold[s+ell])
        secant = []
        for i in range(n):
            denom = phi_b[i, 0]+phi_a[i, 0]
            secant.append((late[i, 0]+early[i, 0])/denom if denom != 0 else -one)
        D = arb_mat([[secant[i] if i == j else 0 for j in range(n)] for i in range(n)])
        same(D*lag[s], phi_b-phi_a)
        same(2*(lag[s+1]-lag[s]), K*D*lag[s]-lag[s])
        hard = [above(value, zero) for value in secant]
        receiver = set(state["S"])
        forced = [int(hard[i] and i not in receiver) for i in range(n)]
        assert all(forced[i] == 0 for i in receiver)
        mask = arb_mat([[forced[i] if i == j else 0 for j in range(n)] for i in range(n)])
        raw_mask = arb_mat([[int(hard[i]) if i == j else 0 for j in range(n)] for i in range(n)])
        u_minus, u_plus = minus*lag[s], plus*lag[s]
        raw_energy = dot(u_plus, (identity-raw_mask)*u_plus)+dot(u_minus, raw_mask*u_minus)
        assert raw_energy.upper() < (2*energies[s]).lower()
        gram = minus*mask*minus
        energy = dot(u_minus, gram*u_minus)
        passed = (gram+kappa*identity).solve(kappa*u_minus)
        tail = u_minus-passed
        assert (energy/(4*kappa)-dot(tail, tail)).lower() > 0
        filtered = -full_price-dot(probe, passed)
        error_shift, error_cut = -dot(probe, lag[a]-lag[s]), -dot(probe, tail)
        check_zero(exact-filtered-error_shift-error_cut)
        matched = prefix-dot(probe-minus*comparator, passed)
        comparator_drift = dot(comparator, lag[a]-lag[s])
        check_zero(filtered-matched-comparator_drift-dot(comparator, u_plus+tail))

        print(label, "start", s, "candidate energies", [energies[t].str(11) for t in starts],
              "receiver overrides", sum(int(hard[i]) for i in receiver))
        for name, value in (("selected Gram energy", energy), ("norm drop", norm_drop),
                            ("filtered comparison", filtered), ("shift error", error_shift),
                            ("filter error", error_cut), ("matched comparator", matched)):
            print(name, value.str(13))


if __name__ == "__main__":
    main()
