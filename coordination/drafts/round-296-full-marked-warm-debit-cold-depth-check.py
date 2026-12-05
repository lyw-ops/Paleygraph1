"""Replay the two physical contact budgets and a true cold return in Arb."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ZERO, ONE = arb(0), arb(1)
TOLERANCE = arb("1e-50")


def equal(left, right):
    error = left - right
    assert error.contains(0) and abs(error).upper() < TOLERANCE, error


def at_most(left, right):
    error = left - right
    assert error.upper() < TOLERANCE, error


def sub(left, right):
    return [u - v for u, v in zip(left, right, strict=True)]


def average(rows):
    return [sum(column, ZERO) / len(rows) for column in zip(*rows, strict=True)]


def activation(row, floor):
    mark = row[0]
    phi = [(mark*mark + 4).sqrt()]
    phi.extend((u*u + 4*floor).sqrt() if floor else abs(u) for u in row[1:])
    return phi


def budget(path, a, m, floor, K, dot, root_n):
    h = m - a
    phi = [activation(row, floor) for row in path[a:m]]
    A = [[u/2 for u in sub(p, row)] for p, row in zip(phi, path[a:m], strict=True)]
    C = [[(u+v)/2 for u, v in zip(p, row, strict=True)]
         for p, row in zip(phi, path[a:m], strict=True)]
    mu = [sum(p, ZERO)/(2*root_n) for p in phi]
    mean_mu = sum(mu, ZERO)/h
    variance = sum(((u-mean_mu)*(u-mean_mu) for u in mu), ZERO)
    velocity = [sub(path[s+1], path[s]) for s in range(a, m)]
    kinetics = sum((dot(v, v) for v in velocity), ZERO)
    d = sub(path[m], path[a])
    w = K(average(phi))
    left, right = sub(path[a], w), sub(path[m], w)
    J = dot(left, left) - dot(right, right)
    W = ONE + (len(d) - 1)*floor
    mean_A, mean_C = average(A), average(C)
    contact = h*(dot(mean_A, mean_C) - W)
    equal(J, kinetics + 2*variance + 2*dot(d, d)/h + 2*contact)
    return mean_A, mean_C, J, d, w, W


def compare(state, m):
    p, n, a, b, T = (state[key] for key in ("p", "n", "a", "b", "T"))
    x, y, K, dot = (state[key] for key in ("x", "z", "K", "dot"))
    h, root_n = m-a, arb(n).sqrt()
    Ax, Cx, Jx, dx, wx, Wx = budget(x, a, m, ZERO, K, dot, root_n)
    Ay, Cy, Jy, dy, wy, Wy = budget(y, a, m, ONE/(n*T), K, dot, root_n)
    gap_A, gap_C, gap_d = sub(Ay, Ax), sub(Cy, Cx), sub(dy, dx)

    def projection(row, sign):
        mean = sum(row, ZERO)/n
        return [(u + sign*v - mean)/2 for u, v in zip(row, K(row), strict=True)]

    for sign, gap in ((1, gap_A), (-1, gap_C)):
        for left, right in zip(projection(gap, sign), projection(gap_d, sign), strict=True):
            equal(h*left, sign*right)
    cross = h*(dot(Ax, Cy) + dot(Cx, Ay) - 2)
    floor_correction = h*(Wy-Wx-dot(gap_A, gap_C))
    equal(cross, h*(dot(Ax, Cx)-Wx+dot(Ay, Cy)-Wy) + floor_correction)
    at_most(cross, (Jx+Jy)/2 + floor_correction)
    at_most(arb(2), Ax[0]*Cy[0]+Cx[0]*Ay[0])

    beta, v = state["beta"], state["v"]
    warm_price = dot(v, beta)
    overlap, weighted_overlap, persistent = ZERO, ZERO, ZERO
    for i in state["S"]:
        assert i != 0
        depth = -x[b][i]
        at_most(ZERO, beta[i])
        at_most(beta[i], h*Cy[i])
        at_most(state["H"]*v[i], depth)
        contact = Ax[i]*beta[i]
        overlap += contact
        weighted_overlap += v[i]*contact/depth
        if Ax[i] >= depth/4:
            persistent += v[i]*beta[i]
        else:
            assert Ax[i] < depth/4
    at_most(overlap, cross)
    at_most(state["H"]*weighted_overlap, overlap)
    at_most(state["H"]*persistent/4, overlap)

    a_gap = dot(y[a], y[a])-dot(x[a], x[a])
    m_gap = dot(y[m], y[m])-dot(x[m], x[m])
    equal(Jy-Jx, 2*dot(gap_d, wx) + a_gap-m_gap + 2*dot(dy, sub(wy, wx)))
    if p == 2069:
        assert arb("0.000043795") < warm_price < arb("0.000043797")
        assert overlap > ZERO
    print(f"p={p}, clocks=[{a},{m})",
          "cold/warm budgets", Jx.str(12), Jy.str(12),
          "cross contact", cross.str(12), "cross correction", floor_correction.str(12),
          "actual warm price", warm_price.str(12), "cold-depth overlap", overlap.str(12),
          "persistent warm price", persistent.str(12))


def cold_return(state):
    b, n, K, dot = (state[key] for key in ("b", "n", "K", "dot"))
    x = list(state["x"][:b+1])
    phi = [activation(row, ZERO) for row in x[:b]]
    for _ in range(b):
        p = activation(x[-1], ZERO)
        phi.append(p)
        x.append([(u+v)/2 for u, v in zip(x[-1], K(p), strict=True)])
    root_n = arb(n).sqrt()
    mu = [sum(row, ZERO)/(2*root_n) for row in phi]
    energy = [dot(row, row) for row in x[:b+1]]
    R = max(e.sqrt().upper() for e in energy)
    M = energy[b].sqrt()
    for j in range(1, b):
        d = sub(x[b+j], x[b])
        returned = sub(x[b+j], x[j])
        loss = (energy[j]-dot(d, d))/2
        s_mu = sum(((mu[s+j]-mu[s])*(mu[s+j]-mu[s]) for s in range(b)), ZERO)
        at_most(dot(returned, returned), energy[b])
        at_most(s_mu, loss)
        at_most(loss, 2*M*energy[j].sqrt())
    mean = sum(mu[:b], ZERO)/b
    variance = sum(((u-mean)*(u-mean) for u in mu[:b]), ZERO)
    at_most(variance, 2*M*R)
    kinetic, mean_energy = ZERO, ZERO
    for s in range(b):
        d = sub(x[s+1], x[s])
        kinetic += dot(d, d)
        mean_energy += mu[s]*mu[s]
        equal(mean_energy, s+1-(energy[s+1]+kinetic)/2)
    at_most(R**4, 96*b*M*R + 8*(energy[b]+kinetic)**2)
    print(f"p={state['p']}, b={b}: maximum cold norm", R.str(12),
          "terminal norm", M.str(12), "mean variance", variance.str(12))


def main():
    ctx.prec = 1024
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    marked = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]
    with redirect_stdout(StringIO()):
        case = observe(marked["main"], ("case",))["case"]
        warm = setup()(dict(p=2069, T=11, eta="1/200"))
    compare(case["s"], case["m"])
    cold_return(case["s"])
    q = int((arb(warm["a"])/warm["G"]).floor().unique_fmpz())
    compare(warm, warm["b"]-q)


if __name__ == "__main__":
    main()
