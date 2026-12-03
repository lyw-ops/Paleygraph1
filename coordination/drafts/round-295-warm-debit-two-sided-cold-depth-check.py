"""Enclose the shifted floor losses and mesh depth bound on the R274 witness."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb


def main():
    prior = run_path("research/paley-274-signed-real-mark-warm-ledger-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "a", "b", "T", "x", "z", "cold", "warm", "sites", "events", "H", "gaps", "V", "floor4", "step")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["timing_witness"], names, 2069)
    n, a, b, T, x_b, y_b, cold, warm, sites, events, H, gaps, V, floor4, step = (
        fixture[name] for name in names
    )
    zero, tol = arb(0), arb("1e-50")
    assert (n, a, b, T, len(sites)) == (1034, 3, 44, 11, 66)

    def activation(row, floor):
        return [(row[0]**2+4).sqrt(), *((value**2+floor).sqrt() for value in row[1:])]

    def norm_squared(row):
        return sum((value**2 for value in row), zero)

    def minus(left, right):
        return [x-y for x, y in zip(left, right)]

    def check_zero(value):
        assert value.contains(zero) and abs(value).upper() < tol

    x = [[zero]*n]
    y = [[zero]*n]
    for _ in range(a):
        x.append(step(x[-1], activation(x[-1], zero)))
        y.append(step(y[-1], activation(y[-1], floor4)))
    x += [*cold, x_b]
    y += [*warm, y_b]
    assert len(x) == len(y) == b+1
    phi = [activation(row, zero) for row in x]
    phi_w = [activation(row, floor4) for row in y]
    occupation = [{i: (phi_w[s][i]+y[s][i])/2 for i in sites} for s in range(b)]
    radius, spacing = 3, 2
    interior = range(a+1+radius, b-radius)
    shifts = range(-radius, radius+1)
    mesh = range(-radius, radius+1, spacing)
    floor_step = (n-1)*floor4/2
    shifted = {}
    for h in shifts:
        start, stop = max(0, -h), min(b, b-h)
        initial = norm_squared(minus(y[start], x[start+h]))
        terminal = norm_squared(minus(y[stop], x[stop+h]))
        step_losses = []
        for s in range(start, stop):
            diff = minus(y[s], x[s+h])
            change = minus(minus(y[s+1], x[s+h+1]), diff)
            delta_phi = minus(phi_w[s], phi[s+h])
            constant = sum(delta_phi, zero)**2/n
            deficit = norm_squared(diff)+(n-1)*floor4-norm_squared(delta_phi)
            step_losses.append(norm_squared(change)+(constant+deficit)/2)
        check_zero(initial-terminal+(stop-start)*floor_step-sum(step_losses, zero))
        value = sum((occupation[s][i]*abs(x[s+h][i]) for s in interior for i in sites), zero)
        assert (initial+(stop-start)*floor_step-2*value).lower() > 0
        shifted[h] = value

    curvature = [minus(minus(x[s+2], x[s+1]), minus(x[s+1], x[s])) for s in range(b-1)]
    for s in range(a, b-1):
        drop = norm_squared(minus(x[s+1], x[s]))-norm_squared(minus(x[b], x[b-1]))
        error = sum((norm_squared(row) for row in curvature[s:]), zero)
        assert (drop-error).lower() >= -tol

    maximum_depth, remainder, missed_peaks = zero, zero, 0
    for s in interior:
        for i in sites:
            maximum = max((abs(x[s+h][i]).lower() for h in shifts))
            sampled = max((abs(x[s+h][i]).upper() for h in mesh))
            missed_peaks += maximum > sampled
            peak = abs(x[s+shifts[0]][i])
            for h in shifts[1:]:
                peak = peak.max(abs(x[s+h][i]))
            error = (spacing**3*sum((curvature[t][i]**2 for t in range(s-radius, s+radius-1)), zero)).sqrt()
            for lo, hi in zip(mesh, mesh[1:]):
                span = hi-lo
                for h in range(lo+1, hi):
                    linear = ((hi-h)*x[s+lo][i]+(h-lo)*x[s+hi][i])/span
                    local_error = (spacing**3*sum((curvature[t][i]**2 for t in range(s+lo, s+hi-1)), zero)).sqrt()
                    assert (local_error-abs(x[s+h][i]-linear)).lower() >= -tol
            bound = sum((abs(x[s+h][i]) for h in mesh), zero)+error
            assert (bound-peak).lower() > 0
            maximum_depth += occupation[s][i]*peak
            remainder += occupation[s][i]*error
    sampled_depth = sum((shifted[h] for h in mesh), zero)
    assert (sampled_depth+remainder-maximum_depth).lower() > 0

    early = sum((gaps[i]*y[s][i]/H for s, i in events if s < interior.start), zero)
    retained = [(s, i) for s, i in events if s in interior]
    assert not retained
    check_zero(V-early)
    early_bound = sum(((arb(2*s)/T).sqrt() for s in range(a+1, interior.start)), zero)
    assert (early_bound-early).lower() > 0
    print("shifted floor losses checked on", len(shifts), "offsets and", len(interior), "interior clocks")
    print("weighted full depth", maximum_depth.str(16), "sampled sum", sampled_depth.str(16),
          "curvature allowance", remainder.str(16), "interior maxima missed by mesh", missed_peaks)
    print("original warm debit", V.str(16), "early strip debit", early.str(16), "early events", len(events))


if __name__ == "__main__":
    main()
