"""Replay the warm chronological support and restart contact bound in Arb."""

from runpy import run_path

from flint import arb, ctx


LOSS = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
CHRONOLOGY = run_path("coordination/drafts/round-296-chronological-occupation-residual-check.py")
ZERO, ONE = LOSS["ZERO"], LOSS["ONE"]
activation, equal, at_most, trace, losses = (
    LOSS[key] for key in ("activation", "equal", "at_most", "trace", "losses")
)
add, split, apply_occupation = (CHRONOLOGY[key] for key in ("add", "split", "apply_occupation"))


def scalar_upper(linear, reciprocal, lower, upper):
    linear, reciprocal = linear.upper(), reciprocal.upper()
    left = linear*lower+reciprocal/lower
    right = linear*upper+reciprocal/upper
    if linear < ZERO and reciprocal < ZERO:
        center = (reciprocal/linear).sqrt()
        center = center.max(lower).min(upper)
        return linear*center+reciprocal/center
    return left.max(right)


def check(case):
    n, T, b, K, dot, x, y = (case[key] for key in ("n", "T", "b", "K", "dot", "x", "z"))
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())
    f, zero_row = ONE/(n*T), [ZERO]*n
    floor = [ONE]+[f]*(n-1)
    root_n = arb(n).sqrt()
    cold, warm = trace(x, hi, ZERO, root_n), trace(y, hi, f, root_n)
    restarted = [x[lo]]
    for _ in range(lo, hi):
        restarted.append([value/2 for value in add(restarted[-1], K(activation(restarted[-1], f)))])
    reference = trace(restarted, hi-lo, f, root_n)
    w = [row[1] for row in reference]
    a, c, _ = zip(*warm[lo:hi], strict=True)
    H = [[F/(value*value) for F, value in zip(floor, row, strict=True)] for row in w]
    D = [[ONE/(ONE+value) for value in row] for row in H]

    def inner(left, right):
        return sum((dot(lrow, rrow) for lrow, rrow in zip(left, right, strict=True)), ZERO)

    def anchors(state):
        plus, minus, _ = split(state, K)
        return [add(plus, minus), *[minus]*(hi-lo-1)]

    def residual(rows, reciprocal):
        return [add(add(row, neg, -1), boundary, -1) for row, neg, boundary in zip(
            apply_occupation(rows, K), reciprocal, anchors(y[lo]), strict=True
        )]

    for row in residual(c, a):
        for value in row:
            equal(value, ZERO)
    aw = [row[0] for row in reference]
    rw = residual(w, aw)
    delta = add(x[lo], y[lo], -1)
    at_most(dot(delta, delta), 2*lo*(n-1)*f)
    for row, predicted in zip(rw, anchors(delta), strict=True):
        for value in add(row, predicted, -1):
            equal(value, ZERO)

    q0 = split([ONE]+[ZERO]*(n-1), K)[1]
    frequency = next(j for j in range(1, n//2) if case["symbol"][j] == -1)
    raw_g = [(2*arb.pi()*(frequency*i % n)/n).cos()/root_n for i in range(n)]
    g = add(raw_g, q0, -raw_g[0]/q0[0])
    h = [[ZERO]+[scale*u-v for u, v in zip(g[1:], case["v"][1:], strict=True)]
         for scale in (ONE+arb(s-lo)/(8*(hi-lo)) for s in range(lo, hi))]
    measured = inner(h, c)

    def adjoint(alpha, gamma, kappa):
        test = [add(add(hs, als, -1), ks, -1) for hs, als, ks in zip(h, alpha, kappa, strict=True)]
        lam, z = [], zero_row
        for test_s, gam, ds in reversed(list(zip(test, gamma, D, strict=True))):
            row = [d*(value+carry)+(ONE-d)*g for d, value, carry, g in zip(ds, test_s, z, gam, strict=True)]
            z = add(split(z, K)[1], K(row))
            lam.append(row)
        lam.reverse()
        adj, next_plus, sum_minus = [], zero_row, zero_row
        for row in reversed(lam):
            adj.append(add(add(row, sum_minus), next_plus, -1))
            next_plus, qm, _ = split(row, K)
            sum_minus = add(sum_minus, qm)
        adj.reverse()
        for ts, row, hs, gam, ad in zip(test, lam, H, gamma, adj, strict=True):
            for t, q, diag, g, value in zip(ts, row, hs, gam, ad, strict=True):
                equal(t-value, diag*(q-g))
        return lam, adj

    zero_rows = [zero_row]*(hi-lo)
    lam, _ = adjoint(zero_rows, zero_rows, zero_rows)
    boundary = -inner(lam, rw)
    first_plus = split(lam[0], K)[0]
    dual_sum = [sum(column, ZERO) for column in zip(*lam, strict=True)]
    equal(boundary, -dot(add(first_plus, split(dual_sum, K)[1]), delta))
    paired = [[F*(cs-ws)*(cs-ws)/(cs*ws) for F, cs, ws in zip(floor, cr, wr, strict=True)]
              for cr, wr in zip(c, w, strict=True)]
    for row, acr, cr, awr, wr in zip(paired, a, c, aw, w, strict=True):
        for value, ac, cc, av, cv, F in zip(row, acr, cr, awr, wr, floor, strict=True):
            equal(value, av*cc+cv*ac-2*F)
    charge = sum((sum(row, ZERO) for row in paired), ZERO)
    differences = [add(us, ys, -1) for us, ys in zip(restarted, y[lo:hi+1], strict=True)]
    changes = [add(after, before, -1) for before, after in zip(differences[:-1], differences[1:], strict=True)]
    mean_gaps = [rs[2]-ys[2] for rs, ys in zip(reference, warm[lo:hi], strict=True)]
    loss = dot(delta, delta)-dot(differences[-1], differences[-1])
    equal(loss, 2*charge+sum((dot(row, row) for row in changes), ZERO)
          +2*sum((gap*gap for gap in mean_gaps), ZERO))
    at_most(2*charge, loss)
    rho = [[q/v for q, v in zip(row, wr, strict=True)] for row, wr in zip(lam, w, strict=True)]
    remainder = inner(rho, paired)
    equal(measured, inner(h, w)+boundary+remainder)
    limit = arb(T)**arb("0.75")/case["G"]
    tail = inner([[(q-limit).nonnegative_part() for q in row] for row in rho], paired)
    at_most(remainder, limit*loss/2+tail)

    scale = ONE/16
    alpha = [[ZERO]+[scale*v for v in row[0][1:]] for row in cold[lo:hi]]
    gamma = [[ZERO]+[scale*v for v in row[1][1:]] for row in cold[lo:hi]]
    kappa = [[ZERO]+[ONE/64]*(n-1)]*(hi-lo)
    cap, _ = losses(cold, warm, x, y, lo, hi, 0, (n-1)*f, dot)
    cap *= scale
    lam, adj = adjoint(alpha, gamma, kappa)
    row_anchor = anchors(y[lo])
    boxes = [[((cv.min(wv)/2).lower(), (2*cv.max(wv)).upper())
              for cv, wv in zip(cr, wr, strict=True)] for cr, wr in zip(c, w, strict=True)]

    def support(fraction):
        value = cap+inner(kappa, c)+fraction*inner(lam, row_anchor)
        for hr, ar, kr, gr, lamr, adjr, br in zip(h, alpha, kappa, gamma, lam, adj, boxes, strict=True):
            for ht, at, kt, gt, lt, dt, (lower, upper), F in zip(hr, ar, kr, gr, lamr, adjr, br, floor, strict=True):
                value += scalar_upper(ht-at-kt-fraction*dt, F*(fraction*lt-gt), lower, upper)
        at_most(measured, value)
        return value

    unlinked = support(ZERO)
    full_adjoint = support(ONE)
    box_remainder = ZERO
    for diag, lm, gm, ws, box in zip(H, lam, gamma, w, boxes, strict=True):
        for d, q, g, u, (lower, upper) in zip(diag, lm, gm, ws, box, strict=True):
            radius = (((lower-u)*(lower-u)/lower).max((upper-u)*(upper-u)/upper))
            box_remainder += (d*(q-g)).nonnegative_part()*radius
    contact_at_w = inner(alpha, w)+inner(gamma, aw)
    centered = inner(h, w)-inner(lam, rw)+cap-contact_at_w+inner(kappa, c)-inner(kappa, w)
    at_most(centered+box_remainder, full_adjoint)
    at_most(full_adjoint, centered+box_remainder)
    best = min([full_adjoint, *(support(arb(k)/8) for k in range(1, 8))], key=lambda value: value.upper())
    assert best < unlinked
    half_loss = loss/2
    print(f"p={case['p']} clocks=[{lo},{hi}) joined readout={measured.str(10)}",
          f"box support={unlinked.str(10)} chronological trial={best.str(10)}",
          f"restart contact={charge.str(10)} half loss={half_loss.str(10)}",
          f"signed boundary={boundary.str(10)} signed contact={remainder.str(10)} tail={tail.str(10)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((97, 4), (2069, 11)):
        check(setup(dict(p=prime, T=T, eta="1/200")))
