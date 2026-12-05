"""Replay the common exterior time gate on the actual cold and warm paths."""

from itertools import product
from runpy import run_path

from flint import arb, ctx


LOSS = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
CHRONOLOGY = run_path("coordination/drafts/round-296-chronological-occupation-residual-check.py")
ZERO, ONE, trace, equal, at_most = (LOSS[key] for key in ("ZERO", "ONE", "trace", "equal", "at_most"))
add, split = CHRONOLOGY["add"], CHRONOLOGY["split"]


def check(case):
    n, T, b, K, dot, x, y = (case[key] for key in ("n", "T", "b", "K", "dot", "x", "z"))
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())
    f = ONE/(n*T)
    paths = (x, y)
    factors = tuple(trace(path, b, floor, arb(n).sqrt()) for path, floor in zip(paths, (ZERO, f), strict=True))
    exterior = set(range(1, n)).difference(case["S"])
    deep = max(case["S"], key=lambda i: (-x[b][i]).mid())
    q0 = split([ONE]+[ZERO]*(n-1), K)[1]
    qd = split([ONE if i == deep else ZERO for i in range(n)], K)[1]
    anchored = add(qd, q0, -qd[0]/q0[0])
    probe = [a*case["v"][deep]/anchored[deep] for a in anchored]
    equal(probe[0], ZERO)
    limit = ONE/(4*T)
    widths, budget = [], [ZERO, ZERO]
    full, retained, near_floor, removed, far_floor = (ZERO,)*5
    dropped_mass = [ZERO, ZERO]
    deleted_count, retained_count = 0, 0
    root = lo
    while root < hi:
        end = min(2*root, hi)
        natural_width = int((arb(root)**arb("0.75")/arb(T).sqrt()).floor().unique_fmpz())
        width = min(natural_width, root//4, b-hi)
        widths.append(width)
        lags = range(-width, width+1)
        for u, w in product(range(2), repeat=2):
            for lag in lags:
                initial = add(paths[u][root+lag], paths[w][root], -1)
                final = add(paths[u][end+lag], paths[w][end], -1)
                injection = (n-1)*f*(end-root) if u != w else ZERO
                bulk_baseline = 2*(n-1)*f if u == w == 1 else ZERO
                contact, directed, squared = ZERO, ZERO, ZERO
                for s in range(root, end):
                    au, cu, mu = factors[u][s+lag]
                    aw, cw, mw = factors[w][s]
                    mixed = dot(au, cw)
                    directed += dot(au[1:], cw[1:])
                    contact += mixed+dot(cu, aw)-2-bulk_baseline
                    before = add(paths[u][s+lag], paths[w][s], -1)
                    after = add(paths[u][s+lag+1], paths[w][s+1], -1)
                    change = add(after, before, -1)
                    squared += dot(change, change)+2*(mu-mw)*(mu-mw)
                equal(dot(initial, initial)-dot(final, final)+2*injection, squared+2*contact)
                bound = dot(initial, initial)/2+injection+(end-root)*bulk_baseline
                at_most(directed, bound)
                budget[w] += bound/len(lags)

        for s in range(root, end):
            for i in exterior:
                cold, warm = (path_factors[s][1][i] for path_factors in factors)
                difference = warm-cold
                full += probe[i]*difference
                depths = [sum((path_factors[s+j][0][i] for j in lags), ZERO)/len(lags)
                          for path_factors in factors]
                depth = depths[0].max(depths[1])
                if depth >= limit:
                    dropped_mass[0] += cold
                    dropped_mass[1] += warm
                    removed += probe[i]*difference
                    deleted_count += 1
                else:
                    assert depth < limit
                    positive_warm = y[s][i].nonnegative_part()
                    floor_correction = warm-positive_warm
                    retained += probe[i]*(positive_warm-cold)
                    retained_count += 1
                    if abs(y[s][i]) >= limit:
                        at_most(floor_correction, f/limit)
                        far_floor += probe[i]*floor_correction
                    else:
                        assert abs(y[s][i]) < limit
                        near_floor += probe[i]*floor_correction
        root = end

    equal(full, retained+near_floor+removed+far_floor)
    for mass, cap in zip(dropped_mass, budget, strict=True):
        at_most(limit*mass, cap)
    assert retained_count and deleted_count
    print(f"p={case['p']} widths={widths} deleted={deleted_count} retained={retained_count}",
          f"full pairing={full.str(9)} common-gate signed pairing={(retained+near_floor).str(9)}",
          f"removed signed difference={removed.str(9)} far-floor restoration={far_floor.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((181, 5), (2069, 11)):
        check(setup(dict(p=prime, T=T, eta="1/200")))
