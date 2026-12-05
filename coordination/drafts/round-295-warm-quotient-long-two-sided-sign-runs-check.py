"""Check both directions of the sign-run cut and the enlarged p=181 readout."""

from contextlib import redirect_stdout
from functools import cmp_to_key
from io import StringIO
from itertools import product
from runpy import run_path

from flint import arb, ctx


def scalar_checks():
    counts = []
    for span, domain in ((1, range(-3, 4)), (2, range(-1, 2))):
        middle, both, forward_only = 2*span, 0, 0
        for path in product(domain, repeat=4*span+1):
            value = path[middle]
            if value == 0:
                continue
            left = any(t*value <= 0 for t in path[middle-span:middle])
            right = any(t*value <= 0 for t in path[middle+1:middle+span+1])
            if left or right:
                differences = [y-x for x, y in zip(path, path[1:])]
                curvature = sum((x-y)**2 for x, y in zip(differences, differences[1:]))
                assert value**2 <= 4*max(0, -path[0]*path[-1])+16*(2*span)**3*curvature
                both += 1
                forward_only += right and not left
        assert forward_only > 0
        counts.append((both, forward_only))
    print("exact eligible paths and future-only cases", counts)


def physical():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    prior = run_path("coordination/drafts/round-295-warm-quotient-mean-damping-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "m", "class_size", "y", "z", "marked", "floor", "eigenvalue", "injections",
             "masses", "support", "early", "t0", "slopes", "signed_readout", "check")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], names)
    n, m, class_size, y, z, mark, f, eigenvalue, tests, masses, support, a0, t0, slopes, readout, check = (
        fixture[name] for name in names
    )
    assert (n, m, class_size, eigenvalue) == (90, 18, 45, -1)
    early_end = 6

    def retained(s, c, sign):
        def compare(i, j):
            x, zeta = abs(y[s][i]), abs(y[s][j])
            if x > zeta:
                return -1
            if x < zeta:
                return 1
            assert i == j or (i+j) % n == 0
            return (i > j)-(i < j)

        eligible = [i for i in range(c, n, 2) if sign*y[s][i] > 0
                    and not (sign == 1 and s > a0 and i in support)]
        eligible.sort(key=cmp_to_key(compare))
        recent = next((i for i in eligible if (sign*y[s-1][i]).upper() <= 0), None)
        if recent is not None:
            eligible.remove(recent)
        return eligible[1:]

    decrement = [(zero, zero) for _ in range(m)]
    future_only = sites_removed = 0
    for s in range(2, m):
        span = 2 if early_end <= s < 17 else 1
        crossing = set()
        for i in range(n):
            sign = 1 if y[s][i] > 0 else -1
            assert sign*y[s][i] > 0
            left = any((sign*y[t][i]).upper() <= 0 for t in range(s-span, s))
            right = any((sign*y[t][i]).upper() <= 0 for t in range(s+1, s+span+1))
            if left or right:
                crossing.add(i)
                diff = [y[t+1][i]-y[t][i] for t in range(s-2*span, s+2*span)]
                curvature = sum(((x-zeta)**2 for x, zeta in zip(diff, diff[1:])), zero)
                bound = 4*(-y[s-2*span][i]*y[s+2*span][i]).max(zero)+16*(2*span)**3*curvature
                assert (bound-y[s][i]**2).lower() > -tol
                future_only += right and not left
        row = []
        for c in range(2):
            previous, remaining, removed = [], [], []
            for sign in (1, -1):
                original = retained(s, c, sign)
                previous.append(sum((sign*y[s][i] for i in original), zero))
                remaining.append(sum((sign*y[s][i] for i in original if i not in crossing), zero))
                removed.append(sum((sign*y[s][i] for i in original if i in crossing), zero))
                sites_removed += sum(i in crossing for i in original)
            before, after = int(previous[1] < previous[0]), int(remaining[1] < remaining[0])
            assert previous[before] < previous[1-before] and remaining[after] < remaining[1-after]
            check(previous[before]-masses[s][1][c])
            change = removed[before] if before == after else previous[before]-remaining[after]
            assert change == zero or change.lower() > 0
            assert (sum(removed, zero)-change).lower() > -tol
            row.append(change/class_size)
        decrement[s] = row
    assert future_only and sites_removed

    new_work, early_debit, prefix_caps, floor_mark = (zero,)*4
    response = tests[m]
    offsets = 0
    for s in reversed(range(m)):
        picked = decrement[s] if s >= early_end else (zero, zero)
        shift = 2*max(picked, key=lambda value: value.lower())
        offsets += shift != 0
        pair = []
        for c in range(2):
            target = t0[s][c]+2*picked[c]-shift
            mean = z[s][c]
            d = mean*target/(mean**2).max(target**2) if shift != 0 else slopes[s][c]
            pair.append(d)
            r = target-d*mean
            check(r**2-(one-d**2)*(target**2-mean**2).max(zero))
            assert ((2*f.sqrt()+shift)**2-(target**2-mean**2).max(zero)).lower() > -tol
            q = eigenvalue*(1-2*c)*response/n
            floor_mark += q*(class_size*r+(mark[s] if c == 0 else zero))/2
            if s < 2:
                prefix_caps += q*masses[s][0][c]
            else:
                prefix_caps += q*(masses[s][0][c]-masses[s][1][c])
                new_work += q*(masses[s][1][c]-class_size*decrement[s][c])
                if s < early_end:
                    early_debit += q*class_size*decrement[s][c]
        response = tests[s]+(one+eigenvalue*sum(pair, zero)/2)*response/2
    check(readout-new_work-early_debit-prefix_caps-floor_mark)
    assert offsets
    print("physical future-only site-times", future_only, "deleted surviving site-times", sites_removed,
          "nonzero late offsets", offsets)
    print("two-sided survivor work", new_work.str(15), "early direct debit", early_debit.str(15),
          "unchanged warm readout", readout.str(15))


if __name__ == "__main__":
    scalar_checks()
    physical()
