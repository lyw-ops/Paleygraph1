"""Replay donor sign work and the restricted fourth moment at p=389."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def equal(lhs, rhs):
    residual = lhs-rhs
    assert residual.contains(0) and abs(residual).upper() < TOL, residual


def maximum_deleted(values, count):
    upper = sorted((z.upper() for z in values), reverse=True)
    return sum(upper[:count], ZERO)


def donor_work(state, psi, probe):
    n, a, b, K = (state[k] for k in ("n", "a", "b", "K"))
    root = arb(n).sqrt()
    response = K(probe)
    groups = {-1: [], 1: []}
    for j in range(1, n):
        if not -response[j]*psi[j] > ZERO or not root*abs(response[j]) > arb("0.03"):
            continue
        assert psi[j] > ZERO or psi[j] < ZERO
        sigma = 1 if psi[j] > ZERO else -1
        endpoint = b if sigma > 0 else a
        shifts = [sigma*(states[a-k][j]-states[b-k][j])
                  for states in (state["x"], state["z"]) for k in (1, 2)]
        depths = [-states[endpoint-k][j]
                  for states in (state["x"], state["z"]) for k in (1, 2)]
        # Multiplying both sides by the original positive mask gives the
        # corresponding inequalities for the masked displacement and depths.
        if all(value > abs(state["U"][j])/4 for value in shifts+depths):
            groups[sigma].append(j)
    donors = groups[-1]+groups[1]
    assert len(donors) == 28
    work = [-response[j]*psi[j] for j in donors]
    retained = sum(work, ZERO)-maximum_deleted(work, 4)
    assert retained > arb("0.18")
    values = [(root*response[j])**4/n for j in donors]
    retained_moment = sum(values, ZERO)-maximum_deleted(values, 4)
    assert retained_moment > ZERO
    for sign, group in groups.items():
        print("donor sign", sign, "sites", len(group),
              "work", sum((-response[j]*psi[j] for j in group), ZERO).str(12))
    print("all certified donor work", sum(work, ZERO).str(12),
          "lower bound after deleting four", retained.str(12),
          "fourth moment lower bound after deleting four", retained_moment.str(12))
    return response


def restricted_moment(state, probe, response):
    n, K = state["n"], state["K"]
    root = arb(n).sqrt()
    kernel = K([ONE]+[ZERO]*(n-1))
    active = [i for i in range(n) if probe[i] > ZERO]
    deleted = set(sorted(range(n), key=lambda j: abs(response[j]).mid(), reverse=True)[:4])
    for j in deleted:
        assert all((abs(response[i])-abs(response[j])).upper() < TOL
                   for i in range(n) if i not in deleted)
    whole, repeated, distinct = ZERO, ZERO, ZERO
    for j in range(n):
        if j in deleted:
            continue
        terms = [root*kernel[(j-i) % n]*probe[i] for i in active]
        X = root*response[j]
        equal(X, sum(terms, ZERO))
        p2, p3, p4 = (sum((x**k for x in terms), ZERO) for k in (2, 3, 4))
        diagonal = 6*X**2*p2-3*p2**2-8*X*p3+6*p4
        elementary = [ONE, ZERO, ZERO, ZERO, ZERO]
        for x in terms:
            for k in range(4, 0, -1):
                elementary[k] += x*elementary[k-1]
        equal(X**4, diagonal+24*elementary[4])
        whole += X**4/n
        repeated += diagonal/n
        distinct += 24*elementary[4]/n
    equal(whole, repeated+distinct)
    print("trimmed fourth moment", whole.str(12), "repeated", repeated.str(12),
          "distinct", distinct.str(12))


def main():
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fixture = run_path("coordination/drafts/round-296-positive-sector-translated-price-contrast-check.py")
    with redirect_stdout(StringIO()):
        case = observe(fixture["main"], ("state", "psi", "price"))
    state, psi, price = (case[k] for k in ("state", "psi", "price"))
    g, H, v, K = (state[k] for k in ("gap", "H", "v", "K"))
    field = [-value for value in K(psi)]
    h = [p+3*x/4 for p, x in zip(price, g, strict=True)]
    good = {i for i in state["S"] if field[i] > h[i]}
    assert len(good) == 16
    assert all(field[i] < h[i] for i in state["S"] if i not in good)
    probe = [H*w*w/h[i] if i in good else ZERO for i, w in enumerate(v)]
    mass = sum((v[i]**2 for i in good), ZERO)
    assert sum((x*y for x, y in zip(probe, field, strict=True)), ZERO) > H*mass
    print("p=389 priced success mass", mass.str(12))
    response = donor_work(state, psi, probe)
    restricted_moment(state, probe, response)


if __name__ == "__main__":
    ctx.prec = 1024
    main()
