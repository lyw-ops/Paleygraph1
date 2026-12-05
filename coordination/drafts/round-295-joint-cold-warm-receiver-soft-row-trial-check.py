"""Verify the soft-row minimization and shallow warm trial on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    prior = run_path("coordination/drafts/round-295-joint-cold-receiver-base-gram-mass-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "states", "state", "Z", "Q", "identity", "column", "dot", "check_zero", "receiver", "f", "lam")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], fields)
    n, cold, state, Z, Q, identity, column, dot, check_zero, receiver, f, lam = (fixture[key] for key in fields)
    assert (n, len(Z)) == (90, 40)
    # The inherited physical replay certifies that the paid subspace is zero here.
    floors = (zero, one/(5*n))
    trajectories = (cold, [column(row) for row in state["z"]])
    K = identity-arb_mat([[one/n]*n for _ in range(n)])-2*Q
    Kv = K*receiver
    eta = one/4
    depth = (floors[1]/eta).sqrt()

    def phi(index, j, i):
        x = trajectories[index][j][i, 0]
        if i == 0 or index == 1:
            return (x*x+4*(one if i == 0 else floors[index])).sqrt()
        return abs(x)

    soft_counts = []
    for early, late in ((1, 19), (0, 18), (0, 6), (2, 20)):
        hard, maxima = set(), [zero]*n
        cold_lag = Q*(cold[late]-cold[early])
        energy_bound = zero
        for r, t in ((0, 0), (0, 1), (1, 0), (1, 1)):
            x, y = trajectories[r][early], trajectories[t][late]
            lag = Q*(y-x)
            energy = zero
            for i in range(n):
                denominator = phi(t, late, i)+phi(r, early, i)
                slope = (x[i, 0]+y[i, 0])/denominator if denominator != 0 else -one
                weight = (one+slope)/2
                if i not in Z:
                    if slope.lower() > 0:
                        hard.add(i)
                    maxima[i] = (maxima[i]+weight+abs(maxima[i]-weight))/2
                difference = cold_lag[i, 0]-lag[i, 0]
                energy += weight*(lag[i, 0]*lag[i, 0]+difference*difference)
            energy_bound += 4*energy
        weights = [(one+2*m-abs(one-2*m))/2 if i not in Z else zero for i, m in enumerate(maxima)]
        for i in hard:
            check_zero(weights[i]-1)
        gram_energy = sum((w*cold_lag[i, 0]*cold_lag[i, 0] for i, w in enumerate(weights)), zero)
        assert gram_energy.upper() < energy_bound.lower()

        rows = [i for i, w in enumerate(weights) if w.lower() > 0]
        root_weight = [weights[i].sqrt() for i in rows]
        gram = Q*arb_mat([[weights[i] if i == j else zero for j in range(n)] for i in range(n)])*Q
        mass = lam*dot(f, (gram+lam*identity).solve(f))
        hard_matrix = arb_mat([[int(i == j and i in hard) for j in range(n)] for i in range(n)])
        hard_mass = lam*dot(f, (Q*hard_matrix*Q+lam*identity).solve(f))
        assert mass.upper() < hard_mass.lower()

        dual_matrix = arb_mat([[root_weight[r]*Q[i, j]*root_weight[t]+(lam if r == t else zero)
                               for t, j in enumerate(rows)] for r, i in enumerate(rows)])
        beta = dual_matrix.solve(column([root_weight[r]*f[i, 0] for r, i in enumerate(rows)]))
        alpha = [zero]*n
        for j, i in enumerate(rows):
            alpha[i] = root_weight[j]*beta[j, 0]
        error = f-Q*column(alpha)
        check_zero(mass-dot(error, error)-lam*dot(beta, beta))

        usable = {i for i, w in enumerate(weights) if w.lower() > eta}
        assert hard.issubset(usable)
        warm_at_early, warm_at_late = trajectories[1][early], trajectories[1][late]
        shallow = {i for i in range(1, n) if i not in Z and abs(warm_at_early[i, 0]).upper() < depth.lower()
                   and abs(warm_at_late[i, 0]).upper() < depth.lower()}
        assert shallow.issubset(usable)
        both_negative = sum(warm_at_early[i, 0].upper() < 0 and warm_at_late[i, 0].upper() < 0 and i not in hard
                            for i in shallow)
        soft_counts.append(both_negative)
        trial = column([-Kv[i, 0] if i in usable else zero for i in range(n)])
        trial_residual = f-Q*trial
        penalty = lam*sum((trial[i, 0]*trial[i, 0]/weights[i] for i in usable), zero)
        cost = dot(trial_residual, trial_residual)+penalty
        tail = Kv+trial
        upper_bound = dot(tail, tail)+lam/eta
        assert mass.upper() < cost.lower() and cost.upper() < upper_bound.lower()
        assert (lam/eta-penalty).lower() > -tolerance
        print("pair", (early, late), "hard/usable rows", len(hard), len(usable),
              "two shallow negative endpoints paid", both_negative)
        for name, value in (("hard mass", hard_mass), ("soft mass", mass), ("trial cost", cost)):
            print(name, value.str(13))

    assert any(soft_counts)


if __name__ == "__main__":
    main()
