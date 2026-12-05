"""Verify the signed warm restart transfer with the genuine receiver in Arb."""

from runpy import run_path

from flint import arb, ctx


RESTART = run_path("coordination/drafts/round-296-warm-bank-chronological-price-support-check.py")
ZERO, ONE, add, split, activation, trace, equal, at_most = (
    RESTART[key] for key in ("ZERO", "ONE", "add", "split", "activation", "trace", "equal", "at_most")
)


def check(case):
    n, T, b, K, dot, x, y, v = (case[key] for key in ("n", "T", "b", "K", "dot", "x", "z", "v"))
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())
    root_n = arb(n).sqrt()
    f = ONE/(n*T)
    floor = [ONE]+[f]*(n-1)
    restarted = [x[lo]]
    for _ in range(lo, hi):
        restarted.append([value/2 for value in add(restarted[-1], K(activation(restarted[-1], f)))])
    c = [row[1] for row in trace(y[lo:hi], hi-lo, f, root_n)]
    w = [row[1] for row in trace(restarted, hi-lo, f, root_n)]
    e = [add(y_s, u_s, -1) for y_s, u_s in zip(y[lo:hi+1], restarted, strict=True)]
    de = [add(after, before, -1) for before, after in zip(e[:-1], e[1:], strict=True)]
    p_v, q_v, mean_v = split(v, K)
    balance = ZERO
    p_price, q_price, j_price = ZERO, ZERO, ZERO
    p_mask, q_mask, j_mask = ZERO, ZERO, ZERO
    probe_error = ZERO

    q0 = split([ONE]+[ZERO]*(n-1), K)[1]

    def anchored_negative(row):
        negative = split(row, K)[1]
        return add(negative, q0, -negative[0]/q0[0])

    frequency = next(j for j in range(1, n//2) if case["symbol"][j] == -1)
    g_star = anchored_negative([(2*arb.pi()*(frequency*i % n)/n).cos()/root_n for i in range(n)])
    exterior = [i for i in range(1, n) if i not in case["S"] and g_star[i] < ZERO]
    sites = [set(exterior[:2]), set(exterior[2:4])]
    probes = [anchored_negative([ONE/16 if i in selected else ZERO for i in range(n)])
              for selected in sites]
    blocks = [range(hi-10, hi-3), range(hi-7, hi)]

    for s, cs, ws, es, velocity in zip(range(lo, hi), c, w, e[1:], de, strict=True):
        weights = [(ONE-arb(abs(s-block.start-3))/3)/2 if s in block else ZERO for block in blocks]
        correction, selected_mask = [ZERO]*n, [ZERO]*n
        for selected, probe, weight in zip(sites, probes, weights, strict=True):
            correction = add(correction, probe, weight)
            masked = [g-p if i in selected else ZERO for i, (g, p) in enumerate(zip(g_star, probe, strict=True))]
            selected_mask = add(selected_mask, masked, weight)
        h = add(add(add(g_star, correction, -1), selected_mask, -1), v, -1)
        dc = add(cs, ws, -1)
        mean_step = sum(dc, ZERO)
        p_s, q_s, mean_mask = split(selected_mask, K)
        balance += dot(h, dc)
        p_price -= dot(p_v, es)
        q_price += dot(q_v, velocity)
        j_price -= mean_v*mean_step
        p_mask -= dot(p_s, es)
        q_mask += dot(q_s, velocity)
        j_mask -= mean_mask*mean_step
        probe_error -= dot(add(g_star, correction, -1), velocity)

    equal(q_price, dot(q_v, add(e[-1], e[0], -1)))
    equal(balance, p_price+q_price+j_price+p_mask+q_mask+j_mask+probe_error)
    price_error = sum((dot(v, add(ws, cs, -1)) for cs, ws in zip(c, w, strict=True)), ZERO)
    equal(price_error, p_price+q_price+j_price)

    charge = sum((F*(z-u)*(z-u)/(z*u) for cr, wr in zip(c, w, strict=True)
                  for F, z, u in zip(floor, cr, wr, strict=True)), ZERO)
    energy_loss = (dot(e[0], e[0])-dot(e[-1], e[-1]))/2
    at_most(charge, energy_loss)

    def receiver_cap(t):
        squared_roots = ZERO
        for row in w:
            for i in case["S"]:
                a = v[i]*row[i]
                root = (t*f+a).sqrt()+(t*f).sqrt()
                squared_roots += (a/root)*(a/root)
        cap = t*energy_loss+squared_roots
        at_most(price_error, cap)
        return cap

    trial = arb(T)**arb("0.75")/case["G"]
    best = min((receiver_cap(trial*arb(2)**k) for k in range(-4, 5)), key=lambda value: value.upper())
    print(f"p={case['p']} on [{lo},{hi})",
          f"price error={price_error.str(9)} P={p_price.str(9)} Q={q_price.str(9)} J={j_price.str(9)}",
          f"joint transfer={balance.str(9)} selected P={p_mask.str(9)} selected Q={q_mask.str(9)}",
          f"one-sided trial cap={best.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((97, 4), (2069, 11)):
        check(setup(dict(p=prime, T=T, eta="1/200")))
