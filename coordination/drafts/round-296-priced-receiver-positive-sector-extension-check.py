"""Verify the priced vector and the exterior Gram certificate in Arb."""

from runpy import run_path

from flint import arb, arb_mat, ctx


SLOW = run_path("coordination/drafts/round-296-slow-receiver-occupation-collapse-check.py")
ZERO, ONE = SLOW["ZERO"], SLOW["ONE"]
column, dot, norm, equal, at_most, sector = (
    SLOW[key] for key in ("column", "dot", "norm", "equal", "at_most", "sector")
)


def exact_vector(left, right):
    for u, v in zip(SLOW["entries"](left), SLOW["entries"](right), strict=True):
        equal(u, v)


def replay(state, cutoff):
    p, T, n, a, b = (state[k] for k in ("p", "T", "n", "a", "b"))
    x, y, K, ker = (state[k] for k in ("x", "z", "K", "ker"))
    sites = sorted(state["S"])
    site_set = set(sites)
    exterior = [i for i in range(n) if i not in site_set]
    one = column([ONE]*len(sites))
    identity = arb_mat([[ONE if i == j else ZERO for j in sites] for i in sites])
    Kss = arb_mat([[ker[(i-j) % n] for j in sites] for i in sites])
    A = arb_mat([[ker[(i-j) % n]/2 for j in exterior] for i in sites])
    C = (identity+Kss)/2
    B = identity-C
    v = column([state["v"][i] for i in sites])
    _, low = SLOW["slow_part"](C, v, cutoff)
    assert norm(low).lower() > ZERO

    def lift(coords, indices):
        selected = dict(zip(indices, SLOW["entries"](coords), strict=True))
        return [selected.get(i, ZERO) for i in range(n)]

    def restrict(row, indices):
        return column([row[i] for i in indices])

    for f in (v, low):
        outside_weight = lift(A.transpose()*f, exterior)
        positive_weight = column(sector(outside_weight, 1, K))
        negative_weight = column(sector(outside_weight, -1, K))
        exact_vector(positive_weight, column(sector(lift(B*f, sites), 1, K)))
        exact_vector(negative_weight, -column(sector(lift(C*f, sites), -1, K)))
    low_weight = A.transpose()*low
    low_negative_norm = norm(column(sector(lift(low_weight, exterior), -1, K)))
    at_most(low_negative_norm, cutoff*norm(low))

    l = a+1
    trace = SLOW["RECEIVER"]["BASE"]["trace"]
    warm = trace(y, b, ONE/(n*T), arb(n).sqrt())
    history = [sum((warm[s][1][i] for s in range(l, b)), ZERO) for i in range(n)]
    mean = sum(history, ZERO)/n
    positive = sector(history, 1, K)
    negative = sector(history, -1, K)
    actual_exterior = restrict(positive, exterior)
    at_most(abs(dot(low_weight, restrict(negative, exterior))),
            low_negative_norm*norm(column(negative)))

    priced = restrict(state["gap"], sites)+(state["theta"]+mean)*one
    dx = [u-v for u, v in zip(x[b], x[l], strict=True)]
    dy_minus_dx = [u-v-d for u, v, d in zip(y[b], y[l], dx, strict=True)]
    prefix = column([-x[l][i]-abs(x[a][i]) for i in sites])
    error = (prefix-restrict(sector(dx, 1, K), sites)
             +restrict(sector(dy_minus_dx, -1, K), sites))
    exact_vector(restrict(positive, sites), -priced+error)
    exact_vector(A*actual_exterior, -B*(priced-error))
    equal(-dot(low_weight, actual_exterior), dot(B*low, priced-error))

    gram = C*B-one*one.transpose()/(4*n)
    SLOW["RECEIVER"]["check_zero"](gram-A*A.transpose())
    target = B*(priced-error)
    dual = gram.solve(target)
    min_extension = -A.transpose()*dual
    exact_vector(A*min_extension, -target)
    equal(norm(min_extension)**2, dot(target, dual))
    at_most(norm(min_extension), norm(actual_exterior))
    at_most(dot(dual, B*priced)-norm(error)*norm(B*dual),
            norm(actual_exterior)*norm(A.transpose()*dual))
    print(f"p={p} rows={len(sites)}", "priced vector error", norm(error).str(10),
          "low exterior negative norm", low_negative_norm.str(10),
          "optimal exterior norm for exact fit", norm(min_extension).str(10),
          "measured exterior norm", norm(actual_exterior).str(10))
    receiver_charge = restrict(state["gap"], sites)+state["theta"]*one
    for label, f in (("original", v), ("uniform", one/arb(len(sites)).sqrt())):
        full = lift(f, sites)
        complement = [u-q for u, q in zip(full, sector(full, -1, K), strict=True)]
        leakage = max((-u).nonnegative_part().upper() for u in complement)
        equal(dot(f, receiver_charge), -dot(column(complement), column(history))+dot(f, error))
        at_most(dot(f, receiver_charge), n*mean*leakage+norm(f)*norm(error))
        print(label, "static negative leakage divided by average receiver mass",
              (n*leakage/dot(one, f)).str(9))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    replay(setup(dict(p=181, T=5, eta="119/1000")), arb(9)/20)
    replay(setup(dict(p=389, T=6, eta="1/200")), ONE/4)
