"""Check the reset quotient on the genuine enlarged p=181 parity bank."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ZERO, ONE = arb(0), arb(1)
TOLERANCE = arb("1e-50")


def equal(left, right):
    error = left-right
    assert error.contains(0) and abs(error).upper() < TOLERANCE, error


def at_most(left, right):
    error = left-right
    assert error.upper() < TOLERANCE, error


def mean(row):
    return sum(row, ZERO)/len(row)


def dot(left, right):
    return sum((u*v for u, v in zip(left, right, strict=True)), ZERO)


def cell(row, root_floor, radius, initial=False):
    z = mean(row)
    floor = root_floor*root_floor
    bump = mean([(v*v+4*floor).sqrt()-abs(v) for v in row])
    beta = 2*root_floor-bump
    target = abs(z)-beta
    old = ZERO if initial else z*target/(z*z).max(target*target)
    reset = abs(z) <= radius*root_floor
    new = ZERO if reset else old
    if reset:
        at_most(abs(target-new*z), radius*root_floor)
    else:
        assert abs(z) > radius*root_floor and new*z > ZERO
        equal(target, new*z)
        at_most(beta, (1-new*new)*abs(z))
    capped = mean([abs(v).min(root_floor) for v in row])
    at_most(3*capped/4, beta)
    minority = (sum((abs(v) for v in row), ZERO)-abs(sum(row, ZERO)))/2
    return z, target, old, new, minority, beta, reset


def parity_kernel(row):
    amplitude = (row[1]-row[0])/2
    return amplitude, -amplitude


def replay(data, injections, floor, slope_column, cell_size):
    dual = injections[-1]
    mixing, residual, mark, losses = ZERO, ZERO, ZERO, ZERO
    response = []
    for s in reversed(range(len(data))):
        row, first, second = data[s]
        q = parity_kernel(dual)
        response.append(q)
        d = [first[slope_column], second[slope_column]]
        r = [v[1]-v[slope_column]*v[0] for v in (first, second)]
        mixing += dot(q, [first[4], second[4]])
        residual += cell_size*dot(q, r)/2
        y0 = row[0]
        mark += q[0]*((y0*y0+4).sqrt()-(y0*y0+4*floor).sqrt())/2
        losses += cell_size*sum(((1-di*di)*qi*qi for di, qi in zip(d, q, strict=True)), ZERO)
        dual = [injection+(u+di*qi)/2 for injection, u, di, qi in
                zip(injections[s], dual, d, q, strict=True)]
    response.reverse()
    return mixing, residual, mark, losses, response


def physical():
    with redirect_stdout(StringIO()):
        f = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    y, n, m, tests = (f[key] for key in ("y", "n", "m", "ts"))
    assert (n, m, f["sgn"]) == (90, 18, -1)
    floor, cell_size = ONE/(5*n), n//2
    radius = arb(3)
    inject = tests[:m]+[[sum(col, ZERO) for col in zip(*tests[m:], strict=True)]]
    inject = [[row[0], row[1]] for row in inject]
    data = []
    resets, flipped = 0, 0
    for s in range(m):
        row = y[s]
        grid = [cell(row[c::2], floor.sqrt(), radius, initial=(s == 0)) for c in (0, 1)]
        data.append((row, *grid))
        for z, _, old, _, _, _, reset in grid:
            resets += reset
            flipped += old*z < ZERO
    original = replay(data, inject, floor, 2, cell_size)
    modified = replay(data, inject, floor, 3, cell_size)
    endpoint = cell_size*sum((dot(row, [mean(y[s][::2]), mean(y[s][1::2])])
                              for s, row in enumerate(inject)), ZERO)
    for result in (original, modified):
        equal(sum(result[:3], ZERO), endpoint)
    equal(original[0], f["total"][0])
    equal(original[1], f["total"][2])
    equal(original[2], f["total"][3])
    equal(modified[0]-original[0], original[1]+original[2]-modified[1]-modified[2])
    at_most(abs(modified[1]), (modified[3]*resets*cell_size*radius*radius*floor).sqrt()/2)
    assert flipped and resets
    print("p=181 enlarged parity bank, removed opposite slopes", flipped, "reset cells", resets,
          "raw work before", original[0].str(13), "raw work after", modified[0].str(13),
          "affine and marked restoration", (modified[0]-original[0]).str(13),
          "common endpoint", endpoint.str(13))


def outside_reset():
    radius, root_floor = arb(3), ONE/64
    row = [arb(i)*root_floor for i in (12, 8, -4, 16, 0, 1, -1, 32)]
    z, _, _, d, _, beta, reset = cell(row, root_floor, radius)
    assert not reset
    loss = 1-d*d
    low_recent = mean([abs(v) if abs(v) <= root_floor else ZERO for v in row])
    high_fraction = arb(sum(abs(v) > root_floor for v in row))/len(row)
    at_most(low_recent, 4*loss*abs(z)/3)
    at_most(high_fraction, 4*loss*abs(z)/(3*root_floor))
    print("outside-reset scalar check, loss", loss.str(12), "smoothing", beta.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    physical()
    outside_reset()
