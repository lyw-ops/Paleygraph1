"""Replay priced exterior perturbations with true Paley endpoint moments."""

from math import gcd, isqrt
from runpy import run_path

from flint import arb, arb_mat, ctx


PRICED = run_path("coordination/drafts/round-296-priced-exterior-reciprocal-support-check.py")
CONTACT = PRICED["CONTACT"]
EXTENSION = PRICED["EXTENSION"]
ZERO, ONE = PRICED["ZERO"], PRICED["ONE"]
equal, at_most, trace, losses = (
    PRICED[key] for key in ("equal", "at_most", "trace", "losses")
)
sector = PRICED["sector"]
column, entries = EXTENSION["column"], EXTENSION["SLOW"]["entries"]


def endpoint_probes(case):
    n, T, symbol, K = (case[key] for key in ("n", "T", "symbol", "K"))
    rows = []
    for k in range(1, n//2+1):
        if symbol[k] == -1 and n//gcd(k, n) <= max(2, isqrt(T)):
            rows.append([(2*arb.pi()*((k*i) % n)/n).cos() for i in range(n)])
    return rows, sector([ONE]+[ZERO]*(n-1), -1, K)


def direction(rows, occupation, weight):
    moments = arb_mat(rows)
    weighted_rows = arb_mat([[u*c for u, c in zip(row, occupation, strict=True)]
                             for row in rows])
    coeff = (weighted_rows*moments.transpose()).solve(weighted_rows*column(weight))
    remainder = entries(column(weight)-moments.transpose()*coeff)
    return [c*u for c, u in zip(occupation, remainder, strict=True)]


def replay(case):
    n, T, a, b, x, y, dot, K = (case[k] for k in ("n", "T", "a", "b", "x", "z", "dot", "K"))
    v = case["v"]
    sites = set(case["S"])
    exterior = [i for i in range(1, n) if i not in sites]
    l = a+1
    clocks = range(l, b)
    floor = ONE/(n*T)
    cold = trace(x, b, ZERO, arb(n).sqrt())
    warm = trace(y, b, floor, arb(n).sqrt())
    charged = CONTACT["prices"](case, clocks)
    contact, _ = losses(cold, warm, x, y, l, b, 0, (n-1)*floor, dot)
    mark = sum((cold[s][0][0]*warm[s][1][0]+cold[s][1][0]*warm[s][0][0]-2
                for s in clocks), ZERO)
    paid = sum((dot(cold[s][0], charged[s]) for s in clocks), ZERO)
    budget = contact-mark-paid
    history = [sum((warm[s][1][i] for s in clocks), ZERO) for i in range(n)]
    old = [history[i] for i in exterior]
    exterior_index = {i: j for j, i in enumerate(exterior)}
    assert all((-i) % n in exterior_index for i in exterior)
    for i in exterior:
        equal(history[i], history[(-i) % n])
    q = [floor.sqrt()*sum((cold[s][1][i].nonnegative_part().sqrt() for s in clocks), ZERO)
         for i in exterior]
    observed_contact = sum((k*k/c for k, c in zip(q, old, strict=True)), ZERO)
    slack = ONE-observed_contact/budget
    assert slack.lower() > ZERO

    weight = sector(v, -1, K)
    score = [weight[i] for i in exterior]
    dy = [upper-lower for upper, lower in zip(y[b], y[l], strict=True)]
    endpoint = sector(history, -1, K)
    for first, second in zip(endpoint, sector(dy, -1, K), strict=True):
        equal(first, -second)
    max_endpoint_square = dot(dy, dy)
    base_endpoint_square = dot(endpoint, endpoint)
    plus_slack = max_endpoint_square-base_endpoint_square
    assert plus_slack.lower() > ZERO

    def evaluate_trial(rows, delta, norm_slack, exact_norm=False):
        for row in rows:
            equal(dot(delta, row), ZERO)
        lifted = [ZERO]*n
        for i, r in zip(exterior, delta, strict=True):
            equal(r, delta[exterior_index[(-i) % n]])
            lifted[i] = r
        moving = sector(lifted, -1, K)
        curvature = dot(moving, moving)
        assert curvature.lower() > ZERO
        center = dot(endpoint, moving)
        endpoint_step = ((center**2+curvature*norm_slack).sqrt()-center)/curvature
        relative = [r/c for r, c in zip(delta, old, strict=True)]
        dminus = max((-val).nonnegative_part().upper() for val in relative)
        safe_contact_step = slack/dminus
        if exact_norm:
            assert endpoint_step < safe_contact_step
            t = endpoint_step
        else:
            t = (9*ONE/10)*safe_contact_step.min(endpoint_step)
        assert t.lower() > ZERO
        candidate = [c*(ONE+t*u) for c, u in zip(old, relative, strict=True)]
        assert min(c.lower() for c in candidate) > ZERO
        for row in rows:
            equal(dot(candidate, row), dot(old, row))
        actual_contact = sum((k*k/c for k, c in zip(q, candidate, strict=True)), ZERO)
        at_most(actual_contact, observed_contact/(ONE-t*dminus))
        at_most(actual_contact, budget)
        field = [x+t*z for x, z in zip(endpoint, moving, strict=True)]
        if exact_norm:
            equal(dot(field, field), base_endpoint_square+norm_slack)
        else:
            at_most(dot(field, field), base_endpoint_square+norm_slack)
        shift = dot(candidate, score)-dot(old, score)
        equal(shift, t*dot(score, delta))
        return shift, safe_contact_step, endpoint_step

    bank, root = endpoint_probes(case)
    for name, full_moments in (("bank", bank), ("bank and mark", bank+[root])):
        assert bank
        for test in full_moments:
            equal(dot(test, history), -dot(test, dy))
        rows = [[ONE]*len(exterior), *[[row[i] for i in exterior] for row in full_moments]]
        delta = direction(rows, old, score)
        gain = dot(score, delta)
        equal(gain, sum((r*r/c for r, c in zip(delta, old, strict=True)), ZERO))
        assert gain.lower() > ZERO
        values = [evaluate_trial(rows, [sign*r for r in delta], plus_slack) for sign in (1, -1)]
        print(f"p={case['p']} {name}, negative frequency count on even rows={len(bank)}",
              "available contact fraction", slack.str(9), "physical hinge", case["H"].str(9),
              "feasible signed increases/decreases", values[0][0].str(12), values[1][0].str(12),
              "steps limited by contact and endpoint", values[0][1].str(8), values[0][2].str(8))
        if name == "bank and mark":
            if case["p"] == 2069:
                assert case["H"]+values[0][0] > ZERO > case["H"]+values[1][0]
            endpoint_exterior = [endpoint[i] for i in exterior]
            inward = direction(rows, old, endpoint_exterior)
            inward_energy = dot(endpoint_exterior, inward)
            shared = dot(score, inward)
            equal(shared, dot(endpoint_exterior, delta))
            assert inward_energy.lower() > ZERO
            tangent = [r-shared*z/inward_energy for r, z in zip(delta, inward, strict=True)]
            equal(dot(endpoint_exterior, tangent), ZERO)
            tangent_gain = dot(score, tangent)
            assert tangent_gain.lower() > ZERO
            gamma = tangent_gain/(2*(abs(shared)+tangent_gain))
            tight_shifts = []
            for sign in (1, -1):
                modified = [sign*r-gamma*z for r, z in zip(tangent, inward, strict=True)]
                shift, _, _ = evaluate_trial(rows, modified, ZERO, exact_norm=True)
                assert sign*shift > ZERO
                tight_shifts.append(shift.str(12))
            print(f"p={case['p']} exact measured negative norm equality",
                  "feasible signed increases/decreases", *tight_shifts)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    replay(setup(dict(p=389, T=6, eta="1/200")))
    replay(setup(dict(p=2069, T=11, eta="1/200")))
