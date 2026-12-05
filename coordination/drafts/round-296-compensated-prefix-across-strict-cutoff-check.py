"""Check the compensated strict-cutoff transport on rational and physical data."""

from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import product
from runpy import run_path

from flint import arb, ctx


def multiplier(prefix, level, cutoff):
    height = min(prefix, level)
    return height/prefix if height > cutoff else 0


def coefficient_check():
    count = 0
    for x, xp, level, lp in product(map(Q, range(10)), repeat=4):
        r = max(x, xp)
        if r <= 4:
            continue
        change = multiplier(xp, lp, 1)-multiplier(x, level, 1)
        assert r*abs(change) <= 2*(abs(xp-x)+abs(lp-level)+1)
        count += 1
    assert count == 7500
    print("Exact deep multiplier comparisons", count)


def rational_price_check():
    n, T, M, G = 8, 2**20, 4, 16
    q, t1, theta = Q(1, M**3*T), Q(1, 1024), Q(1, 128)
    L, Lp, budget = 2*q, 8*q, Q(1, 64)
    kernel = [Q(k, 16) for k in (2, -2, 1, -1, 2, -1, 1, -2)]
    assert sum(kernel) == 0
    donors = {1, 2, 3, 4}
    deep = [2*t1 if j in donors else 0 for j in range(n)]
    W = [3*G**3*q if j in {2, 3, 4} else 0 for j in range(n)]
    p = [0, 4*q, 4*q, 64*q, 0, 0, 0, 0]
    pp = [0, 0, 4*q, 64*q, 3*q, 0, 0, 0]

    def complete(prefix, level):
        prefix[5] = budget-sum(max(x-level, 0) for x in prefix)+level
        B = [max(x-level, 0) for x in prefix]
        assert sum(B) == budget and B[5] > 0
        return B, [multiplier(x, level, q) for x in prefix]

    B, old = complete(p, L)
    Bp, new = complete(pp, Lp)
    U = [u-x for u, x in zip(deep, p, strict=True)]
    Up = [u-x for u, x in zip(deep, pp, strict=True)]
    f = [-min(x, L) for x in p]
    cutoff = M*M*Q(1, T*1024)/(theta**2)
    assert all(max(p[j], pp[j]) <= t1/4 and abs(f[j]) <= cutoff for j in donors)
    assert all(W[j] <= M**3*abs(U[j]) for j in donors)

    def K(row, i):
        return sum(kernel[(i-j) % n]*x for j, x in enumerate(row))

    J = set()
    for j in donors:
        timed = W[j] <= G**3*abs(f[j]) and abs(f[j]) <= cutoff
        gamma = -f[j]/p[j] if p[j] else 0
        rectangle = (W[j] > G**3*abs(f[j]) and gamma > Q(1, G)
                     and U[j] > 0 and deep[j] <= M*t1
                     and p[j] <= M**3*deep[j]/G**2)
        if timed or rectangle:
            J.add(j)
    assert J == {1, 2}
    assert old[3] == Q(1, 32) and old[4] == 0
    assert all(old[j] <= Q(1, G) for j in donors-J)

    for i in (0, 7):
        shallow = i == 0
        before = J if shallow else {1}
        after = donors if shallow else before
        assert all(0 <= old[j] <= 1 and 0 <= new[j] <= 1 for j in donors)
        price = theta-K(B, i)+K([(1-(old[j] if j in before else 0))*deep[j] for j in range(n)], i)
        trial = theta-K(Bp, i)+K([(1-(new[j] if j in after else 0))*deep[j] for j in range(n)], i)
        assert min(price, trial) >= theta/4
        y = -K([old[j]*U[j] if j in donors else 0 for j in range(n)], i)
        yp = -K([new[j]*Up[j] if j in donors else 0 for j in range(n)], i)
        prefix = K([new[j]*pp[j]-old[j]*p[j] if j in donors else 0 for j in range(n)], i)
        water = K([v-u for u, v in zip(B, Bp, strict=True)], i)
        patch = K([old[j]*deep[j] if j in after-before else 0 for j in range(n)], i)
        tail = K([(new[j]-old[j])*deep[j] if j in donors-after else 0 for j in range(n)], i)
        assert (yp-trial)-(y-price) == prefix+water+patch-tail
        assert abs(patch) <= theta/(2*G)
        if shallow:
            assert tail == 0 and patch != 0
            assert abs(yp-y) > 20*abs((yp-trial)-(y-price))
            print("Rational shallow row sender and priced changes", yp-y, (yp-trial)-(y-price))
        else:
            assert tail != 0


