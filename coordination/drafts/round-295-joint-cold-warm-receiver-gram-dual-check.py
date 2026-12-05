"""Replay the four physical secants and the exact positive-row dual on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-receiver-base-gram-mass-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "ell", "states", "state", "Z", "masks", "Q", "identity", "column", "dot",
              "check_zero", "receiver", "f", "lam", "masses")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], fields)
    n, a, b, ell, cold, state, Z, masks, Q, identity, column, dot, check_zero, receiver, f, lam, cold_mass = (
        fixture[name] for name in fields)
    assert (n, a, b, len(Z)) == (90, 2, 20, 40)
    # The inherited replay certifies that the paid persistent zero space is empty here.
    floors = (zero, one/(5*n))
    states = (cold, [column(row) for row in state["z"]])
    P0 = identity-arb_mat([[one/n]*n for _ in range(n)])
    K = P0-2*Q
    Q_plus = P0-Q
    Kv = K*receiver
    mean = sum((receiver[i, 0] for i in range(n)), zero)/n

    def activation(index, j):
        row = states[index][j]
        return [(row[i, 0]*row[i, 0]+4*(one if i == 0 else floors[index])).sqrt()
                if i == 0 or index == 1 else abs(row[i, 0]) for i in range(n)]

    masses = []
    pairs = ((0, 1, 1+ell), (1, 0, ell), (None, 0, 6))
    for index, s, later in pairs:
        union = set()
        positive_energies = []
        cold_rows = set()
        for r, t in ((0, 0), (0, 1), (1, 0), (1, 1)):
            early, late = states[r][s], states[t][later]
            u = late-early
            velocity = states[t][later+1]-states[r][s+1]-u
            early_phi, late_phi = activation(r, s), activation(t, later)
            slope, residual = [], []
            for i in range(n):
                denom = early_phi[i]+late_phi[i]
                slope.append((early[i, 0]+late[i, 0])/denom if denom != 0 else -one)
                residual.append(4*(floors[t]-floors[r])/denom if i and denom != 0 else zero)
            d = arb_mat([[slope[i] if i == j else 0 for j in range(n)] for i in range(n)])
            rho = column(residual)
            for entry in (2*velocity-K*(d*u+rho)+u).entries():
                check_zero(entry)
            assert (arb(4)/5-dot(rho, rho)).lower() > 0
            plus, minus = Q_plus*u, Q*u
            soft_energy = (dot(plus, (identity-d)*plus)+dot(minus, (identity+d)*minus))/2
            check_zero(soft_energy+dot(u, velocity)-dot(K*u, rho)/2)
            positive = {i for i in range(n) if slope[i].lower() > 0}
            assert all(i in positive or slope[i].upper() <= 0 for i in range(n))
            hard_energy = sum((minus[i, 0]*minus[i, 0] for i in positive), zero)
            assert (2*soft_energy-hard_energy).lower() > 0
            positive_energies.append(hard_energy)
            union.update(positive.difference(Z))
            if r == t == 0:
                cold_rows = positive.difference(Z)

        envelope = {i for i in range(n) if i not in Z and
                    (max(states[0][s][i, 0], states[1][s][i, 0])
                     + max(states[0][later][i, 0], states[1][later][i, 0])).lower() > 0}
        assert union == envelope
        positive_sites = sorted(union)
        R = arb_mat([[int(i == j and i in union) for j in range(n)] for i in range(n)])
        gram = Q*R*Q
        value = lam*dot(f, (gram+lam*identity).solve(f))
        coeff_matrix = arb_mat([[Q[i, j]+(lam if i == j else zero) for j in positive_sites]
                                for i in positive_sites])
        physical_rhs = column([-(Kv[i, 0]+mean)/2 for i in positive_sites])
        check_zero(sum((abs(f[i, 0]-physical_rhs[j, 0]) for j, i in enumerate(positive_sites)), zero))
        coefficients = coeff_matrix.solve(physical_rhs)
        alpha = [zero]*n
        for j, i in enumerate(positive_sites):
            alpha[i] = coefficients[j, 0]
        alpha = column(alpha)
        error = f-Q*alpha
        check_zero(value-dot(error, error)-lam*dot(alpha, alpha))
        trial = -R*Kv
        trial_error = f-Q*trial
        trial_cost = dot(trial_error, trial_error)+lam*dot(trial, trial)
        assert value.upper() < trial_cost.lower()
        if index is None:
            assert union.difference(cold_rows) == {11, 17, 73, 79}
            cold_mask = arb_mat([[int(i == j and i in cold_rows) for j in range(n)] for i in range(n)])
            cold_only = lam*dot(f, (Q*cold_mask*Q+lam*identity).solve(f))
            assert value.upper() < cold_only.lower()
            print("illustrative earlier cold-only mass", cold_only.str(13))
        else:
            assert (cold_mass[index]-value).lower() > -arb("1e-50")
            assert len(cold_rows) == sum(masks[index][i, i] == 1 for i in range(n))
            masses.append(value)
        print("pair", (s, later), "cold/union positive rows", len(cold_rows), len(union),
              "four secant energies", [energy.str(10) for energy in positive_energies])
        print("union receiver mass", value.str(13), "explicit trial cost", trial_cost.str(13))

    print("mean union mass", (sum(masses, zero)/len(masses)).str(13))


if __name__ == "__main__":
    main()
