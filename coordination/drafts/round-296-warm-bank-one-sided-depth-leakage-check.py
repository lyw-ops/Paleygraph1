"""Replay both sampled-moment certificates on genuine quotient symbols."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

from flint import arb, ctx


def certificate(row, frequencies, j, r, sampled_square):
    q = len(row)
    rho = arb(len(frequencies))/q
    total = sum(row, arb(0))
    first = sum((l*value for l, value in enumerate(row)), arb(0))
    second = sum(((l*value)**2 for l, value in enumerate(row)), arb(0)).sqrt()
    err_first = arb.pi()*first/(arb(3).sqrt()*q)
    err_second = arb.pi()*second/((2*rho).sqrt()*q)
    base = row[j]*(r**j if j else 1)/total
    target = total*(base.log()*(1+r)/((1-r)*rho)).exp()
    bounds = [rho.sqrt()*(target-error).nonnegative_part() for error in (err_first, err_second)]
    sampled = sampled_square.sqrt()
    assert all((sampled-bound).lower() >= 0 for bound in bounds)
    return sampled, bounds


def large_symbol(shared):
    roots, signs, transform, equal, group = (shared[k] for k in ("roots", "signs", "transform", "equal", "group_atoms"))
    p, primitive, q, d = 65537, 3, 512, 2
    e = d*q
    assert pow(primitive, (p-1)//2, p) == p-1
    positive = [k for k, sign in enumerate(signs(p, primitive, q)) if sign == 1]
    assert len(positive) == 259
    unit = roots(q)
    row = [arb(13)/25]+[arb(12)/(25*(q-1))]*(q-1)
    nonzero_value = row[0]-row[1]
    for k in positive[::37]:
        equal(abs(transform(dict(enumerate(row)), unit, k))-nonzero_value, 0)
    sampled_square = nonzero_value**2*len(positive)/q
    sampled, (first, second) = certificate(row, positive, 0, arb(0), sampled_square)
    assert first == 0 and second.lower() > 0
    print("p=65537 full-support quotient, sampled norm", sampled.str(12),
          "first-moment bound", first.str(12), "second-moment bound", second.str(12))

    orientation, start = 17, 19
    scale = [arb(1)/10, arb(9)/10]+[arb(0)]*(q-2)
    permuted_frequencies = [orientation*k % q for k in positive]
    oriented_poly = {0: scale[0], 1: scale[1]}
    fine = {start: scale[0]/2, start+q: scale[0]/2,
            start+orientation: scale[1]/2, start+orientation+q: scale[1]/2}
    folded = group(fine, q)
    fine_unit = roots(e)
    for k in positive:
        sample = transform(oriented_poly, unit, orientation*k)
        phase = unit[(start*k) % q]
        equal(abs(phase*sample-transform(folded, unit, k)), 0)
        equal(abs(phase*sample-transform(fine, fine_unit, d*k)), 0)
    sampled_square = sum((abs(transform(oriented_poly, unit, k))**2
                          for k in permuted_frequencies), arb(0))/q
    sampled, (first, second) = certificate(scale, permuted_frequencies, 1, arb(1)/2, sampled_square)
    assert min(first, second).lower() > 0
    print("p=65537 interior atom and permuted sampling, norm", sampled.str(12),
          "first-moment bound", first.str(12), "second-moment bound", second.str(12))


def physical_endpoints(shared):
    roots, transform, equal, group = (shared[k] for k in ("roots", "transform", "equal", "group_atoms"))
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, y = (fixture[key] for key in ("n", "a", "m", "y"))
    e, q, d = 18, 9, 2
    positive = [k for k in range(q) if fixture["f"]["s"]["symbol"][d*k*n//e] == 1]
    fine_unit, coarse_unit = roots(e), roots(q)
    for s in (a-1, m-1):
        fine = {c: (-sum(y[s][c::e], arb(0))).nonnegative_part()/arb(n//e).sqrt()
                for c in range(e)}
        folded = group(fine, q)
        sample_fine = sum((abs(transform(fine, fine_unit, d*k))**2 for k in positive), arb(0))/e
        anchor = max(folded, key=folded.get)
        bounds = []
        for orientation in range(1, q):
            if gcd(orientation, q) != 1:
                continue
            row = [folded[(anchor+orientation*i) % q] for i in range(q)]
            permuted = [orientation*k % q for k in positive]
            sample = sum((abs(transform(dict(enumerate(row)), coarse_unit, k))**2
                          for k in permuted), arb(0))/q
            equal(sample, d*sample_fine)
            _, values = certificate(row, permuted, 0, arb(0), sample)
            bounds.extend(values)
        print(f"p=181 warm clock {s}, strongest bound among generator orders", max(bounds).str(12))


def cyclic_control(shared):
    roots, transform, equal = (shared[k] for k in ("roots", "transform", "equal"))
    q, width = 257, 64
    unit = roots(q)
    row = [abs(sum((unit[b*l % q] for b in range(width)), 0))**2/(q*width) for l in range(q)]
    equal(sum(row, arb(0)), 1)
    equal(row[0], arb(width)/q)
    values = dict(enumerate(row))
    for k in range(q):
        target = arb(max(width-min(k, q-k), 0))/width
        equal(abs(transform(values, unit, k)-target), 0)
    moment = sum(((l*value)**2 for l, value in values.items()), arb(0)).sqrt()/q
    assert moment.lower() > arb("0.19")
    print("cyclic control, exact zero frequencies", q-2*width+1,
          "one-sided normalized second moment", moment.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    shared = run_path("coordination/drafts/round-296-warm-bank-few-class-positive-leakage-check.py")
    large_symbol(shared)
    physical_endpoints(shared)
    cyclic_control(shared)
