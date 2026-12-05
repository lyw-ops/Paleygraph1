"""Replay the two contact orientations and signed reciprocal certificates."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

from flint import arb, ctx


BLOCK = run_path("coordination/drafts/round-296-warm-bank-block-contact-budget-check.py")
ZERO, ONE = BLOCK["ZERO"], BLOCK["ONE"]
trace, losses, at_most, equal, prices, project = (
    BLOCK[key] for key in ("trace", "losses", "at_most", "equal", "prices", "project")
)


def build_constraints(case):
    n, a, b, T, G = (case[key] for key in ("n", "a", "b", "T", "G"))
    x, y, dot = (case[key] for key in ("x", "z", "dot"))
    m = b-int((arb(a)/G).floor().unique_fmpz())
    indices = range(a+1, m)
    receiver = set(case["S"])
    floor = ONE/(n*T)
    warm, cold = trace(y, b, floor, arb(n).sqrt()), trace(x, b, ZERO, arb(n).sqrt())
    charges = prices(case, indices)
    budget = tight_budget = ZERO
    alpha, gamma, actual = {}, {}, {}
    for j in (-1, 0, 1):
        contact, _ = losses(cold, warm, x, y, indices.start, indices.stop, j, floor*(n-1), dot)
        direct = mark = paid = receiver_contact = ZERO
        for s in indices:
            a_cold, c_cold, _ = cold[s+j]
            a_warm, c_warm, _ = warm[s]
            mark += a_cold[0]*c_warm[0]+c_cold[0]*a_warm[0]-2
            for i in range(1, n):
                equal(a_warm[i]*c_warm[i], floor)
                if i in receiver:
                    paid += a_cold[i]*charges[s][i]
                    receiver_contact += a_cold[i]*c_warm[i]+c_cold[i]*a_warm[i]
                    continue
                actual[s, i] = c_warm[i]
                alpha[s, i] = alpha.get((s, i), ZERO)+a_cold[i]
                gamma[s, i] = gamma.get((s, i), ZERO)+c_cold[i]
                direct += a_cold[i]*c_warm[i]+floor*c_cold[i]/c_warm[i]
        cap = contact-mark-paid
        at_most(direct, cap)
        equal(direct, contact-mark-receiver_contact)
        budget += cap
        tight_budget += contact-mark-receiver_contact
        print(f"p={case['p']} lag={j}", "offsite two-way use", direct.str(12),
              "priced contact", paid.str(12), "available", cap.str(12))
    return floor, budget, tight_budget, alpha, gamma, actual


def signed_certificate(fixture, data):
    floor, budget, tight_budget, alpha, gamma, actual = data
    n, m, tests = (fixture[k] for k in ("n", "m", "ts"))
    signs = fixture["f"]["s"]["symbol"]
    parity = [-sum((row[i % 2] for row in tests[m:]), ZERO) for i in range(n)]
    mask = [signs[k*n//9] == -1 and gcd(k, 9) == 1 for k in range(9)]
    auxiliary = project([ONE]+[ZERO]*8, mask)
    probe = [p+auxiliary[i % 9]*arb("0.01") for i, p in enumerate(parity)]
    score = sum((probe[i]*c for (_, i), c in actual.items()), ZERO)
    negative = sum(((-probe[i]).nonnegative_part()*c for (_, i), c in actual.items()), ZERO)
    mandatory = floor/budget*sum(
        (((-probe[i]).nonnegative_part()*gamma[s, i]).nonnegative_part().sqrt()
         for s, i in actual), ZERO
    )**2
    assert mandatory.lower() > ZERO
    at_most(mandatory, negative)

    first = min(s for s, _ in actual)
    boxes = {}
    for (s, i), c in actual.items():
        left = first+2*((s-first)//2)
        partner = actual.get((2*left+1-s, i), c)
        boxes[s, i] = c.min(partner), c.max(partner)

    def evaluate(weight, use_reciprocal, contact_cap=budget):
        cap = weight*contact_cap
        for s, i in actual:
            a = probe[i]-weight*alpha[s, i]
            b = weight*floor*gamma[s, i] if use_reciprocal else ZERO
            lo, hi = boxes[s, i]
            if a >= ZERO:
                chosen = hi
            else:
                assert a < ZERO
                chosen = (b/(-a)).nonnegative_part().sqrt().max(lo).min(hi)
            cap += a*chosen-b/chosen
        at_most(score, cap)
        return cap

    trials = [ZERO, *[arb(2)**j for j in range(-15, 1)]]
    linear = [evaluate(weight, False) for weight in trials]
    reciprocal = [evaluate(weight, True) for weight in trials]
    for enhanced, old in zip(reciprocal, linear, strict=True):
        at_most(enhanced, old)
    best_linear = min(linear, key=lambda value: float(value.mid()))
    best_reciprocal = min(reciprocal, key=lambda value: float(value.mid()))
    print("signed warm offsite score", score.str(12), "actual negative work", negative.str(12),
          "mandatory negative work", mandatory.str(12))
    print("box-only bound", linear[0].str(12), "one-sided trial upper", best_linear.str(12),
          "reciprocal trial upper", best_reciprocal.str(12))
    compare_weight = ONE/128
    print("at multiplier 1/128 one-sided and reciprocal",
          evaluate(compare_weight, False).str(12), evaluate(compare_weight, True).str(12))
    tight = [evaluate(weight, True, tight_budget) for weight in trials]
    print("reciprocal upper with full observed receiver contact",
          min(tight, key=lambda value: float(value.mid())).str(12))

    reference = minimum = squared_error = variance_cap = ZERO
    linear_lower = sum((alpha[key]*boxes[key][0] for key in actual), ZERO)
    for s in sorted({s for s, _ in actual}):
        sites = [i for t, i in actual if t == s]
        roots = [(gamma[s, i].nonnegative_part()).sqrt() for i in sites]
        root_mass = sum(roots, ZERO)
        assert root_mass.lower() > ZERO
        mass = sum((actual[s, i] for i in sites), ZERO)
        base = floor*root_mass**2/mass
        p = [root/root_mass for root in roots]
        r = [actual[s, i]/mass for i in sites]
        square = base*sum(((u-v)**2/v for u, v in zip(p, r, strict=True)), ZERO)
        measured = sum((floor*gamma[s, i]/actual[s, i] for i in sites), ZERO)
        equal(base+square, measured)
        test_mean = sum((probe[i]*weight for i, weight in zip(sites, p, strict=True)), ZERO)
        reference += mass*test_mean
        minimum += base
        squared_error += square
        variance_cap += mass/base*sum((boxes[s, i][1]*(probe[i]-test_mean)**2 for i in sites), ZERO)
    surplus = budget-linear_lower-minimum
    at_most(squared_error, surplus)
    at_most(abs(score-reference), (surplus*variance_cap).sqrt())
    print("square-root occupation reference work", reference.str(12),
          "reciprocal surplus allowance", surplus.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    with redirect_stdout(StringIO()):
        saved = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    signed_certificate(saved, build_constraints(saved["f"]["s"]))
    build_constraints(setup(dict(p=2069, T=11, eta="1/200")))
