"""Check the signed energy certificate on the genuine p=181 control."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    with redirect_stdout(StringIO()):
        state, fields, timing, *_ = base["setup"]()
    n, H, v, sites, K, U = (state[key] for key in ("n", "H", "v", "S", "K", "U"))
    dot, check_zero, above = (base[key] for key in ("dot", "zero", "above"))
    assert (n, sites, timing["lags"]) == (90, [26, 64], [[1], [2]])
    assert all(value == 0 for value in state["u2"])
    prefix = K(state["B"])
    price = [state["theta"]+state["beta"][i]-prefix[i] for i in range(n)]
    D = [mask*value for mask, value in zip(fields["mask"], U, strict=True)]
    signs = (1, -1)
    supports = [[i for i in range(n) if above(sign*D[i], zero)] for sign in signs]
    radii = [sum((D[i]*D[i] for i in support), zero).sqrt() for support in supports]
    first_norms = [sum((abs(D[i]) for i in support), zero) for support in supports]
    Y = [-value for value in K(D)]
    delta = one/4
    threshold = [price[i]+(one-delta)*H*v[i] for i in range(n)]
    assert all(threshold[i] > 0 for i in sites)
    w = [H*v[i]*v[i]/threshold[i] if i in sites else zero for i in range(n)]
    for i in sites:
        check_zero(w[i]*threshold[i]-H*v[i]*v[i])

    good = [i for i in sites if above(Y[i], threshold[i])]
    bad_mass = sum((v[i]*v[i] for i in sites if i not in good), zero)
    actual_positive = sum((w[i]*Y[i].max(zero) for i in sites), zero)
    assert (actual_positive-H*(one-bad_mass)).lower() > -tol
    energy_bound = weighted_bound = capped_bound = unsigned = box_output = zero
    for count in range(1, len(sites)+1):
        for subset in combinations(sites, count):
            probe = [w[i] if i in subset else zero for i in range(n)]
            kp = K(probe)
            actual = dot(probe, Y)
            check_zero(actual+dot(kp, D))
            box_output = box_output.max(actual)
            bound = zero
            bounded_first = zero
            bounded_cap = zero
            extremal = [zero]*n
            energy_along_row = zero
            for sign, support, radius, length in zip(signs, supports, radii, first_norms, strict=True):
                upper_coeff = [(-sign*kp[i]).max(zero) for i in support]
                coefficient_norm = dot(upper_coeff, upper_coeff).sqrt()
                assert coefficient_norm > 0
                bound += radius*coefficient_norm
                energy_along_row += sum((kp[i]*kp[i] for i in support), zero)
                for i, c in zip(support, upper_coeff, strict=True):
                    extremal[i] = sign*radius*c/coefficient_norm
                cap = zero
                for value in upper_coeff:
                    cap = cap.max(value)
                options = []
                for fraction in (zero, one/8, one/4, one/2, one):
                    t = cap*fraction
                    excess = [(value-t).max(zero) for value in upper_coeff]
                    excess_norm = dot(excess, excess).nonnegative_part().sqrt()
                    options.append(t*length+radius*excess_norm)
                best = options[0]
                for value in options[1:]:
                    best = best.min(value)
                bounded_first += best
                scale = coefficient_norm/radius
                cap_candidates = []
                for factor in (one/4, one/2, one, 2*one):
                    multiplier = factor*scale
                    amounts = [(coefficient/multiplier).min(abs(U[i]))
                               for i, coefficient in zip(support, upper_coeff, strict=True)]
                    cap_candidates.append(multiplier*radius*radius/2+dot(upper_coeff, amounts)
                                          -multiplier*dot(amounts, amounts)/2)
                best_cap = cap_candidates[0]
                for value in cap_candidates[1:]:
                    best_cap = best_cap.min(value)
                bounded_cap += best.min(best_cap)
            check_zero(-dot(K(extremal), probe)-bound)
            assert (bound-actual).lower() > 0
            assert (bounded_first-actual).lower() > 0
            assert (bounded_cap-actual).lower() > 0
            energy_bound = energy_bound.max(bound)
            weighted_bound = weighted_bound.max(bounded_first)
            capped_bound = capped_bound.max(bounded_cap)
            unsigned = unsigned.max(dot(D, D).sqrt()*energy_along_row.sqrt())
    check_zero(box_output-actual_positive)
    weak_lower = one-unsigned/H
    lower = one-energy_bound/H
    joint_lower = one-weighted_bound/H
    capped_lower = one-capped_bound/H
    print("unsigned squared-mass lower bound", weak_lower.str(16),
          "sign-specific lower bound", lower.str(16), "with first norms", joint_lower.str(16),
          "with amplitude caps", capped_lower.str(16))
    print("actual missed receiver mass", bad_mass.str(16), "subsets tested", (1 << len(sites))-1)
    assert zero < weak_lower < lower < bad_mass+tol
    assert (joint_lower-lower).lower() >= -tol and joint_lower < bad_mass+tol
    assert joint_lower < capped_lower < bad_mass+tol


if __name__ == "__main__":
    main()
