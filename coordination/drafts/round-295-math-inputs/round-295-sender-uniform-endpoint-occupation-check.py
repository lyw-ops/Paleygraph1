"""Check the common sender envelope and the nonnegative receiver transfer."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("state", "timing", "r279", "r280", "r281", "r282", "r283", "control", "project")
    with redirect_stdout(StringIO()):
        case = observe(base["setup"], names)
        state, timing, r279, r280, r281, r282, r283, stored, project = (case[key] for key in names)
        original = observe(r283["control"], ("data", "nu", "charge"), state, 2, stored,
                           r282, r281, r279["stages"], r280)
    schur, nu, price = (original[key] for key in ("data", "nu", "charge"))
    n, a, b, T, x, y, K, U, v, H = (state[key] for key in ("n", "a", "b", "T", "x", "z", "K", "U", "v", "H"))
    assert (n, a, b, T, timing["lags"]) == (90, 2, 20, 5, [[1], [2]])
    mask, gram, lifted = (schur[key] for key in ("mask", "gram", "u"))
    add, dot, mul, check_zero, above = (base[key] for key in ("add", "dot", "mul", "zero", "above"))

    assert all(value == 0 for value in state["u2"])
    clip = K(state["B"])
    target = [state["gap"][i]+state["theta"]+state["beta"][i]-clip[i] for i in range(n)]
    z = [zero]*n
    for i in state["S"]:
        z[i] = sum((lifted[j]*gram[j, i] for j in range(n) if j != i
                    and (i-j) % n not in schur["removed"] and not above(abs(gram[j, i]), schur["cutoff"])), zero)
        assert target[i].lower() > 0
        assert (target[i]-H*v[i]).lower() > 0
        check_zero(nu[i]-v[i]/target[i].max(z[i]) if above(z[i], zero) else nu[i])
    capped = mul(nu, z)
    difference = add(v, capped, -one)
    row_bound = sum((v[i]*abs(z[i]-target[i]) for i in state["S"]), zero)/H
    assert (row_bound-dot(difference, difference)).lower() > 0
    f = mul(mask, add(x[a-1], x[b-1], -one))
    early_field = K(f)
    Z = [-value for value in K(mul(mask, U))]
    for value in add(add(early_field, Z), K(add(f, mul(mask, U), -one)), -one):
        check_zero(value)
    t = mul(nu, early_field)
    mask_error = add(t, capped)
    schur_error = add(early_field, z)
    assert (dot(schur_error, schur_error)/H**2-dot(mask_error, mask_error)).lower() > 0

    def weighted_error(left, right):
        return sum((v[i]*abs(left[i]-right[i]) for i in state["S"]), zero)

    for i in state["S"]:
        assert (v[i]*abs(z[i]-target[i])-abs(difference[i]*z[i])).lower() >= -tol
    receiver_product_error = sum((abs((t[i]+v[i])*Z[i]) for i in state["S"]), zero)
    receiver_product_bound = dot(Z, Z).sqrt()*dot(schur_error, schur_error).sqrt()/H
    receiver_product_bound += weighted_error(z, target)+weighted_error(Z, z)
    assert (receiver_product_bound-receiver_product_error).lower() > 0

    h = mul(mask, add(x[a-2], x[b-2], -one))
    late_field = K(h)
    late_error = add(late_field, Z)
    joint_row_error = zero
    for i in state["S"]:
        error = t[i]*late_field[i]-v[i]*target[i]
        check_zero(error-t[i]*late_error[i]+(t[i]+v[i])*Z[i]-v[i]*(Z[i]-target[i]))
        joint_row_error += abs(error)
    joint_row_bound = (dot(t, t)*dot(late_error, late_error)).sqrt()+receiver_product_error+weighted_error(Z, target)
    assert (joint_row_bound-joint_row_error).lower() > 0

    symbol = state["symbol"]
    bank = [sg == -1 and n//gcd(k, n) == 2 for k, sg in enumerate(symbol)]
    negative = [sg == -1 for sg in symbol]
    complement = [sg == -1 and not in_bank for sg, in_bank in zip(symbol, bank)]
    u = add(x[b], x[a], -one)
    left = -dot(t, K(mul(mask, project(u, complement))))-price
    right = -dot(v, K(mul(mask, add(U, project(U, bank), -one))))-price
    receiver_restore = -dot(add(t, v), K(mul(mask, project(u, complement))))
    endpoint_restore = dot(v, K(mul(mask, project(add(u, U), complement))))
    sector_restore = dot(v, K(mul(mask, add(U, project(U, negative), -one))))
    check_zero(left-right-receiver_restore-endpoint_restore-sector_restore)
    print("actual receiver sum norm", dot(add(t, v), add(t, v)).sqrt().str(16),
          "complementary excess with original receiver", left.str(16), "nonnegative receiver form", right.str(16))
    print("two-window absolute row error", joint_row_error.str(16), "explicit bound", joint_row_bound.str(16))

    # Longer, illustrative endpoint lists on the same two physical trajectories.
    windows = (range(1, 8), range(12, 20))
    radius = 2
    orbits = (x, y)
    factors = tuple([[(value+(value**2+(4 if i == 0 else floor4)).sqrt())/2
                      for i, value in enumerate(row)] for row in orbit]
                    for orbit, floor4 in zip(orbits, (zero, 4*one/(n*T))))
    curvature = tuple([add(add(orbit[t+2], orbit[t+1], -2), orbit[t]) for t in range(b-1)] for orbit in orbits)
    starts = tuple(range(window.start+radius, window.stop-radius) for window in windows)
    envelope = [zero]*n
    positive_sites = [i for i in range(1, n) if mask[i].lower() > 0]
    curvature_checks = 0
    for i in positive_sites:
        W = sum((factor[t][i] for factor in factors for window in windows for t in window), zero)
        full_curvature = sum((row[i]**2 for rows in curvature for row in rows), zero)
        bound = W/radius+((2*radius)**3*full_curvature).sqrt()+one/arb(n*T).sqrt()
        for r, orbit in enumerate(orbits):
            for clocks in starts:
                for s in clocks:
                    lo = min(range(s-radius, s), key=lambda t: orbit[t][i].upper())
                    hi = min(range(s+1, s+radius+1), key=lambda t: orbit[t][i].upper())
                    linear = ((hi-s)*orbit[lo][i]+(s-lo)*orbit[hi][i])/(hi-lo)
                    allowance = ((hi-lo)**3*sum((curvature[r][t][i]**2 for t in range(lo, hi-1)), zero)).sqrt()
                    assert (allowance-abs(orbit[s][i]-linear)).lower() >= -tol
                    assert (bound-factors[r][s][i]).lower() > 0
                    envelope[i] = envelope[i].max(factors[r][s][i])
                    curvature_checks += 1
        # Choose different endpoints and floors at different sites after reading the values.
        r_a, s_a = max(((r, t) for r in range(2) for t in starts[0]), key=lambda p: factors[p[0]][p[1]][i].lower())
        r_b, s_b = min(((r, t) for r in range(2) for t in starts[1]), key=lambda p: factors[p[0]][p[1]][i].upper())
        c_a, c_b = factors[r_a][s_a][i], factors[r_b][s_b][i]
        x_a, x_b = orbits[r_a][s_a][i], orbits[r_b][s_b][i]
        check_zero((x_a-x_b)-((c_b-x_b)-(c_a-x_a))-(c_a-c_b))
        assert (envelope[i]-abs(c_a-c_b)).lower() >= -tol
    assert positive_sites and curvature_checks
    print("illustrative sender sites", len(positive_sites), "interpolation checks", curvature_checks,
          "uniform positive-factor envelope norm", dot(envelope, envelope).sqrt().str(16))


if __name__ == "__main__":
    main()
