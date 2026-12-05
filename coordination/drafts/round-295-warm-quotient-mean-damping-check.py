"""Replay the complete damped warm quotient for the enlarged p=181 bank."""

from contextlib import redirect_stdout
from functools import cmp_to_key
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    with redirect_stdout(StringIO()):
        prior = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    names = ("n", "m", "half", "y", "floor", "sgn", "ct", "mass", "support", "a")
    n, m, class_size, y, floor, eigenvalue, injections, masses, support, early = (prior[key] for key in names)
    assert (n, m, eigenvalue) == (90, 18, -1)
    check = prior["zero"]
    z = [[sum(y[s][c::2], zero)/class_size for c in range(2)] for s in range(m+1)]
    marked = [(y[s][0]**2+4).sqrt()-(y[s][0]**2+4*floor).sqrt() for s in range(m)]
    signed_readout = sum((injections[s]*z[s][0] for s in range(m+1)), zero)

    recent, t0, slopes = [], [], []
    cutoff = arb("0.018")
    weak = one/16
    for s in range(m):
        class_recent, class_t0, class_slopes = [], [], []
        for c in range(2):
            sites = range(c, n, 2)
            bumps = sum(((y[s][i]**2+4*floor).sqrt()-abs(y[s][i]) for i in sites), zero)/class_size
            centered = abs(z[s][c])+bumps-2*floor.sqrt()
            if s:
                slope = centered/z[s][c] if abs(centered) < abs(z[s][c]) else z[s][c]/centered
            else:
                slope = zero
                check(centered)
            class_t0.append(centered)
            class_slopes.append(slope)
            if s < 2:
                class_recent.append(zero)
                continue

            def compare(i, j):
                left, right = abs(y[s][i]), abs(y[s][j])
                if left > right:
                    return -1
                if left < right:
                    return 1
                assert i == j or (i+j) % n == 0
                return (i > j)-(i < j)

            all_mass, persistent, has_recent = [], [], []
            for sign in (1, -1):
                eligible = [i for i in sites if sign*y[s][i] > 0
                            and not (sign == 1 and s > early and i in support)]
                eligible.sort(key=cmp_to_key(compare))
                fresh = {i for i in eligible if (sign*y[s-1][i]).upper() <= 0}
                assert all(sign*y[s-1][i] > 0 for i in eligible if i not in fresh)
                dropped = next((i for i in eligible if i in fresh), None)
                if dropped is not None:
                    eligible.remove(dropped)
                remaining = eligible[1:]
                all_mass.append(sum((sign*y[s][i] for i in remaining), zero))
                persistent.append(sum((sign*y[s][i] for i in remaining if i not in fresh), zero))
                has_recent.append(any(i in fresh for i in remaining))
            assert all_mass[0] < all_mass[1] or all_mass[1] < all_mass[0]
            assert persistent[0] < persistent[1] or persistent[1] < persistent[0]
            before = int(all_mass[1] < all_mass[0])
            after = int(persistent[1] < persistent[0])
            check(all_mass[before]-masses[s][1][c])
            change = zero if before == after and not has_recent[before] else all_mass[before]-persistent[after]
            assert change == zero or change.lower() > 0
            class_recent.append(change/class_size)
        recent.append(class_recent)
        t0.append(class_t0)
        slopes.append(class_slopes)

    def damped(label):
        raw, residual, dissipation, damping, recent_budget, work = (zero,)*6
        response = injections[m]
        changed = 0
        for s in reversed(range(m)):
            pair = []
            for c in range(2):
                mean, a, d = z[s][c], recent[s][c], slopes[s][c]
                absorbed = a if label == "absorbed recent" else zero
                target = t0[s][c]+2*absorbed
                alpha = zero
                if label == "negative-centered" and s >= 2 and t0[s][c].upper() < 0:
                    assert abs(mean).upper() < (2*floor.sqrt()).lower()
                    alpha = one
                if label == "weak small mean" and s >= 2 and abs(mean).upper() < cutoff:
                    alpha = weak
                if label == "recent product" and a.lower() > 0:
                    alpha = (a/abs(mean)).min(one) if mean != 0 else one
                    assert (a*abs(mean)-alpha*mean**2).lower() > -tol
                changed += alpha != 0 or absorbed != 0
                new_d = (one-alpha)*d
                if absorbed != 0:
                    new_d = mean*target/(mean**2).max(target**2)
                pair.append(new_d)
                r = target-new_d*mean
                loss = one-new_d**2
                assert (loss-alpha).lower() > -tol
                if absorbed != 0:
                    check(r**2-loss*(target**2-mean**2).max(zero))
                    excess = (2*absorbed-(abs(mean)-t0[s][c])).max(zero)
                    total = excess*(2*abs(mean)+excess)+4*floor
                    assert (loss*total-r**2).lower() > -tol
                else:
                    assert (loss*(2*floor.sqrt()+alpha.sqrt()*abs(mean))**2-r**2).lower() > -tol
                q = eigenvalue*(1-2*c)*response/n
                raw += q*(masses[s][0][c]-class_size*absorbed)
                residual += class_size*q*(r+(marked[s]/class_size if c == 0 else zero))/2
                dissipation += class_size*loss*q**2
                damping += class_size*alpha*mean**2
                if a != 0:
                    work += class_size*q*a
                    recent_budget += class_size*(a*a+a*abs(mean))
                    if label == "recent product":
                        assert (a*a+a*abs(mean)-a*a/loss).lower() > -tol
            step = (one+eigenvalue*sum(pair, zero)/2)/2
            response = injections[s]+step*response
        check(signed_readout-raw-residual)
        if label == "recent product":
            assert abs(work).upper() < (dissipation*recent_budget).sqrt().lower()
        print(label, "changed cells", changed, "raw work", raw.str(13), "residual", residual.str(13),
              "damping squared budget", damping.str(13), "recent work", work.str(13))
        return raw, residual, changed

    baseline = damped("original")
    check(baseline[0]-sum((row[0] for row in prior["per"]), zero))
    for label in ("negative-centered", "weak small mean", "recent product", "absorbed recent"):
        raw, residual, changed = damped(label)
        assert changed > 0
        check(raw-baseline[0]+residual-baseline[1])


if __name__ == "__main__":
    main()
