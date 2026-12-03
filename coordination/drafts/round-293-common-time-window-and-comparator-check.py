"""Check the common-time ledger on the original enlarged R292 fixture."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)


def replay():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "m", "F", "x", "y", "s", "tests", "heavy", "retained",
              "mark_test", "slopes", "cap", "physical_mark", "K"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    n, end, stop = (data[key] for key in ("n", "b", "m"))
    assert (n, end, stop) == (90, 20, 18) and data["retained"] == [(2, 1)]
    mark, cold, warm, kernel = (data[key] for key in ("F", "x", "y", "K"))
    state = data["s"]
    v, support = state["v"], state["S"]
    dot, check_zero, add, mul = (base[k] for k in ("dot", "zero", "add", "mul"))

    def evaluate(tests, orbit):
        return sum((dot(a, x) for a, x in zip(tests, orbit, strict=True)), ZERO)

    amounts = [state["theta"] + x for x in state["beta"]]
    total_price = dot(v, amounts)
    bare = list(data["mark_test"])
    bare[-1] = add(bare[-1], data["cap"], -1)
    bare_work = evaluate(bare, mark)

    cap_at_stop = [ZERO]*n
    for i in support:
        available = -mark[stop][i]
        if available > 0:
            cap_at_stop[i] = v[i]*(amounts[i]/available).min(ONE)
        elif available == 0:
            cap_at_stop[i] = v[i]
        else:
            assert available < 0
    shortage = total_price + dot(cap_at_stop, mark[stop])
    rows = sum((v[i]*(amounts[i]-(-mark[stop][i]).max(ZERO)).max(ZERO)
                for i in support), ZERO)
    error = sum(((x-y).max(ZERO)**2 for x, y in zip(mark[stop], cold[end], strict=True)), ZERO)
    check_zero(shortage-rows)
    assert (shortage-error/(4*state["H"])).upper() < arb("1e-50")

    pulled = bare[end]
    for s in reversed(range(stop, end)):
        backward = [x/2 for x in add(pulled, mul(data["slopes"][s], kernel(pulled)))]
        pulled = add(backward, bare[s])
    mark_tests = bare[:stop]+[add(pulled, cap_at_stop)]
    mark_work = evaluate(mark_tests, mark[:stop+1])-shortage
    check_zero(mark_work-bare_work+total_price)
    check_zero(mark_work-data["physical_mark"])

    state_tests = data["tests"]
    gathered = [sum(col, ZERO) for col in zip(*state_tests[stop:])]
    shortened = state_tests[:stop]+[gathered]
    old_window = evaluate(state_tests, cold)
    cold_window = evaluate(shortened, cold[:stop+1])
    warm_window = evaluate(shortened, warm[:stop+1])
    suffix = sum((dot(state_tests[j], add(cold[j], cold[stop], -1))
                  for j in range(stop+1, end+1)), ZERO)
    check_zero(old_window-data["heavy"])
    check_zero(old_window-cold_window-suffix)
    orbit_difference = [add(x, y, -1) for x, y in zip(cold[:stop+1], warm[:stop+1], strict=True)]
    check_zero(cold_window-warm_window-evaluate(shortened, orbit_difference))
    assert suffix > 0
    for name, value in (("old cold window", old_window), ("new cold window", cold_window),
                        ("new warm window", warm_window), ("paid suffix", suffix),
                        ("new pooled work", mark_work), ("new shortage", shortage)):
        print(name, value.str(12))


if __name__ == "__main__":
    replay()
