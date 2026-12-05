"""Verify the chronological occupation residual on actual Paley flows."""

from runpy import run_path

from flint import arb, ctx


ENDPOINT = run_path("coordination/drafts/round-296-priced-exterior-endpoint-moment-obstruction-check.py")
CONTACT = ENDPOINT["CONTACT"]
ZERO, ONE = ENDPOINT["ZERO"], ENDPOINT["ONE"]
equal, at_most, trace, losses = (ENDPOINT[key] for key in ("equal", "at_most", "trace", "losses"))


def add(x, y, scale=1):
    return [a+scale*b for a, b in zip(x, y, strict=True)]


def total(rows):
    return [sum(values, ZERO) for values in zip(*rows, strict=True)]


def split(row, K):
    mean = sum(row, ZERO)/len(row)
    rotated = K(row)
    return ([(z-mean+v)/2 for z, v in zip(row, rotated, strict=True)],
            [(z-mean-v)/2 for z, v in zip(row, rotated, strict=True)], mean)


def apply_occupation(rows, K):
    prefix = previous = [ZERO]*len(rows[0])
    output = []
    for row in rows:
        output.append(add(add(row, prefix), previous, -1))
        previous, negative, _ = split(row, K)
        prefix = add(prefix, negative)
    return output


def inverse_energy(residual, K, dot):
    h, n = len(residual), len(residual[0])
    parts = [split(row, K) for row in residual]
    plus, minus, means = zip(*parts, strict=True)
    prefix = [[ZERO]*n]
    for row in plus:
        prefix.append(add(prefix[-1], row))
    average = [value/(h+1) for value in total(prefix)]
    centered = [add(row, average, -1) for row in prefix]
    green = 2*sum((dot(row, row) for row in centered), ZERO)
    negative_total = total(minus)
    negative = 2*sum((dot(row, row) for row in minus), ZERO)-2*dot(negative_total, negative_total)/(h+1)
    return green+negative+n*sum((value**2 for value in means), ZERO)


def compare(case, true, candidate, actual_floor, candidate_floor, label, lower_charge=ZERO):
    n, l, K, dot = case["n"], case["a"]+1, case["K"], case["dot"]
    a, c = true
    trial_a, trial_c = candidate
    p_anchor, q_anchor, _ = split(case["z"][l], K)
    boundary = [add(p_anchor, q_anchor), *[q_anchor]*(len(c)-1)]
    for row, negative, anchor in zip(apply_occupation(c, K), a, boundary, strict=True):
        for value in add(add(row, negative, -1), anchor, -1):
            equal(value, ZERO)
    residual = [add(add(line, negative, -1), anchor, -1)
                for line, negative, anchor in zip(apply_occupation(trial_c, K), trial_a, boundary, strict=True)]
    error = [add(u, v, -1) for u, v in zip(trial_c, c, strict=True)]
    energy = sum((dot(u, v) for u, v in zip(error, apply_occupation(error, K), strict=True)), ZERO)

    plus, minus, means = zip(*(split(row, K) for row in error), strict=True)
    q_error = total(minus)
    plus_changes = [add(after, before, -1) for before, after in zip(plus[:-1], plus[1:], strict=True)]
    positive = (dot(plus[0], plus[0])+dot(plus[-1], plus[-1])
                +sum((dot(row, row) for row in plus_changes), ZERO))/2
    explicit = (positive+n*sum((mean**2 for mean in means), ZERO)
                +(sum((dot(row, row) for row in minus), ZERO)+dot(q_error, q_error))/2)
    equal(explicit, energy)

    roots = [(u.sqrt(), v.sqrt()) for u, v in zip(actual_floor, candidate_floor, strict=True)]
    shared = sum((u*v for u, v in roots), ZERO)
    root_difference = [u-v for u, v in roots]
    floor_gap = len(c)*dot(root_difference, root_difference)
    contact = sum((dot(ac, last_c)+dot(last_a, cc)-2*shared
                   for ac, cc, last_a, last_c in zip(trial_a, trial_c, a, c, strict=True)), ZERO)
    work = sum((dot(a1, a2) for a1, a2 in zip(error, residual, strict=True)), ZERO)
    assert all(value.is_finite() for value in (energy, contact, work, floor_gap)), (
        energy, contact, work, floor_gap
    )
    equal(energy+contact, work+floor_gap)
    at_most(lower_charge, contact)
    U = inverse_energy(residual, K, dot).nonnegative_part().sqrt()
    root_bound = (U+(U**2+4*floor_gap).sqrt())/2
    at_most(energy.nonnegative_part().sqrt(), root_bound)
    w = split(case["v"], K)[1]
    readout = dot(w, total(error))
    at_most(abs(readout), arb(2).sqrt()*dot(w, w).sqrt()*root_bound)
    h = len(c)
    center = dot(w, total(residual))/(h+1)
    radius = (arb(2*h)/(h+1)*dot(w, w)*(U**2/4+floor_gap-lower_charge)).nonnegative_part().sqrt()
    at_most(abs(readout-center), radius)
    print(label, "priced readout change", readout.str(11), "inverse residual norm", U.str(11),
          "quadratic trajectory error", energy.str(11), "mixed contact", contact.str(11),
          "residual work", work.str(11), "signed interval center and radius", center.str(11), radius.str(11))
    return readout, U, work, residual


