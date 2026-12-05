"""Replay the anchored transfer of the deep part of the original warm price."""

from runpy import run_path

from flint import arb, arb_mat, ctx


LOSS = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
CHRONOLOGY = run_path("coordination/drafts/round-296-chronological-occupation-residual-check.py")
ZERO, ONE, trace, equal, at_most = (LOSS[key] for key in ("ZERO", "ONE", "trace", "equal", "at_most"))
add, split = CHRONOLOGY["add"], CHRONOLOGY["split"]


def check(case):
    n, T, b, K, dot, x, y, v, sites = (case[key] for key in ("n", "T", "b", "K", "dot", "x", "z", "v", "S"))
    lo = case["a"]+1
    hi = b-int((arb(case["a"])/case["G"]).floor().unique_fmpz())
    depths = {i: -x[b][i] for i in sites}
    minimum = min(depths.values(), key=lambda value: value.mid())
    maximum = max(depths.values(), key=lambda value: value.mid())
    assert maximum > minimum
    priced_depths = [depths[i] for i in sites if case["beta"][i] > ZERO]
    if priced_depths:
        priced_maximum = max(priced_depths, key=lambda value: value.mid())
        if priced_maximum > minimum:
            maximum = priced_maximum
    cutoff = (maximum+minimum)/2
    deep = sorted(i for i in sites if depths[i] > cutoff)
    shallow = set(sites).difference(deep)
    exterior = set(range(1, n)).difference(sites)
    assert deep and shallow

    def mask(row, selected):
        return [a if i in selected else ZERO for i, a in enumerate(row)]

    def occupation(path, floor):
        rows = trace(path[lo:hi], hi-lo, floor, arb(n).sqrt())
        return [sum(column, ZERO) for column in zip(*(row[1] for row in rows), strict=True)]

    cold = occupation(x, ZERO)
    warm = occupation(y, ONE/(n*T))
    difference = add(warm, cold, -1)
    p, q, mean = split(difference, K)
    endpoint = add(add(y[lo], y[hi], -1), add(x[lo], x[hi], -1), -1)
    for qz, qe in zip(q, split(endpoint, K)[1], strict=True):
        equal(qz, qe)

    q0 = split([ONE]+[ZERO]*(n-1), K)[1]

    def anchored_column(i):
        q_ei = split([ONE if i == j else ZERO for j in range(n)], K)[1]
        return add(q_ei, q0, -q_ei[0]/q0[0])

    columns = [anchored_column(i) for i in deep]
    gram = arb_mat([[column[i] for column in columns] for i in deep])
    solution = gram.solve(arb_mat([[v[i]] for i in deep]))
    psi = [sum((column[j]*solution[k, 0] for k, column in enumerate(columns)), ZERO) for j in range(n)]
    equal(psi[0], ZERO)
    equal(sum(psi, ZERO), ZERO)
    for i in deep:
        equal(psi[i], v[i])
    equal(dot(psi, psi), sum((v[i]*solution[k, 0] for k, i in enumerate(deep)), ZERO))

    v_deep = mask(v, deep)
    v_shallow = mask(v, shallow)
    full_deep = dot(v_deep, warm)
    physical_deep = dot(v_deep, case["beta"])
    physical_shallow = dot(v_shallow, case["beta"])
    gate_restoration = full_deep-physical_deep
    at_most(ZERO, gate_restoration)
    cold_receiver = dot(mask(psi, sites), cold)
    other_receivers = dot(mask(psi, shallow), warm)
    outside = mask(psi, exterior)
    outside_p = dot(outside, p)
    outside_q = dot(outside, q)
    outside_mean = mean*sum(outside, ZERO)
    endpoint_work = dot(psi, q)
    equal(full_deep, endpoint_work+cold_receiver-other_receivers-outside_p-outside_q-outside_mean)
    restoration = endpoint_work-other_receivers-outside_q-outside_mean-gate_restoration
    equal(physical_deep, -outside_p+cold_receiver+restoration)
    equal(-dot(v, case["beta"]), outside_p-cold_receiver-physical_shallow-restoration)
    print(f"p={case['p']} depth multiple={(cutoff/case['theta']).str(9)} deep={len(deep)} shallow={len(shallow)}",
          f"deep debit={physical_deep.str(9)} full occupation debit={full_deep.str(9)}",
          f"exterior positive pairing={outside_p.str(9)} other receiver pairing={other_receivers.str(9)}",
          f"cold receiver restoration={cold_receiver.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((181, 5), (2069, 11)):
        check(setup(dict(p=prime, T=T, eta="1/200")))
