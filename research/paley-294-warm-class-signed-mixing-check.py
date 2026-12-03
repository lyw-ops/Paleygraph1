"""Bounded common-time warm mixing check on the R292 enlarged bank, p=181."""
from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx

ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)


def load_fixture():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    keys = ["n", "a", "b", "m", "s", "x", "y", "heavy", "K", "tests", "retained", "physical_mark", "spatial"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], keys)
    return base, data


def two_largest(values):
    first = second = ZERO
    for value in values:
        second = second.max(first.min(value))
        first = first.max(value)
    return first, second


def trimmed_mass(eligible, fresh):
    # Delete one fresh site, then one largest remaining site. Only order
    # statistics enter, so enclosures also work for tied inversion partners.
    largest_fresh, next_fresh = two_largest(fresh)
    largest_other, _ = two_largest(eligible)
    return sum(eligible+fresh, ZERO) - largest_fresh - largest_other.max(next_fresh)


def classify(row, previous, sites, sign):
    eligible, fresh = [], []
    for i in sites:
        value = sign*row[i]
        if value <= 0:
            continue
        assert value > 0
        if previous is not None and sign*previous[i] <= 0:
            fresh.append(value)
        else:
            assert previous is None or sign*previous[i] > 0
            eligible.append(value)
    return eligible, fresh


