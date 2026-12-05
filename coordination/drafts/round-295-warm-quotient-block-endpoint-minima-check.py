"""Replay guarded endpoint masses and their signed time moments on p=181."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from runpy import run_path

from flint import arb, ctx


def scalar_checks():
    switches = 0
    for p0, p1, n0, n1 in product(range(5), repeat=4):
        left, right = p0-n0, p1-n1
        if left*right >= 0:
            continue
        switches += 1
        crossing = Fraction(-left, right-left)
        first, last = (p0, p1) if left < 0 else (n0, n1)
        slope = abs(right-left)
        for u in map(lambda j: Fraction(j, 12), range(13)):
            p, n = (1-u)*p0+u*p1, (1-u)*n0+u*n1
            assert min(p, n) == (1-u)*first+u*last-slope*max(0, u-crossing)
    assert switches == 200
    print("exact crossing profiles", switches)


def physical():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    prior = run_path("coordination/drafts/round-295-warm-quotient-mean-damping-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "m", "class_size", "y", "z", "marked", "floor", "eigenvalue", "injections",
             "masses", "support", "early", "t0", "slopes", "signed_readout", "check")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], names)
    n, m, class_size, y, z, mark, floor, eigenvalue, tests, masses, support, a0, t0, slopes, readout, check = (
        fixture[name] for name in names
    )
    assert (n, m, class_size, eigenvalue) == (90, 18, 45, -1)
    blocks = ((2, 2), (3, 5), (6, 8), (9, 11), (12, 14), (15, 17))
    tau = arb("0.015")
    rows, endpoints = {}, {}
    curvature_budget = zero
    for left, right in blocks:
        for c in (0, 1):
            signs = []
            for sign in (1, -1):
                sites = [i for i in range(c, n, 2) if not (sign == 1 and left > a0 and i in support)
                         and all(sign*y[t][i] > 0 for t in range(left-2, right+3))]
                signs.append(sites)
            true_endpoints, cut_endpoints = [], []
            for (sign, sites) in zip((1, -1), signs, strict=True):
                true_endpoints.append(tuple(sum((sign*y[t][i] for i in sites), zero) for t in (left, right)))
                cut_endpoints.append(tuple(sum((sign*y[t][i] for i in sites if abs(y[t][i]).lower() > tau), zero)
                                           for t in (left, right)))
                assert all(abs(y[t][i]).lower() > tau or abs(y[t][i]).upper() < tau
                           for t in (left, right) for i in sites)
            endpoints[left, right, c] = cut_endpoints
            for s in range(left, right+1):
                u = arb(s-left)/max(1, right-left)
                full_p = sum((y[s][i].max(zero) for i in range(c, n, 2) if not (s > a0 and i in support)), zero)
                full_n = sum(((-y[s][i]).max(zero) for i in range(c, n, 2)), zero)
                hinge = full_p.min(full_n)
                guard = sum((y[s][i] for i in signs[0]), zero).min(sum((-y[s][i] for i in signs[1]), zero))
                raw = [(one-u)*x+u*zeta for x, zeta in true_endpoints]
                cut = [(one-u)*x+u*zeta for x, zeta in cut_endpoints]
                untrimmed, trimmed = raw[0].min(raw[1]), cut[0].min(cut[1])
                physical_error = zero
                if left < s < right:
                    physical_error = sum((abs(y[s][i]-(one-u)*y[left][i]-u*y[right][i])
                                          for i in range(c, n, 2)), zero)
                assert (physical_error-abs(guard-untrimmed)).lower() > -tol
                assert (class_size*tau+trimmed-untrimmed).lower() > -tol
                assert (untrimmed-trimmed).lower() > -tol
                rows[s, c] = hinge, untrimmed, trimmed
                curvature_budget += physical_error**2
    assert curvature_budget.lower() > 0

    window, direct, priced, prefix = (zero,)*4
    response = tests[m]
    adjoint = {}
    for s in reversed(range(m)):
        change = []
        for c in (0, 1):
            if s < 2:
                change.append(zero)
                continue
            hinge, untrimmed, trimmed = rows[s, c]
            raw_debit = hinge-trimmed if s >= 6 else untrimmed-trimmed
            change.append(raw_debit/class_size)
        shift = 2*abs(change[0]).max(abs(change[1]))
        pair = []
        for c in (0, 1):
            target = t0[s][c]+2*change[c]-shift
            mean = z[s][c]
            d = mean*target/(mean**2).max(target**2) if s >= 2 else slopes[s][c]
            pair.append(d)
            residual = target-d*mean
            check(residual**2-(one-d**2)*(target**2-mean**2).max(zero))
            assert ((2*floor.sqrt()+2*shift)**2-(target**2-mean**2).max(zero)).lower() > -tol
            q = eigenvalue*(1-2*c)*response/n
            adjoint[s, c] = q
            priced += q*(class_size*residual+(mark[s] if c == 0 else zero))/2
            if s < 2:
                prefix += q*masses[s][0][c]
            else:
                hinge, untrimmed, trimmed = rows[s, c]
                window += q*trimmed
                direct += q*(masses[s][0][c]-hinge)
                if s < 6:
                    direct += q*(hinge-untrimmed)
        response = tests[s]+(one+eigenvalue*sum(pair, zero)/2)*response/2
    check(readout-window-direct-priced-prefix)

    moments = zero
    for left, right in blocks:
        u = [arb(s-left)/max(1, right-left) for s in range(left, right+1)]
        for c in (0, 1):
            (p0, p1), (n0, n1) = endpoints[left, right, c]
            q = [adjoint[s, c] for s in range(left, right+1)]
            m0 = sum(q, zero)
            m1 = sum((a*b for a, b in zip(q, u, strict=True)), zero)
            hinge = sum((coeff*((p0-n0)*(one-x)+(p1-n1)*x).max(zero)
                         for coeff, x in zip(q, u, strict=True)), zero)
            moments += p0*m0+(p1-p0)*m1-hinge
    check(moments-window)
    print("physical time blocks", len(blocks), "endpoint-moment work", moments.str(15),
          "unchanged gathered warm readout", readout.str(15))


if __name__ == "__main__":
    scalar_checks()
    physical()
