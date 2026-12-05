"""Replay midpoint defect and temporal slope variation on two whole parity grids."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def replay(slopes, tests, eig, class_size, widths, tolerance):
    zero = arb(0)
    m = len(slopes)
    assert len(tests) == m+1

    def kernel(pair):
        contrast = eig*(pair[0]-pair[1])/2
        return (contrast, -contrast)

    def square(values):
        return class_size*sum((value*value for value in values), zero)

    def equal(lhs, rhs):
        error = lhs-rhs
        assert error.contains(0) and abs(error) < tolerance, error

    adjoint = [None]*m+[tests[-1]]
    probes = [None]*m
    midpoint = slope = means = zero
    for s in reversed(range(m)):
        u = adjoint[s+1]
        q = kernel(u)
        probes[s] = q
        d = slopes[s]
        defect = [x-a*y for x, a, y in zip(u, d, q, strict=True)]
        step = [x-r/2 for x, r in zip(u, defect, strict=True)]
        variable_loss = class_size*sum(((1-a*a)*y*y for a, y in zip(d, q, strict=True)), zero)
        pair_sum = u[0]+u[1]
        mean_loss = class_size*pair_sum*pair_sum/2
        equal(square(u)-square(step), square(defect)/4+variable_loss/2+mean_loss/2)
        adjoint[s] = tuple(x+b for x, b in zip(step, tests[s], strict=True))
        midpoint += square(defect)
        slope += variable_loss
        means += mean_loss

    budget = sum((square(row).nonnegative_part().sqrt() for row in tests), zero)
    changes = sum((square([x-y for x, y in zip(a, b, strict=True)])
                   for a, b in zip(adjoint[:-1], adjoint[1:], strict=True)), zero)
    for energy in (midpoint, changes):
        assert (energy-4*budget**2).upper() < tolerance
    print("summed squared midpoint defect", midpoint.str(14),
          "old slope loss", slope.str(14), "squared mean loss", means.str(14))
    kappa = arb(1)/2
    selected_energy = []
    for width in widths:
        count = late_count = 0
        energy = zero
        for s, d in enumerate(slopes):
            for c in (0, 1):
                change = max(abs(d[c]-slopes[t][c]).lower()
                             for t in range(max(0, s-width), min(m, s+width+1)))
                if change >= kappa:
                    count += 1
                    late_count += s >= 2
                    probe = probes[s][c]
                    energy += class_size*probe*probe
        assert (energy-64*(width+1)**2*budget**2/kappa**2).upper() < tolerance
        print("lag radius", width, "certified selected cells", count, "of which at s>=2", late_count,
              "probe energy", energy.str(14))
        selected_energy.append(energy)
    return probes, midpoint, slope, selected_energy


def genuine(tolerance):
    with redirect_stdout(StringIO()):
        data = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    warm, n, m, eig = (data[key] for key in ("y", "n", "m", "sgn"))
    zero = arb(0)
    size = n//2
    floor = arb(1)/(5*n)
    tests = data["ts"][:m]+[[sum(column, zero) for column in zip(*data["ts"][m:], strict=True)]]
    for row in tests:
        assert all(abs(value-row[i%2]) < tolerance for i, value in enumerate(row))
    slopes = [(zero, zero)]
    for row in warm[1:m]:
        pair = []
        for c in (0, 1):
            values = row[c::2]
            mean = sum(values, zero)/size
            bump = sum(((value*value+4*floor).sqrt()-abs(value) for value in values), zero)/size
            target = abs(mean)+bump-2*floor.sqrt()
            pair.append(mean*target/(mean*mean).max(target*target))
        slopes.append(tuple(pair))
    print("p=181 warm orbit, enlarged parity bank, original gathered tests")
    probes, *_ = replay(slopes, [tuple(row[:2]) for row in tests], eig, size, (1, 2, 4, 8), tolerance)
    for probe, response in zip(probes, data["response"], strict=True):
        for difference in (probe[0]-eig*response/n, probe[1]+eig*response/n):
            assert difference.contains(0) and abs(difference) < tolerance


if __name__ == "__main__":
    ctx.prec = 1024
    tolerance = arb("1e-50")
    print("two-class exact unit-slope model, one switch")
    _, midpoint, slope, energy = replay(
        [tuple(map(arb, row)) for row in ((-1, -1), (-1, -1), (1, 1), (-1, -1), (-1, -1))],
        [(arb(0), arb(0))]*5+[(arb(1), arb(-1))], -1, 1, (1, 2), tolerance,
    )
    assert midpoint == 8 and slope == 0 and energy[0] == 4 and energy[1] == 6
    genuine(tolerance)
