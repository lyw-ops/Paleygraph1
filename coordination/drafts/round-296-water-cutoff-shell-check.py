"""Replay the common cutoff shell and the paired deep price change."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import isqrt
from runpy import run_path

from flint import arb, ctx


def rational_deep_control():
    n, T, G, M = 8, 2**20, 16, 4
    q = Fraction(1, M**3*T)
    t1, theta = Fraction(1, 4096), Fraction(1, 128)
    row, r, R = 4, 3*theta/2, theta
    high = M**2*Fraction(1, T*1024)/R**2
    timed, rectangle = {2, 6}, {3, 5}
    donors = timed | rectangle
    u2 = [Fraction(1, 2048) if j in donors else Fraction(0) for j in range(n)]
    A_a = [q if j in timed else 2*q if j in rectangle else Fraction(0) for j in range(n)]
    U = [late-early for late, early in zip(u2, A_a, strict=True)]
    W = [2*G**3*q if j in rectangle else Fraction(0) for j in range(n)]
    level = q
    F = [-min(early, level) for early in A_a]
    gamma = [-f/early if early else Fraction(0) for f, early in zip(F, A_a, strict=True)]

    def K(x):
        mean = sum(x)/n
        return [mean-value for value in x]

    J = []
    for j in range(n):
        passed_time = W[j] <= G**3*abs(F[j])
        in_rectangle = (r <= M*theta and not passed_time and W[j] <= M**3*abs(U[j])
                        and gamma[j] > Fraction(1, G) and U[j] > 0 and 0 < u2[j] <= M*t1
                        and A_a[j] <= Fraction(M**3, G**2)*u2[j])
        J.append((passed_time and abs(F[j]) <= high) or in_rectangle)
        if j in donors:
            assert passed_time == (j in timed) and in_rectangle == (j in rectangle)
            assert abs(F[j]) == q

    old = [c if abs(f) > q else Fraction(0) for c, f in zip(gamma, F, strict=True)]
    new = [c if abs(f) > q/2 else Fraction(0) for c, f in zip(gamma, F, strict=True)]
    delta = [new_j-old_j for new_j, old_j in zip(new, old, strict=True)]
    assert all(old[j] == 0 < new[j] for j in donors)
    field = -K([d*u for d, u in zip(delta, U, strict=True)])[row]
    price = -K([d*ok*u for d, ok, u in zip(delta, J, u2, strict=True)])[row]
    expected = K([d*early for d, early in zip(delta, A_a, strict=True)])[row]
    assert field-price == expected == q/2
    assert abs(field)/(field-price) == 24575
    print("rational plateau: field change", field, "price change", price,
          "priced change", field-price, "field/priced ratio", abs(field)/(field-price))


def interval_shells():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    tol = arb("1e-50")
    fixture = run_path("coordination/drafts/round-296-positive-sector-translated-price-contrast-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    with redirect_stdout(StringIO()):
        state = observe(fixture["main"], ("state",))["state"]
    n, T, F, u2, U, v, K = (state[k] for k in ("n", "T", "F", "u2", "U", "v", "K"))
    assert n == 194 and T == 6
    orders = [e for e in range(2, max(2, isqrt(T))+1) if n % e == 0]
    assert orders == [2] and state["symbol"][n//2] == -1
    budget = state["theta"]*arb(n).sqrt()/(4*state["flat"])
    level = state["level"]
    lo = state["excess"][11]-budget
    hi = zero
    for excess in state["excess"]:
        hi = hi.max(excess)
    assert zero < lo < level < hi < 5*lo/4
    parity = [(-1)**j for j in range(n)]
    coefficient = sum((s*u for s, u in zip(parity, U, strict=True)), zero)/n
    PU = [s*coefficient for s in parity]
    v_out = K(v)
    N = arb(T).sqrt().sqrt()
    projected_charge = [abs(w*u)/N for w, u in zip(v_out, PU, strict=True)]
    used = set()
    loads = []
    for M in (1, 2, 4, 8, 16):
        q = one/(M**3*T)
        shell = {j for j, f in enumerate(F) if q/2 < abs(f) <= 2*q}
        assert all(not abs(f).overlaps(q/2) and not abs(f).overlaps(2*q) for f in F)
        assert used.isdisjoint(shell)
        used.update(shell)
        loads.append(sum((projected_charge[j] for j in shell), zero))
        for j, D in enumerate(state["diff"]):
            for trial_level in (lo, hi):
                if D < zero:
                    gamma = (level/(-D)).min(one)
                    trial_gamma = (trial_level/(-D)).min(one)
                    assert (abs(trial_gamma-gamma)-gamma/4).upper() < tol
                    height = (-D).min(trial_level)
                else:
                    assert D >= zero or abs(D).upper() < tol
                    height = abs(D)
                for cutoff in (3*q/4, 5*q/4):
                    assert not height.overlaps(cutoff)
                    if (height > cutoff) != (abs(F[j]) > q):
                        assert j in shell
        # Check a single signed cutoff change on the full projection.
        d = [one if j in shell and abs(F[j]) <= q else zero for j in range(n)]
        lhs = sum((w*z for w, z in zip(v, K([x*u for x, u in zip(d, PU, strict=True)]),
                                      strict=True)), zero)
        rhs = sum((w*x*u for w, x, u in zip(v_out, d, PU, strict=True)), zero)
        assert (lhs-rhs).contains(0) and abs(lhs-rhs).upper() < tol
        assert (abs(lhs)/N-loads[-1]).upper() < tol
    norm_U = sum((value*value for value in U), zero).sqrt()
    assert sum(loads, zero) > zero
    assert sum(loads, zero) <= sum(projected_charge, zero)+tol <= norm_U/N
    assert all(value == 0 for value in u2)
    print("p=389 projected shell loads", [load.str(10) for load in loads],
          "on", len(used), "distinct sites")


if __name__ == "__main__":
    rational_deep_control()
    interval_shells()
