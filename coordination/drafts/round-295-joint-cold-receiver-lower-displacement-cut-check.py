"""Check the paired mean loss and small-displacement transfer on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    prior = run_path("coordination/drafts/round-295-joint-cold-receiver-base-gram-mass-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "a", "b", "ell", "states", "Q", "identity", "column", "dot", "check_zero")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], names)
    n, a, b, ell, states, Q, identity, column, dot, check = (fixture[name] for name in names)
    assert (n, a, b) == (90, 2, 20)
    # The inherited interval certificate proves P_Z^-=0 on this fixture.
    constant_projection = arb_mat([[one/n]*n for _ in range(n)])
    plus = identity-constant_projection-Q
    kernel = plus-Q

    def activation(x):
        return column([(x[0, 0]**2+4).sqrt(), *(abs(x[i, 0]) for i in range(1, n))])

    def norm(row):
        return dot(row, row).sqrt()

    if len(states) == b+1:
        states.append((states[b]+kernel*activation(states[b]))/2)
    activated = [activation(state) for state in states]
    means = [sum(phi.entries(), zero)/(2*arb(n).sqrt()) for phi in activated]
    lags = [states[s+ell]-states[s] for s in range(a+2)]
    drops, differences = [], []
    for s in range(a+1):
        u, step = lags[s], lags[s+1]-lags[s]
        delta_phi = activated[s+ell]-activated[s]
        difference = means[s+ell]-means[s]
        drop = dot(u, u)-dot(lags[s+1], lags[s+1])
        transformed = kernel*delta_phi
        check(drop-dot(step, step)-(dot(u, u)-dot(transformed, transformed))/2)
        check(dot(delta_phi, delta_phi)-dot(transformed, transformed)-4*difference*difference)
        assert (drop-2*difference*difference).lower() > 0
        delta_late = states[s+ell+1]-states[s+ell]
        check(means[s+ell]**2-one+dot(states[s+ell], delta_late)+dot(delta_late, delta_late))
        drops.append(drop)
        differences.append(abs(difference))
    check(sum(drops[:a], zero)-dot(lags[0], lags[0])+dot(lags[a], lags[a]))
    reference = min(range(a), key=lambda s: differences[s].upper())
    reference_lag = lags[reference]
    assert (2*a*differences[reference]**2).upper() < sum(drops[:a], zero).lower()
    first_norm_bound = 2*arb(n).sqrt()*(means[reference]+means[reference+ell])
    first_norm = sum((abs(x) for x in reference_lag.entries()), zero)
    assert first_norm.upper() < first_norm_bound.lower()
    print("nearby reference start", reference, "mean difference", differences[reference].str(13),
          "lag first norm", first_norm.str(13))

    h = arb("0.12")
    reference_small = column([x if abs(x).upper() < 2*h else zero for x in reference_lag.entries()])
    for x in reference_lag.entries():
        assert abs(x).upper() < 2*h or abs(x).lower() > 2*h
    assert dot(reference_small, reference_small).upper() < (2*h*first_norm).lower()
    for s in range(a+1):
        u, step = lags[s], lags[s+1]-lags[s]
        energy = -dot(u, step)
        positive = []
        for i in range(n):
            total = states[s][i, 0]+states[s+ell][i, 0]
            if total.lower() > 0:
                positive.append(i)
            else:
                assert total.upper() < 0 or total == zero
        positive = set(positive)
        small = {i for i, value in enumerate(u.entries()) if abs(value).upper() < h}
        assert all(abs(u[i, 0]).lower() > h for i in range(n) if i not in small)
        raw_small = column([u[i, 0] if i in small else zero for i in range(n)])
        z = Q*u
        z_small = column([z[i, 0] if i in small else zero for i in range(n)])
        positive_part = plus*u
        signs = column([z[i, 0] if i in positive else -positive_part[i, 0] for i in range(n)])
        matched = column([zero if i in positive else u[i, 0] for i in range(n)])
        for value in (z-matched-signs).entries():
            check(value)
        assert dot(signs, signs).upper() < (2*energy).lower()
        drift = zero if s == reference else norm(u-reference_lag)
        transfer = norm(reference_small)+drift
        assert (transfer-norm(raw_small)).lower() > -tol
        assert norm(z_small).upper() < (transfer+(2*energy).sqrt()).lower()
        print("start", s, "small rows", len(small), "small negative lag norm", norm(z_small).str(13),
              "lag loss", drops[s].str(13))


if __name__ == "__main__":
    main()
