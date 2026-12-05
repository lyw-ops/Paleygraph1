"""Check the block contact and the shared occupation cap in intervals."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

from flint import arb, ctx


LOSS = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
DUAL = run_path("coordination/drafts/round-296-warm-bank-shared-occupation-dual-check.py")
ZERO, ONE = LOSS["ZERO"], LOSS["ONE"]
trace, losses, at_most, equal, average = (
    LOSS[key] for key in ("trace", "losses", "at_most", "equal", "average")
)
project = DUAL["project"]


def prices(case, indices):
    n, b, T, G, S = (case[key] for key in ("n", "b", "T", "G", "S"))
    x, y = case["x"], case["z"]
    root_T = arb(T).sqrt()
    forward = max(1, int((root_T/G**3).floor().unique_fmpz()))
    cutoff = b-int((root_T/G).floor().unique_fmpz())
    charges = {}
    for s in indices:
        row = [ZERO]*n
        if s < cutoff:
            for i in S:
                r = -x[b][i]
                depth = sum((abs(x[s+j][i]) for j in range(forward)), ZERO)/forward
                if abs(x[s][i]) < G**2*r/root_T and depth < r/G:
                    row[i] = y[s][i].nonnegative_part()
        charges[s] = row
    for i in S:
        equal(sum((row[i] for row in charges.values()), ZERO), case["beta"][i])
    return charges


def block_data(case):
    n, a, b, T, G = (case[key] for key in ("n", "a", "b", "T", "G"))
    x, y, dot = (case[key] for key in ("x", "z", "dot"))
    m = b-int((arb(a)/G).floor().unique_fmpz())
    cold, warm = trace(x, b, ZERO, arb(n).sqrt()), trace(y, b, ONE/(n*T), arb(n).sqrt())
    gap = arb(n-1)/(n*T)
    receiver = set(case["S"])
    indices = range(a+1, m)
    signed_prices = prices(case, indices)
    count = (len(indices)+3)//4
    blocks = [indices[len(indices)*j//count:len(indices)*(j+1)//count] for j in range(count)]
    minimum_width, maximum_width = min(map(len, blocks)), max(map(len, blocks))
    lag_cap = ZERO
    for j in range(1-maximum_width, maximum_width):
        left, right = max(a+1, a+1-j), min(m, m-j)
        contact, loss = losses(cold, warm, x, y, left, right, j, gap, dot)
        at_most(2*contact, loss)
        lag_cap += contact/minimum_width

    total_contact, price_contact, offsite_contact = ZERO, ZERO, ZERO
    constraints = []
    for block in blocks:
        depth = average([cold[s][0] for s in block])
        warm_positive = [[ZERO if i in receiver or i == 0 else value
                          for i, value in enumerate(warm[s][1])] for s in block]
        lower, upper, occupation = [], [], []
        for column in zip(*warm_positive, strict=True):
            lo = hi = column[0]
            for value in column[1:]:
                lo, hi = lo.min(value), hi.max(value)
            lower.append(len(block)*lo)
            upper.append(len(block)*hi)
            occupation.append(sum(column, ZERO))
        for lo, actual, hi in zip(lower, occupation, upper, strict=True):
            at_most(lo, actual)
            at_most(actual, hi)
        offsite_contact += dot(depth, occupation)
        price_contact += sum((dot(depth, signed_prices[s]) for s in block), ZERO)
        raw = [sum(column, ZERO) for column in zip(*(warm[s][1] for s in block), strict=True)]
        total_contact += dot(depth[1:], raw[1:])
        constraints.append((depth, lower, upper, occupation))

    at_most(offsite_contact+price_contact, total_contact)
    at_most(total_contact, lag_cap)
    print(f"p={case['p']}, blocks={len(blocks)},",
          "actual offsite contact", offsite_contact.str(12),
          "priced receiver contact", price_contact.str(12),
          "bulk contact cap", total_contact.str(12), "lag cap", lag_cap.str(12))
    return constraints, total_contact-price_contact


def box_support(weight, lower, upper, mass):
    remaining = float((mass-sum(lower, ZERO)).mid())
    for i in sorted(range(len(weight)), key=lambda j: float(weight[j].mid()), reverse=True):
        t = weight[i]
        remaining -= float((upper[i]-lower[i]).mid())
        if remaining <= 0:
            break
    return mass*t+sum((l*(w-t)+(u-l)*(w-t).nonnegative_part()
                       for l, u, w in zip(lower, upper, weight, strict=True)), ZERO)


def signed_check(fixture, constraints, available):
    n, m, tests = (fixture[k] for k in ("n", "m", "ts"))
    sign = fixture["f"]["s"]["symbol"]
    parity = [-sum((row[i % 2] for row in tests[m:]), ZERO) for i in range(n)]
    mask = [sign[k*n//9] == -1 and gcd(k, 9) == 1 for k in range(9)]
    auxiliary = project([ONE]+[ZERO]*8, mask)
    probe = [p+auxiliary[i % 9]*arb("0.01") for i, p in enumerate(parity)]
    actual = sum((DUAL["dot"](probe, row) for _, _, _, row in constraints), ZERO)
    threshold = arb("0.001")
    removed = sum((abs(w)*value for depth, _, _, row in constraints
                   for w, a, value in zip(probe, depth, row, strict=True) if a >= threshold), ZERO)
    at_most(removed, max(abs(w).upper() for w in probe)*available/threshold)

    def trial_caps(test, budget, signed_work):
        caps = []
        for rho in [ZERO, *[arb(2)**k for k in range(-14, 3)]]:
            value = rho*budget
            for depth, lower, upper, row in constraints:
                reduced = [w-rho*b for w, b in zip(test, depth, strict=True)]
                value += box_support(reduced, lower, upper, sum(row, ZERO))
            caps.append(value)
            at_most(signed_work, value)
        return caps[0], min(caps, key=lambda value: float(value.mid()))

    independent, best = trial_caps(probe, available, actual)
    print("p=181 enlarged parity and auxiliary order-nine probe",
          "warm offsite work", actual.str(12), "box-only upper", independent.str(12),
          "contact-aware upper", best.str(12))
    observed_contact = sum((DUAL["dot"](depth, row) for depth, _, _, row in constraints), ZERO)
    for order, test, work in (("original", probe, actual),
                              ("opposite", [-value for value in probe], -actual)):
        independent, best = trial_caps(test, observed_contact, work)
        print(f"block-mask contact, {order} sign", "box-only upper", independent.str(12),
              "contact-aware upper", best.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    case = fixture["f"]["s"]
    data, cap = block_data(case)
    signed_check(fixture, data, cap)
    block_data(setup(dict(p=2069, T=11, eta="1/200")))