def physical_check(case):
    n, a, b, T, x, y = (case[key] for key in ("n", "a", "b", "T", "x", "z"))
    clocks = range(a+1, b)
    warm_floor = ONE/(n*T)
    cold = trace(x, b, ZERO, arb(n).sqrt())
    warm = trace(y, b, warm_floor, arb(n).sqrt())
    floor = [ONE]+[warm_floor]*(n-1)
    cold_floor = [ONE]+[ZERO]*(n-1)
    true = ([warm[s][0] for s in clocks], [warm[s][1] for s in clocks])
    candidate = ([cold[s][0] for s in clocks], [cold[s][1] for s in clocks])
    gated = CONTACT["prices"](case, clocks)
    known_charge = sum((case["dot"](cold[s][0], gated[s]) for s in clocks), ZERO)
    _, U, _, _ = compare(case, true, candidate, floor, cold_floor,
                         f"p={case['p']} true cold candidate", lower_charge=known_charge)
    gap = add(x[a+1], y[a+1], -1)
    equal(U**2, arb(2)*len(clocks)*case["dot"](gap, gap)/(len(clocks)+1))
    return cold, warm, true, floor


def relaxed_endpoint_candidate(case, cold, warm, true, floor):
    n, a, b, x, y, dot, K = (case[k] for k in ("n", "a", "b", "x", "z", "dot", "K"))
    l = a+1
    clocks = range(l, b)
    receiver = set(case["S"])
    exterior = [i for i in range(1, n) if i not in receiver]
    history = total(true[1])
    w = split(case["v"], K)[1]
    bank, root = ENDPOINT["endpoint_probes"](case)
    moment_rows = [[ONE]*len(exterior), *[[row[i] for i in exterior] for row in bank+[root]]]
    old = [history[i] for i in exterior]
    weight = [w[i] for i in exterior]
    direction = [-step for step in ENDPOINT["direction"](moment_rows, old, weight)]
    lifted = dict(zip(exterior, direction, strict=True))
    shift = [lifted.get(i, ZERO) for i in range(n)]
    dy = add(y[b], y[l], -1)
    old_q, step_q = split(history, K)[1], split(shift, K)[1]
    curvature, center = dot(step_q, step_q), dot(old_q, step_q)
    slack = dot(dy, dy)-dot(old_q, old_q)
    t = (9*ONE/10)*slack/((center**2+curvature*slack).sqrt()+center)
    multiplier = [ONE+t*step/c for step, c in zip(shift, history, strict=True)]
    assert min(value.lower() for value in multiplier) > ZERO
    for row in moment_rows:
        equal(dot(row, direction), ZERO)
    updated_q = add(old_q, step_q, t)
    at_most(dot(updated_q, updated_q), dot(dy, dy))

    q = [floor[i].sqrt()*sum((cold[s][1][i].nonnegative_part().sqrt() for s in clocks), ZERO)
         for i in exterior]
    charged = CONTACT["prices"](case, clocks)
    contact, _ = losses(cold, warm, x, y, l, b, 0, (n-1)*floor[1], dot)
    marked = sum((cold[s][0][0]*warm[s][1][0]+cold[s][1][0]*warm[s][0][0]-2
                  for s in clocks), ZERO)
    paid = sum((dot(cold[s][0], charged[s]) for s in clocks), ZERO)
    used = sum((value**2/(history[i]*multiplier[i]) for value, i in zip(q, exterior, strict=True)), ZERO)
    at_most(used, contact-marked-paid)

    changed_c = [[u*m for u, m in zip(row, multiplier, strict=True)] for row in true[1]]
    changed_a = [[u/m for u, m in zip(row, multiplier, strict=True)] for row in true[0]]
    candidate = (changed_a, changed_c)
    signed, U, work, _ = compare(case, true, candidate, floor, floor, "p=2069 endpoint-compatible candidate")
    assert case["H"]+signed < ZERO
    equal(signed, t*dot(w, shift))
    probe_norm = dot(w, w).sqrt()
    at_most(abs(signed)/(arb(2).sqrt()*probe_norm), U)
    at_most(signed**2/(2*probe_norm**2), work)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    physical_check(setup(dict(p=389, T=6, eta="1/200")))
    case = setup(dict(p=2069, T=11, eta="1/200"))
    relaxed_endpoint_candidate(case, *physical_check(case))
