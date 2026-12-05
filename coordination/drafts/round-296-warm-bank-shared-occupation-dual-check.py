"""Check quotient cone capacities and the common occupation on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

import numpy as np
from flint import acb, arb, ctx
from scipy.optimize import linprog


ZERO, ONE, TOLERANCE = arb(0), arb(1), arb("1e-48")


def dot(a, b):
    return sum((u*v for u, v in zip(a, b, strict=True)), ZERO)


def norm(row):
    return dot(row, row).sqrt()


def sub(a, b):
    return [u-v for u, v in zip(a, b, strict=True)]


def equal(a, b):
    difference = a-b
    assert difference.contains(0) and abs(difference).upper() < TOLERANCE, difference


def project(row, mask):
    spectrum = [value if keep else acb(0) for value, keep in zip(acb.dft(row), mask, strict=True)]
    result = acb.dft(spectrum, inverse=True)
    assert all(value.imag.contains(0) for value in result)
    return [value.real for value in result]


def probability_peaks(signs):
    q = len(signs)
    identity = [[ONE if i == j else ZERO for i in range(q)] for j in range(q)]
    peaks = []
    for sign in (1, -1):
        forbidden = [entry == -sign for entry in signs]
        columns = [project(row, forbidden) for row in identity]
        matrix = np.vstack([np.ones(q), np.array([[float(value.mid()) for value in col]
                                                for col in columns]).T])
        score = np.zeros(q)
        score[0] = -1
        fit = linprog(score, A_eq=matrix, b_eq=np.r_[1, np.zeros(q)], method="highs")
        assert fit.success, fit.message
        allowed = [entry == sign for entry in signs]
        centered = project([arb(float(value)) for value in fit.x], allowed)
        negative = max((-value).upper() for value in centered)
        alpha = ONE.min((ONE/q/(negative+TOLERANCE)).lower()) if negative > ZERO else ONE
        probability = [ONE/q+alpha*value for value in centered]
        assert all(value.lower() >= ZERO for value in probability)
        equal(sum(probability, ZERO), ONE)
        for defect in project(probability, forbidden):
            equal(defect, ZERO)
        peaks.append(probability)
    plus, minus = peaks
    equal(dot(plus, minus), ONE/q)
    assert (ONE/q-plus[0]*minus[0]).upper() < arb("1e-8")
    return plus[0], minus[0]


def endpoint_data(fixture, q, probe):
    n, a, m, y = (fixture[k] for k in ("n", "a", "m", "y"))
    root_size = arb(n//q).sqrt()
    sign = [fixture["f"]["s"]["symbol"][k*n//q] for k in range(q)]
    exact_negative = [value == -1 and gcd(k, q) == 1 for k, value in enumerate(sign)]

    def fold(row):
        return [sum(row[c::q], ZERO)/root_size for c in range(q)]

    def negative(row, floor):
        return [((value**2+4*(ONE if i == 0 else floor)).sqrt()-value)/2
                for i, value in enumerate(row)]

    warm = [fold(negative(y[s], ONE/(5*n))) for s in (a-1, m-1)]
    cold = [fold(negative(fixture["f"]["x"][s], ZERO)) for s in (a-1, m-1)]
    full = sub(warm[1], warm[0])
    lifted_probe = [probe[i % q]/root_size for i in range(n)]
    for value, projected in zip(probe, project(probe, exact_negative), strict=True):
        equal(value, projected)
    signed_work = dot(probe, full)
    independent_bound = sum(warm[1], ZERO)*max(probe)+sum(warm[0], ZERO)*max(-v for v in probe)
    return fold, exact_negative, lifted_probe, full, sub(cold[1], cold[0]), signed_work, independent_bound


def shared_occupation():
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, tests = (fixture[k] for k in ("n", "a", "m", "ts"))
    x = fixture["f"]["x"]
    receiver = set(fixture["f"]["s"]["S"])
    sign = fixture["f"]["s"]["symbol"]

    main_probe = [-arb(n//2).sqrt()*sum((row[c] for row in tests[m:]), ZERO) for c in range(2)]
    extra_mask = [sign[k*n//9] == -1 and gcd(k, 9) == 1 for k in range(9)]
    extra = project([ONE]+[ZERO]*8, extra_mask)
    extra = [value*(norm(main_probe)/norm(extra)) for value in extra]
    endpoint = [endpoint_data(fixture, q, probe) for q, probe in ((2, main_probe), (9, extra))]

    mark = [((row[0]**2+4).sqrt()+row[0])/2 for row in x]
    cold_positive = [[root, *[x.nonnegative_part() for x in row[1:]]]
                     for root, row in zip(mark, x, strict=True)]
    physical = [[ZERO if i in receiver or i == 0 else value for i, value in enumerate(row)]
                for row in cold_positive[a+1:m]]
    for row in cold_positive[a+1:m]:
        for i in receiver:
            equal(row[i], ZERO)
    actual = [sum(column, ZERO) for column in zip(*physical, strict=True)]
    old = [sum(column, ZERO) for column in zip(*cold_positive[a:m], strict=True)]

    blocks = [physical[s:s+2] for s in range(0, len(physical), 2)]
    lower, upper = [ZERO]*n, [ZERO]*n
    for block in blocks:
        for i, values in enumerate(zip(*block, strict=True)):
            lo, hi = values[0], values[0]
            for value in values[1:]:
                lo, hi = lo.min(value), hi.max(value)
            lower[i] += len(block)*lo
            upper[i] += len(block)*hi
    assert all((u-x).upper() < TOLERANCE and (x-v).upper() < TOLERANCE
               for u, x, v in zip(lower, actual, upper, strict=True))
    actual_mass = sum(actual, ZERO)

    def support(test):
        remaining = float((actual_mass-sum(lower, ZERO)).mid())
        for i in sorted(range(n), key=lambda i: float(test[i].mid()), reverse=True):
            threshold = test[i]
            remaining -= float((upper[i]-lower[i]).mid())
            if remaining <= 0:
                break
        return (actual_mass*threshold
                +sum((lo*(g-threshold)+(hi-lo)*(g-threshold).nonnegative_part()
                      for lo, hi, g in zip(lower, upper, test, strict=True)), ZERO))

    mismatch = ZERO
    for fold, mask, _, warm_delta, cold_delta, _, _ in endpoint:
        for delta, raw in zip(project(cold_delta, mask), project(fold(old), mask), strict=True):
            equal(delta, raw)
        error = project(sub(warm_delta, fold(actual)), mask)
        mismatch += dot(error, error)
    mismatch = mismatch.sqrt()

    lifted = [record[2] for record in endpoint]
    common = [sum(column, ZERO) for column in zip(*lifted, strict=True)]
    equal(dot(common, common), sum((dot(row, row) for row in lifted), ZERO))
    original = sum((record[5] for record in endpoint), ZERO)
    cold_work = dot(common, actual)
    assert (abs(original-cold_work)-mismatch*norm(common)).upper() < TOLERANCE
    separate = sum((support(row) for row in lifted), ZERO)
    coupled = support(common)
    assert (coupled-separate).upper() < TOLERANCE
    coupled_bound = coupled+mismatch*norm(common)
    assert (original-coupled_bound).upper() < TOLERANCE
    print("enlarged parity probe with an auxiliary order-nine probe")
    print("signed endpoint score", original.str(12), "off-receiver cold flux", cold_work.str(12))
    print("separate and shared occupation supports", separate.str(12), coupled.str(12))
    print("coupled bound with observed mismatch", coupled_bound.str(12),
          "independent simplex endpoint bound", sum((r[6] for r in endpoint), ZERO).str(12))

    for q in (9, 18):
        plus, minus = probability_peaks([sign[k*n//q] for k in range(q)])
        print(f"p=181 q={q}", "positive and negative peaks", plus.str(12), minus.str(12))
    p, q, root = 641, 16, 391
    assert pow(root, q, p) == 1 and pow(root, q//2, p) != 1
    symbol = [pow((1-pow(root, k, p)) % p, (p-1)//2, p) for k in range(q)]
    plus, minus = probability_peaks([-1 if value == p-1 else value for value in symbol])
    print(f"p={p} q={q} genuine zero band", "positive and negative peaks", plus.str(12), minus.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    shared_occupation()
