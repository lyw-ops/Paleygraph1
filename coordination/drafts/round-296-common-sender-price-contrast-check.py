"""Check the common sender split on the nonzero-prefix p=389 orbit."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import acb, arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fixture = run_path("coordination/drafts/round-296-positive-sector-translated-price-contrast-check.py")["main"]
    fields = ("state", "psi", "mask", "M", "full", "price", "d", "pairs")
    with redirect_stdout(StringIO()):
        case = observe(fixture, fields)
    state = case["state"]
    psi, kept, M = (case[field] for field in ("psi", "mask", "M"))
    n, T, K, x, b, U, W, F, B, u0, u2, diff, symbol = (
        state[field] for field in ("n", "T", "K", "x", "b", "U", "W", "F", "B", "u0", "u2", "diff", "symbol")
    )
    assert n == 194 and M == 4 and any(value > zero for value in B)
    assert all(value == zero for value in u2)
    S = set(state["S"])
    gt = state["gt"]
    q0, q1 = one/(M**3*T), M/(4*arb(T).sqrt())
    height = [-x[b][i] if i in S else abs(U[i]) for i in range(n)]
    pool = [not gt(w, M**3*abs(u)) for w, u in zip(W, U, strict=True)]
    m0 = [f/d if gt(abs(f), q0) else zero for f, d in zip(F, diff, strict=True)]
    mid = [p and gt(s, q0) and not gt(s, q1) for p, s in zip(pool, height, strict=True)]
    high = [p and gt(s, q1.max(q0)) for p, s in zip(pool, height, strict=True)]
    restored = [u*m if h else zero for u, m, h in zip(U, m0, high, strict=True)]
    adjusted = [p-c+h for p, c, h in zip(psi, B, restored, strict=True)]

    def equal(lhs, rhs):
        error = lhs-rhs
        assert error.contains(0) and abs(error) < tolerance, error

    for i in range(n):
        a = m0[i] if mid[i] else zero
        shallow = (1-m0[i])*u0[i]
        clip = zero if gt(abs(F[i]), q0) else F[i]
        low = m0[i]*U[i] if not mid[i] and not high[i] else zero
        deletion = (a-kept[i])*U[i]
        equal(adjusted[i], U[i]-shallow-clip-low-deletion)
    for i in case["full"]:
        equal(B[i], zero)
        equal(restored[i], zero)
        equal(adjusted[i], U[i])

    price = [p-state["theta"]-b for p, b in zip(case["price"], state["beta"], strict=True)]
    incoming = K(B)
    modes = acb.dft(B)
    positive = acb.dft([v if s == 1 else acb(0) for v, s in zip(modes, symbol, strict=True)], inverse=True)
    for i in S:
        equal(price[i], -incoming[i])
    pairs_checked = 0
    for i in case["full"]:
        for j in case["full"]-{i}:
            equal(price[i]-price[j], -2*(positive[i].real-positive[j].real))
            pairs_checked += 1
    raw = sum(((price[i]-price[j])**2 for i, j in case["pairs"]), zero)
    assert raw > zero
    print(f"{pairs_checked} directed retained pairs, shift {case['d']}, original price square {raw.str(15)}")
    print("Common price subtraction and restored sender identities enclose zero within 1e-50.")


if __name__ == "__main__":
    main()