def physical_check():
    ctx.prec = 1024
    r279 = run_path("research/paley-279-signed-retention-rate-gap-check.py")
    projection = run_path("coordination/drafts/round-296-water-level-prefix-stability-check.py")
    clip, equal = projection["clip"], projection["equal"]
    with redirect_stdout(StringIO()):
        state = r279["setup"]()(dict(p=389, T=6, eta="1/200"))
    n, T, a, K, U = (state[key] for key in ("n", "T", "a", "K", "U"))
    zero = arb(0)
    assert all(value == zero for value in state["u2"])
    prefix, earlier = state["x"][a], state["x"][a-1]
    old_prefix = [((prefix[0]**2+4).sqrt()-prefix[0])/2]+[(-x).max(zero) for x in prefix[1:]]
    new_prefix = [((earlier[0]**2+4).sqrt()-earlier[0])/2]+[(-x).max(zero) for x in earlier[1:]]
    dP = [v-u for u, v in zip(old_prefix, new_prefix, strict=True)]
    excess = [u-v for u, v in zip(dP, state["diff"], strict=True)]
    budget = state["theta"]*arb(n).sqrt()/(4*state["flat"])
    _, Bp = clip(excess, budget)
    Fp = [b-x for b, x in zip(Bp, excess, strict=True)]
    db = K([v-u for u, v in zip(state["B"], Bp, strict=True)])
    cutoff = arb(1)/(4**3*T)
    top, envelope = 1/arb(T).sqrt(), arb(T)**(-3*arb(1)/40)
    kept = []
    for j, u in enumerate(U):
        depth = -state["x"][state["b"]][j] if j in state["S"] else abs(u)
        height = state["cold"][0][j].max(state["warm"][0][j])
        height = height.max(state["cold"][22][j]).max(state["warm"][22][j])
        kept.append(j != 0 and cutoff < depth <= top
                    and state["W"][j] <= 4**3*abs(u) and height <= envelope*abs(u))
    m = [f/d if abs(f) > cutoff else zero for f, d in zip(state["F"], state["diff"], strict=True)]
    mp = [-f/x if abs(f) > cutoff else zero for f, x in zip(Fp, excess, strict=True)]
    Y = K([-b*u if use else zero for b, u, use in zip(m, U, kept, strict=True)])
    Yp = K([-b*(u-x) if use else zero for b, u, x, use in zip(mp, U, dP, kept, strict=True)])
    component = K([
        (-(f if abs(f) > cutoff else zero)+(g if abs(g) > cutoff else zero)-(b-c)*u)
        if use else zero
        for f, g, b, c, u, use in zip(Fp, state["F"], mp, m, state["u0"], kept, strict=True)
    ])
    for i in state["S"]:
        equal((Yp[i]-Y[i])+db[i], component[i]+db[i])
    assert state["symbol"][n//2] == -1
    amplitude = sum(((-1)**j*u for j, u in enumerate(U)), zero)/n
    support, energy = (3, 12, 24, 169), n*amplitude**2
    equal(sum(((amplitude*(-1)**j)**2 for j in support), zero), len(support)*energy/n)
    print("p=389 physical priced rows", len(state["S"]), "with the full parity-bank restriction")


if __name__ == "__main__":
    coefficient_check()
    rational_price_check()
    physical_check()
