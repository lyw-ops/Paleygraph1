"""Replay the exterior-energy shortage on physical R296 price rows."""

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


def dot(left, right):
    return sum((u*v for u, v in zip(left, right, strict=True)), ZERO)


def norm(row):
    return dot(row, row).nonnegative_part().sqrt()


def replay(p, state, source, price):
    n, K, sites, v, H = (state[key] for key in ("n", "K", "S", "v", "H"))
    frozen = [value if i in sites else ZERO for i, value in enumerate(source)]
    exterior = [u-z for u, z in zip(source, frozen, strict=True)]
    R = norm(exterior)
    Bz = K(frozen)
    output = [-value for value in K(source)]
    h = [price[i]+3*H*v[i]/4 if i in sites else ZERO for i in range(n)]
    target = [h[i]+Bz[i] if i in sites else ZERO for i in range(n)]
    assert all(h[i] > ZERO for i in sites)
    actual = sum((v[i]*(h[i]-output[i]).max(ZERO) for i in sites), ZERO)
    bad = sum((v[i]*v[i] for i in sites if output[i] <= h[i]), ZERO)
    signs = (-1, 1)
    support = [[j for j in range(n) if sign*exterior[j] > ZERO] for sign in signs]
    radii = [norm([exterior[j] for j in active]) for active in support]
    indices = set(sites[::2])
    tests = [v, [w if i in indices else ZERO for i, w in enumerate(v)]]
    dual_values = []
    for f in tests:
        Kf = K(f)
        internal = [Kf[i] for i in sites]
        external = [w for i, w in enumerate(Kf) if i not in sites]
        constant = sum(f, ZERO)
        equal(dot(external, external), dot(f, f)-constant*constant/n-dot(internal, internal))
        all_energy = R*norm(external)
        bound = ZERO
        optimizer = [ZERO]*n
        for sign, active, radius in zip(signs, support, radii, strict=True):
            coefficients = [(-sign*Kf[j]).max(ZERO) for j in active]
            favorable = norm(coefficients)
            bound += radius*favorable
            if favorable > ZERO:
                for j, coefficient in zip(active, coefficients, strict=True):
                    optimizer[j] = sign*radius*coefficient/favorable
            else:
                equal(favorable, ZERO)
        at_most(bound, all_energy)
        equal(-dot(Kf, optimizer), bound)
        dual = dot(f, target)-bound
        at_most(dual, actual)
        dual_values.append(dual)
        if p == 181 and f is v:
            # Reflection makes both receiver deficits equal at this extremum.
            primal = sum((v[i]*(target[i]+value).max(ZERO)
                          for i, value in enumerate(K(optimizer)) if i in sites), ZERO)
            assert dual > ZERO
            equal(dual, primal)
    denominator = norm([value.max(ZERO) for value in target])+R
    lower = dual_values[0].max(ZERO).max(dual_values[1]).max(ZERO)/denominator
    at_most(lower*lower, bad)
    print(f"p={p} froze {len(sites)} rows",
          "internal norm", norm(frozen).str(11), "exterior norm", R.str(11),
          "full-weight signed dual", dual_values[0].str(11),
          "weighted actual shortage", actual.str(11),
          "certified bad mass lower bound", (lower*lower).str(11))


def fixtures():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    contrast = run_path("coordination/drafts/round-296-positive-sector-translated-price-contrast-check.py")
    with redirect_stdout(StringIO()):
        state, fields, *_ = base["setup"]()
        p389 = observe(contrast["main"], ("state", "psi", "price"))
    prefix = state["K"](state["B"])
    price = [state["theta"]+warm-u for warm, u in zip(state["beta"], prefix, strict=True)]
    source = [u*m for u, m in zip(state["U"], fields["mask"], strict=True)]
    replay(181, state, source, price)
    replay(389, p389["state"], p389["psi"], p389["price"])
    thinner_sender(p389)


def thinner_sender(fixture):
    state, source, price = (fixture[key] for key in ("state", "psi", "price"))
    n, K, sites, g = (state[key] for key in ("n", "K", "S", "gap"))
    erased = {j for i in (25, 31, 36, 56, 87) for j in (i, (-i) % n)}
    assert erased.isdisjoint(sites) and all(abs(source[j]) > ZERO for j in erased)
    new_source = [ZERO if i in erased else value for i, value in enumerate(source)]
    old, new = K(source), K(new_source)
    old_margin = min(-old[i]-g[i]-price[i] for i in sites)
    new_margin = min(-new[i]-g[i]-price[i] for i in sites)
    assert old_margin < ZERO < new_margin
    print("p=389 five exterior reflection pairs",
          "old full-threshold minimum margin", old_margin.str(12),
          "new full-threshold minimum margin", new_margin.str(12))


def overshoot_control():
    # Cyclic reflection -P, two receiver rows, all input on the first.
    inv_root2 = ONE/arb(2).sqrt()
    v = [inv_root2, inv_root2]
    target = [ONE/2-8*ONE/3, ONE/2+4*ONE/3]
    assert dot(v, target) < ZERO
    f = [ZERO, v[1]]
    exact = dot(f, target)
    equal(exact, dot(v, [value.max(ZERO) for value in target]))
    bound = exact/norm([value.max(ZERO) for value in target])
    equal(bound*bound, ONE/2)
    print("exact cyclic overshoot control: certified missed squared mass 1/2")


if __name__ == "__main__":
    ctx.prec = 1024
    fixtures()
    overshoot_control()