def replay():
    base, data = load_fixture()
    add, dot, zero = (base[key] for key in ("add", "dot", "zero"))
    n, a, b, m, kernel, warm = (data[key] for key in ("n", "a", "b", "m", "K", "y"))
    assert (n, a, b, m, data["retained"]) == (90, 2, 20, 18, [(2, 1)])
    tests = data["tests"][:m] + [[sum(column, ZERO) for column in zip(*data["tests"][m:], strict=True)]]
    score = sum((dot(field, row) for field, row in zip(tests, warm[:m+1], strict=True)), ZERO)
    support = set(data["s"]["S"])
    floor = ONE/(5*n)
    cap = 2*floor.sqrt()

    # Only order two has a nonzero injected probe. Use its whole residue grid.
    period = 2
    size = n//period

    def means(row):
        return [sum(row[c::period], ZERO)/size for c in range(period)]

    def lift(pair):
        return [pair[i % period] for i in range(n)]

    adjoint = tests[-1]
    mixing = trimmed = removed_abs = direct = remainder = ZERO
    late_tail = late_removed = ZERO
    prefix = prefix_mark = prefix_residual = ZERO
    prefix_stop = 2  # illustrative cut with an earlier test, retained below
    partial_readout = sum((dot(tests[j], warm[j]) for j in range(prefix_stop)), ZERO)
    checked_mixed = fresh_class_times = 0
    witnesses = []
    for s in reversed(range(m)):
        if s+1 == prefix_stop:
            prefix_boundary = dot(adjoint, lift(means(warm[prefix_stop])))
        probe = kernel(adjoint)
        z = means(warm[s])
        phi = [(value*value + 4*floor).sqrt() for value in warm[s]]
        uniform_bump = means([p-abs(value) for p, value in zip(phi, warm[s], strict=True)])
        slopes, inputs = [], []
        step_mixing = step_tail = step_removed_abs = ZERO
        receiver_positive = ZERO
        for c in range(period):
            sites = range(c, n, period)
            positive = [warm[s][i].max(ZERO) for i in sites]
            negative = [(-warm[s][i]).max(ZERO) for i in sites]
            taken = sum((warm[s][i].max(ZERO) for i in sites if s > a and i in support), ZERO)
            receiver_positive += taken
            minority = sum(positive, ZERO).min(sum(negative, ZERO))
            previous = warm[s-1] if s else None
            pos_sites = [i for i in sites if s <= a or i not in support]
            pos, fresh_pos = classify(warm[s], previous, pos_sites, 1)
            neg, fresh_neg = classify(warm[s], previous, sites, -1)
            tail = trimmed_mass(pos, fresh_pos).min(trimmed_mass(neg, fresh_neg))
            if fresh_pos or fresh_neg:
                fresh_class_times += 1
            fresh_max, _ = two_largest(fresh_pos+fresh_neg)
            infinity = ZERO
            for i in sites:
                infinity = infinity.max(abs(warm[s][i]))
            assert (minority-tail-taken-infinity-fresh_max).upper() < arb("1e-50")
            if s:
                assert minority > 0 and tail > 0 and minority-tail > 0
                checked_mixed += 1
            step_mixing += probe[c]*minority
            step_tail += probe[c]*tail
            step_removed_abs += abs(probe[c])*(minority-tail)
            target = abs(z[c])+uniform_bump[c]-cap
            d = z[c]*target/(z[c]**2).max(target**2) if s else ZERO
            residual = target-d*z[c]
            zero(residual**2-(1-d**2)*(target**2-z[c]**2).max(ZERO))
            remainder_piece = size*probe[c]*residual/2
            remainder += remainder_piece
            if s < prefix_stop:
                prefix_residual += remainder_piece
            slopes.append(d)
            inputs.append(d*z[c]+residual+2*minority/size)
        marked = (warm[s][0]**2+4).sqrt()-phi[0]
        marked_piece = marked*probe[0]/2
        direct += marked_piece
        if s >= prefix_stop:
            late_tail += step_tail
            late_removed += step_mixing-step_tail
        if s < prefix_stop:
            prefix_mark += marked_piece
            prefix += step_mixing
        inputs[0] += marked/size
        advanced = [(old+drive)/2 for old, drive in zip(lift(z), kernel(lift(inputs)), strict=True)]
        for actual, predicted in zip(lift(means(warm[s+1])), advanced, strict=True):
            zero(actual-predicted)
        for entry, first in zip(probe, lift(probe[:period]), strict=True):
            zero(entry-first)
        mixing += step_mixing
        trimmed += step_tail
        removed_abs += step_removed_abs
        if s > a and step_tail > 0 and receiver_positive == 0:
            witnesses.append((s, step_mixing, step_tail))
        adjoint = add(tests[s], [(old+d*k)/2 for old, d, k in
                                zip(adjoint, lift(slopes), probe, strict=True)])
    zero(score-mixing-direct-remainder)
    zero(partial_readout+prefix_boundary-prefix-prefix_residual-prefix_mark)
    assert (abs(mixing-trimmed)-removed_abs).upper() < arb("1e-50")
    zero(score-prefix-late_removed-late_tail-direct-remainder)
    # Recover the precise original signed window before making any gain claim.
    cold = data["x"]
    suffix = sum((dot(data["tests"][j], add(cold[j], cold[m], -1)) for j in range(m+1, b+1)), ZERO)
    cold_warm = sum((dot(field, add(cold[j], warm[j], -1)) for j, field in enumerate(tests)), ZERO)
    common_score = data["spatial"]+data["physical_mark"]
    original = data["heavy"]+common_score
    zero(original-(common_score+late_tail+prefix+late_removed+direct+remainder+suffix+cold_warm))
    assert checked_mixed == 34 and fresh_class_times == 8
    assert mixing < 0 < trimmed
    print("genuine warm orbit, enlarged bank, gathered tests, one fresh and one further top site per sign")
    for name, value in (("warm window", score), ("mixing", mixing), ("trimmed", trimmed),
                        ("absolute classwise removal", removed_abs), ("floor residual", remainder),
                        ("direct quotient mark", direct), ("prefix mixing s<2", prefix),
                        ("trimmed mixing s>=2", late_tail), ("original pooled work", data["physical_mark"]),
                        ("Gram", data["spatial"]), ("original window plus Gram and pooled work", original)):
        print(name, value.str(16))
    print("strictly mixed class-times with positive removed and surviving mass", checked_mixed)
    print("class-times with a fresh candidate", fresh_class_times)
    # This checks the complete two-class net at an interior time against all
    # positive hinge visits there, prior to any warm-payment gate.
    witness = next((uncut, tail) for s, uncut, tail in witnesses if s == 17)
    assert all(value > 0 for value in witness)
    print("s=17, zero positive hinge mass, full and trimmed mixing", *(v.str(14) for v in witness))


if __name__ == "__main__":
    replay()
