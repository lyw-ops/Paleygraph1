"""Replay the heavy source classes and the cross-sector products on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    with redirect_stdout(StringIO()):
        data = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, y, floor, tests, check = (data[key] for key in ("n", "a", "m", "y", "floor", "ct", "zero"))
    kernel, symbol = (data["f"]["s"][key] for key in ("K", "symbol"))
    assert (n, a, m) == (90, 2, 18)
    root_n = arb(n).sqrt()

    def dot(u, v):
        return sum((x*y for x, y in zip(u, v, strict=True)), zero)

    def norm(u):
        return dot(u, u).sqrt()

    def sector(row, sign):
        mean = sum(row, zero)/n
        return [(value-mean+sign*transport)/2 for value, transport in zip(row, kernel(row), strict=True)]

    def average(rows, times):
        return [sum((rows[t][i] for t in times), zero)/len(times) for i in range(n)]

    def class_sums(row, e):
        return [sum(row[c::e], zero) for c in range(e)]

    def lift(sums):
        return [len(sums)*sums[i % len(sums)]/n for i in range(n)]

    activated = [[(value**2+4*(one if i == 0 else floor)).sqrt() for i, value in enumerate(row)] for row in y]
    A = [[(p-v)/2 for p, v in zip(phi, row, strict=True)] for phi, row in zip(activated, y, strict=True)]
    C = [[(p+v)/2 for p, v in zip(phi, row, strict=True)] for phi, row in zip(activated, y, strict=True)]
    intervals = ((0, 1), (16, 17), tuple(range(2, 20)))
    means = [average(C, times) for times in intervals]
    for times, field in zip(intervals, means, strict=True):
        drift = [(b-e)/len(times) for b, e in zip(y[times[-1]+1], y[times[0]], strict=True)]
        for lhs, rhs in zip(sector(field, -1), sector(drift, -1), strict=True):
            check(lhs+rhs)

    rho = arb("0.20")
    union = set()
    signed = []
    for index, (r, span) in enumerate(((1, 0), (17, 2))):
        times = intervals[index]
        F = average(A, times)
        drift = [(b-e)/len(times) for b, e in zip(y[times[-1]+1], y[times[0]], strict=True)]
        plus = sector(F, 1)
        for lhs, rhs in zip(plus, sector(drift, 1), strict=True):
            check(lhs-rhs)
        guard = [F[i] if -y[r][i] > arb("0.006") and all(y[t][i] < 0 for t in range(r-span, r+span+1))
                 else zero for i in range(n)]
        assert all((F[i]-guard[i]).lower() > -tol for i in range(n))

        for e in (2, 3, 5, 6, 10):
            raw = class_sums(F, e)
            guarded = class_sums(guard, e)
            heavy = {c for c in range(e) if guarded[c].lower() > (rho*root_n).upper()}
            assert all(guarded[c].upper() < (rho*root_n).lower() for c in range(e) if c not in heavy)
            union.update(i for i in range(n) if i % e in heavy)
            light = [value if c not in heavy else zero for c, value in enumerate(guarded)]
            assert (rho*root_n*sum(raw, zero)-sum((value*value for value in light), zero)).lower() > -tol
            for H in means:
                masses = class_sums(H, e)
                spatial = e*dot(raw, masses)/n
                lift_F, lift_H = lift(raw), lift(masses)
                pieces = sum(F, zero)*sum(H, zero)/n
                for sign in (1, -1):
                    pieces += dot(sector(lift_F, sign), sector(lift_H, sign))
                check(spatial-pieces)
                bound = sum(F, zero)*sum(H, zero)/n+norm(plus)*norm(H)+norm(F)*norm(sector(H, -1))
                assert (bound-spatial).lower() > -tol
                assert (spatial-rho*e/root_n*sum((masses[c] for c in heavy), zero)).lower() > -tol

            if e == 2:
                # Represent the actual negative parity bank probe by two class values.
                amplitude = sum(tests[:a+1], zero)/n
                omega = [(n/e)*amplitude, -(n/e)*amplitude]
                modes = [j for j in range(e) if gcd(j, e) == 1 and symbol[j*n//e] == -1]
                coefficients = [sum(((2*arb.pi()*j*d/e).cos() for j in modes), zero) for d in range(e)]
                heavy_score = sum((omega[c]*coefficients[(c-d) % e]*guarded[d]/n
                                   for c in range(e) for d in heavy), zero)
                direct = amplitude*sum(((1-2*(i % 2))*guard[i] for i in range(n) if i % e in heavy), zero)
                check(heavy_score-direct)
                signed.append(heavy_score)
                print("endpoint", r, "heavy parity classes", sorted(heavy), "signed retained work", heavy_score.str(13))
    print("signed late-minus-early", (signed[1]-signed[0]).str(15), "physical union", len(union),
          "normalized interior occupation", (sum((means[2][i] for i in union), zero)/root_n).str(13))


if __name__ == "__main__":
    main()
