"""Check the marked cancellation and signed velocity/mean blocks on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    path = "coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py"
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("case", "x", "F", "slopes", "residuals", "h", "q0", "root_n", "u", "w",
              "shortage", "early_restoration", "a", "m", "add", "dot", "mul", "equal",
              "advance", "observation", "mixed", "data", "K")
    with redirect_stdout(StringIO()):
        f = observe(run_path(path)["main"], fields)
    case, x, F, K, a, m = (f[key] for key in ("case", "x", "F", "K", "a", "m"))
    add, dot, mul, equal, advance, observation, mixed = (
        f[key] for key in ("add", "dot", "mul", "equal", "advance", "observation", "mixed")
    )
    t = f["u"]
    y = case["s"]["z"]
    probe_path = {a: t}
    mu = {}
    delta, probes, means = {}, {}, {}
    velocity = mean = mark = bulk = error_work = zero
    loss = mark_budget = zero

    def square(v):
        return dot(v, v)

    for s in range(a, m):
        nxt = advance(t, s)
        probe_path[s+1] = nxt
        chord = f["slopes"][s]
        h = f["h"][s]
        obs = observation(t, s, nxt)
        obs_x = observation(x[s], s)
        phi = [(x[s][0]*x[s][0]+4).sqrt(), *map(abs, x[s][1:])]
        warm_mark = (y[s][0]*y[s][0]+4).sqrt()
        mu[s] = sum(phi, zero)/(2*f["root_n"])
        delta[s] = add(x[s+1], x[s], -one)
        probes[s] = add(nxt, t, -one)
        means[s] = obs[2]
        alpha = f["residuals"][s][0]/2
        gamma = (x[s][0]-chord[0]*phi[0])/2
        height_gap = y[s][0]-x[s][0]
        activation_gap = warm_mark-phi[0]
        cw = height_gap*height_gap-activation_gap*activation_gap
        equal(gamma*gamma-h[0]*cw/16)
        mark_budget += cw/16
        loss += h[0]*t[0]*t[0]

        residual = [zero, *f["residuals"][s][1:]]
        part_v = dot(delta[s], probes[s])
        part_mu = mu[s]*means[s]
        part_mark = gamma*t[0]
        part_bulk = (dot(K(residual), obs[0])+dot(mul(h[1:], x[s][1:]), t[1:])
                     -sum(residual, zero)*means[s]/f["root_n"])/2
        equal(mixed(obs_x, obs, s)-alpha*dot(f["q0"], nxt)-part_v-part_mu-part_mark-part_bulk)
        gamma_all = [entry/2 for entry in add(x[s], mul(chord, phi), -one)]
        equal(mixed(obs_x, obs, s)-dot(K(f["residuals"][s]), nxt)/2
              -part_v-part_mu-dot(gamma_all, t))
        velocity += part_v
        mean += part_mu
        mark += part_mark
        bulk += part_bulk
        error_work += mixed(observation(add(x[s], F[s], -one), s), obs, s)
        t = nxt
    assert (abs(mark)-(mark_budget*loss).nonnegative_part().sqrt()).upper() < tolerance
    terminal = dot(F[m], add(f["w"], t))-f["shortage"]
    restored = terminal+velocity+mean+mark+bulk-error_work+f["early_restoration"]
    equal(f["data"]["signed"]-restored)
    for label, value in (("terminal with price", terminal), ("signed velocity", velocity),
                         ("signed mean", mean), ("uncancelled mark coefficient", mark),
                         ("marked coefficient energy", mark_budget)):
        print(label, value.str(16))

    checked = 0
    for j in (1, 2, 3, 4):
        for s in range(a, m-j):
            chord = add(x[s+j], x[s], -one)
            next_chord = add(x[s+j+1], x[s+1], -one)
            drift = add(delta[s+j], delta[s], -one)
            difference = mu[s+j]-mu[s]
            assert (square(drift)+2*difference*difference-square(chord)+square(next_chord)).upper() < tolerance
            checked += 1

    for width in (2, 3, 5):
        velocity_blocks = mean_blocks = correction = variance = zero
        for left in range(a, m, width):
            right = min(left+width, m)
            length = right-left
            mean_delta = [z/length for z in add(x[right], x[left], -one)]
            mean_mu = sum((mu[s] for s in range(left, right)), zero)/length
            velocity_blocks += dot(mean_delta, add(probe_path[right], probe_path[left], -one))
            mean_blocks += mean_mu*sum((means[s] for s in range(left, right)), zero)
            for s in range(left, right):
                vector_error = add(delta[s], mean_delta, -one)
                scalar_error = mu[s]-mean_mu
                correction += dot(vector_error, probes[s])+scalar_error*means[s]
                variance += square(vector_error)+scalar_error*scalar_error
        equal(velocity+mean-velocity_blocks-mean_blocks-correction)
        probe_budget = sum((square(probes[s])+means[s]*means[s] for s in range(a, m)), zero)
        assert (abs(correction)-(variance*probe_budget).nonnegative_part().sqrt()).upper() < tolerance
        print("block width", width, "signed averaging error", correction.str(16))
    print("actual cold lag-loss inequalities checked", checked)


if __name__ == "__main__":
    main()
