"""Check the common-sign localization on genuine cold and warm trajectories."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def sign_windows(state, m):
    zero, tolerance = arb(0), arb("1e-50")
    x, y, a, b, n = (state[key] for key in ("x", "z", "a", "b", "n"))
    delta = [[[v-u for u, v in zip(f[s], f[s+1], strict=True)] for s in range(b)] for f in (x, y)]
    masks = set()
    mismatched = mask_energy = zero
    counts = [0, 0]
    for s in range(max(a, 2), min(m, b-1)):
        for i in range(1, n):
            rejected = x[s][i]*y[s][i] <= zero
            if rejected:
                mismatched += delta[0][s][i]*delta[0][s][i]
            for k, f in enumerate((x, y)):
                v = delta[k][s][i]
                sign_failure = any(f[s][i]*f[t][i] <= zero for t in range(s-1, s+2))
                fast = abs(f[s][i]) < abs(v)
                if sign_failure or fast:
                    product = (-f[s-2][i]*f[s+2][i]).max(zero)
                    curvature = zero
                    for t in range(s-2, s+1):
                        change = delta[k][t+1][i]-delta[k][t][i]
                        curvature += change*change
                    assert (v*v-4*product-128*curvature).upper() < tolerance
                    counts[k] += 1
                rejected |= sign_failure
            if rejected:
                masks.add((s, i))
                mask_energy += delta[0][s][i]*delta[0][s][i]
    print("p", state["p"], "cold/warm witness-or-fast counts", counts,
          "cold mismatch energy", mismatched.str(14), "common-sign excluded energy", mask_energy.str(14))
    return delta, masks


def marked_fixture():
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    main = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")["main"]
    with redirect_stdout(StringIO()):
        data = observe(main, ("case", "m", "add", "dot", "mul", "equal", "advance", "u"))
    c, m, add, dot, mul, equal, advance = (data[key] for key in (
        "case", "m", "add", "dot", "mul", "equal", "advance"
    ))
    state = c["s"]
    (delta, epsilon), _ = sign_windows(state, m)
    n, a, x, y = (state[key] for key in ("n", "a", "x", "z"))
    u = data["u"]
    floor = one/(5*n)
    root_n = arb(n).sqrt()
    velocity_change = mean_change = budget = probe_budget = zero
    chord_mismatch = zero
    for s in range(m):
        cold = [(z*z+4).sqrt() if i == 0 else abs(z) for i, z in enumerate(x[s])]
        warm = [(z*z+4*(one if i == 0 else floor)).sqrt() for i, z in enumerate(y[s])]
        shape = add(warm, cold, -one)
        difference = add(y[s], x[s], -one)
        next_difference = add(y[s+1], x[s+1], -one)
        speed_gap = add(epsilon[s], delta[s], -one)
        mu_gap = sum(shape, zero)/(2*root_n)
        cw = dot(difference, difference)+4*(n-1)*floor-dot(shape, shape)
        equal(dot(difference, difference)-dot(next_difference, next_difference)
              +2*(n-1)*floor-dot(speed_gap, speed_gap)-2*mu_gap*mu_gap-cw/2)
        if s < a:
            continue
        nxt = advance(u, s)
        probe = add(nxt, u, -one)
        mean_probe = sum(mul(c["slopes"][s], u), zero)/root_n
        velocity_change += dot(speed_gap, probe)
        mean_change += mu_gap*mean_probe
        budget += dot(speed_gap, speed_gap)+mu_gap*mu_gap
        probe_budget += dot(probe, probe)+mean_probe*mean_probe
        cold_next = [(z*z+4).sqrt() if i == 0 else abs(z) for i, z in enumerate(x[s+1])]
        B = [(l+r)/(h+k) if h+k > zero else one
             for l, r, h, k in zip(x[s], x[s+1], cold, cold_next, strict=True)]
        mismatch = mul(add(c["slopes"][s], B, -one), delta[s])
        for i in range(1, n):
            if 2*abs(delta[s][i]) <= abs(x[s][i]):
                assert (2*abs(mismatch[i])-c["intercepts"][s][i]).upper() < tolerance
        chord_mismatch += dot(mismatch, mismatch)
        u = nxt
    assert (abs(velocity_change+mean_change)-(budget*probe_budget).nonnegative_part().sqrt()).upper() < tolerance
    print("p=181 signed warm-minus-cold velocity", velocity_change.str(15),
          "and mean", mean_change.str(15))
    print("p=181 velocity chord disagreement squared", chord_mismatch.str(15))


def priced_fixture():
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]
    with redirect_stdout(StringIO()):
        state = setup()(dict(p=2069, T=11, eta="1/200"))
    zero, tolerance = arb(0), arb("1e-50")
    T, a, b, G, x, y = (state[key] for key in ("T", "a", "b", "G", "x", "z"))
    m = b-int((arb(a)/G).floor().unique_fmpz())
    _, masks = sign_windows(state, m)
    window = max(1, int((arb(T).sqrt()/(G*G*G)).floor().unique_fmpz()))
    cutoff = b-int((arb(T).sqrt()/G).floor().unique_fmpz())
    visits = 0
    for i in state["S"]:
        r = -x[b][i]
        debit = zero
        for s in range(a+1, cutoff):
            mean = sum((abs(x[s+k][i]) for k in range(window)), zero)/window
            if abs(x[s][i]) < G*G*r/arb(T).sqrt() and mean < r/G and y[s][i] > zero:
                assert x[s][i] <= zero and (s, i) in masks
                debit += y[s][i]
                visits += 1
        error = debit-state["beta"][i]
        assert error.contains(0) and abs(error) < tolerance
    assert visits
    price = state["dot"](state["v"], state["beta"])
    print("p=2069 admitted positive visits excluded from velocity pairing", visits,
          "gated price", price.str(15))


if __name__ == "__main__":
    ctx.prec = 1024
    marked_fixture()
    priced_fixture()
