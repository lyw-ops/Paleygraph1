"""Replay the forward bulk loss and full mixed boundary on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    previous = run_path("coordination/drafts/round-296-full-marked-multiple-clock-price-check.py")
    names = ("case", "bare", "price", "signed", "add", "dot", "mul", "equal")
    with redirect_stdout(StringIO()):
        data = observe(previous["physical"], names)
    case, bare, add, dot, mul, equal = (data[key] for key in ("case", "bare", "add", "dot", "mul", "equal"))
    n, a, b, m, x, K, F = (case[key] for key in ("n", "a", "b", "m", "x", "K", "F"))
    q0 = K([one]+[zero]*(n-1))
    root_n = arb(n).sqrt()
    slopes = case["slopes"]
    residuals = case["intercepts"]
    h = [[one-d*d for d in row] for row in slopes]

    def square(row):
        return dot(row, row)

    def advance(row, s):
        return [value/2 for value in add(row, K(mul(slopes[s], row)))]

    def observation(row, s, moved=None):
        projected = advance(row, s) if moved is None else moved
        return add(row, projected, -one), row, sum(mul(slopes[s], row), zero)/root_n

    def mixed(left, right, s):
        dleft, u, mleft = left
        dright, v, mright = right
        return dot(dleft, dright)+dot(mul(h[s], u), v)/2+mleft*mright/2

    bulk_loss = bulk_input = cold_diagonal = zero
    for s in range(m):
        error = add(x[s], F[s], -one)
        propagated = advance(error, s)
        difference = add(x[s+1], F[s+1], -one)
        residual = [zero, *residuals[s][1:]]
        drive = K(residual)
        for actual, expected in zip(difference, add(propagated, drive, one/2), strict=True):
            equal(actual-expected)
        moved_error = observation(error, s, propagated)
        loss = mixed(moved_error, moved_error, s)
        equal(loss-square(error)+square(propagated))
        square_input = sum((value*value/d for value, d in zip(residual[1:], h[s][1:], strict=True)), zero)
        assert (square(difference)+loss/2-square(error)-9*square_input).upper() < tolerance
        bulk_loss += loss
        bulk_input += square_input
        cold_diagonal += dot(mul(h[s][1:], x[s][1:]), x[s][1:])
    assert (bulk_loss/2+square(add(x[m], F[m], -one))-9*bulk_input).upper() < tolerance

    y = case["s"]["z"]
    floor = one/(5*n)
    warm_cold_loss = floor_input = zero
    for s in range(m):
        error = add(y[s], x[s], -one)
        propagated = advance(error, s)
        difference = add(y[s+1], x[s+1], -one)
        rho = [zero]+[4*floor/(abs(u)+(v*v+4*floor).sqrt())
                      for u, v in zip(x[s][1:], y[s][1:], strict=True)]
        for actual, expected in zip(difference, add(propagated, K(rho), one/2), strict=True):
            equal(actual-expected)
        loss = square(error)-square(propagated)
        square_input = sum((value*value/d for value, d in zip(rho[1:], h[s][1:], strict=True)), zero)
        assert (square(difference)+loss/2-square(error)-9*square_input).upper() < tolerance
        warm_cold_loss += loss
        floor_input += square_input

    u = add(bare[0], bare[a])  # the only two early tests in the illustrative fixture
    w = bare[b]
    for s in reversed(range(m, b)):
        w = add(bare[s], [value/2 for value in add(w, mul(slopes[s], K(w)))])
    price_probe = [zero]*n
    state = case["s"]
    for i in state["S"]:
        c = state["theta"]+state["beta"][i]
        assert -F[m][i] > c
        price_probe[i] = state["v"][i]*c/(-F[m][i])
    w = add(w, price_probe)
    shortage = data["price"]+dot(price_probe, F[m])
    equal(shortage)
    early_restoration = -dot(bare[0], F[a])
    equal(data["signed"]-dot(F[a], u)-dot(F[m], w)+shortage-early_restoration)

    p, test = F[a], u
    prefix_loss = cold_loss = interior_loss = error_loss = zero
    cold_kept = cold_removed = zero
    for s in range(a, m):
        z = add(F[s], p, -one)
        error = add(x[s], F[s], -one)
        p_next, test_next = advance(p, s), advance(test, s)
        obs = observation(test, s, test_next)
        prefix_loss += mixed(observation(p, s, p_next), obs, s)
        cold_loss += mixed(observation(x[s], s), obs, s)
        interior_loss += mixed(observation(z, s), obs, s)
        error_loss += mixed(observation(error, s), obs, s)
        delta = add(x[s+1], x[s], -one)
        alpha = residuals[s][0]/2
        mu = sum((abs(x[s][i]) if i else (x[s][0]*x[s][0]+4).sqrt() for i in range(n)), zero)/(2*root_n)
        cold_kept += dot(add([alpha*v for v in q0], delta, -one), obs[0])
        cold_kept += h[s][0]*x[s][0]*test[0]/2+mu*obs[2]
        cold_removed += dot(K([zero, *residuals[s][1:]]), obs[0])/2
        cold_removed += dot(mul(h[s][1:], x[s][1:]), test[1:])/2
        cold_removed -= sum(residuals[s], zero)*obs[2]/(2*root_n)
        p, test = p_next, test_next
    equal(prefix_loss-dot(F[a], u)+dot(p, test))
    equal(prefix_loss-cold_loss+interior_loss+error_loss)
    equal(cold_loss-cold_kept-cold_removed)
    terminal = dot(add(F[m], p, -one), w)+dot(p, add(w, test))
    equal(data["signed"]-terminal-prefix_loss+shortage-early_restoration)
    for label, value in (("weighted bulk input", bulk_input), ("forward bulk-error loss", bulk_loss),
                         ("weighted floor-difference input", floor_input), ("forward warm-cold loss", warm_cold_loss),
                         ("cold bulk diagonal energy", cold_diagonal), ("mixed prefix loss", prefix_loss),
                         ("signed mixed bulk-error work", error_loss), ("signed cold terms removed in (3)", cold_removed)):
        print(label, value.str(16))


if __name__ == "__main__":
    main()
