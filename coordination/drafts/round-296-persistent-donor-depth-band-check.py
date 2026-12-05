"""Certify the finite amplitude band and the high-depth projection cut."""

from contextlib import redirect_stdout
from io import StringIO
from math import isqrt
from runpy import run_path

from flint import arb, ctx


ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def dot(left, right):
    return sum((x*y for x, y in zip(left, right, strict=True)), ZERO)


def norm(row):
    return dot(row, row).nonnegative_part().sqrt()


def original_mask(state, M):
    n, T, x, b, sites = (state[k] for k in ("n", "T", "x", "b", "S"))
    q0, q1 = ONE/(M**3*T), M/(4*arb(T).sqrt())
    mask = [ZERO]*n
    for j, (U, W, F, D) in enumerate(zip(state["U"], state["W"], state["F"], state["diff"],
                                         strict=True)):
        height = -x[b][j] if j in sites else abs(U)
        if q0 < height <= q1 and abs(F) > q0 and W <= M**3*abs(U):
            mask[j] = F/D
            assert (mask[j]-ONE).upper() < TOL and mask[j] > ZERO
    return mask


def depth_projection(state, mask, depth):
    n, T, K = (state[k] for k in ("n", "T", "K"))
    assert [d for d in range(2, max(2, isqrt(T))+1) if n % d == 0] == [2]
    assert state["symbol"][n//2] == -1
    parity = [(-1)**j for j in range(n)]
    coefficient = dot(parity, state["U"])/n
    projected = [sign*coefficient for sign in parity]
    assert all(abs(x+y).upper() < TOL for x, y in zip(K(parity), parity, strict=True))
    high_mask = [a if deep else ZERO for a, deep in zip(mask, depth, strict=True)]
    restricted = [a*x for a, x in zip(high_mask, projected, strict=True)]
    support = sum(a > ZERO for a in high_mask)
    exact_norm = norm(high_mask)/arb(n).sqrt()
    assert support > 0 and norm(restricted) > ZERO
    error = norm(restricted)-exact_norm*norm(projected)
    assert error.contains(0) and abs(error).upper() < TOL
    assert (exact_norm-(arb(support)/n).sqrt()).upper() < TOL
    print("high-depth projection sites", support, "restricted mask norm", exact_norm.str(12),
          "projected source norm on those sites", norm(restricted).str(12))


def main():
    ctx.prec = 1024
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    earlier = run_path("coordination/drafts/round-296-persistent-priced-donor-moment-check.py")
    with redirect_stdout(StringIO()):
        case = observe(earlier["main"], ("state", "psi", "response"))
    state, psi, response = (case[k] for k in ("state", "psi", "response"))
    n, T, a, b, U = (state[k] for k in ("n", "T", "a", "b", "U"))
    mask = original_mask(state, 4)
    lo, hi = ONE/(4*T), ONE/(2*arb(T).sqrt())
    high = [u.max(v) > hi for u, v in zip(state["neg"][a], state["neg"][b], strict=True)]
    assert all((-value-state["level"]).upper() < TOL for value in psi)
    donors = []
    for j in range(1, n):
        if high[j] or not psi[j] > lo or not -arb(n).sqrt()*response[j] > arb("0.03"):
            continue
        error = mask[j]*U[j]-psi[j]
        assert error.contains(0) and abs(error).upper() < TOL
        clocks = [(states[a-k][j], states[b-k][j])
                  for states in (state["x"], state["z"]) for k in (1, 2)]
        if not all(x-y > U[j]/4 and -y > U[j]/4 for x, y in clocks):
            continue
        assert all(abs(x) < 2*hi and abs(y) < 2*hi for x, y in clocks)
        assert all(-y > lo/4 for _, y in clocks)
        donors.append(j)
    assert len(donors) == 10
    work = sum((-response[j]*psi[j] for j in donors), ZERO)
    assert arb("0.06015") < work < arb("0.06016")
    print("p=389 certified donors in the illustrative depth band", len(donors),
          "signed work", work.str(12), "water level", state["level"].str(12))
    depth_projection(state, mask, high)


if __name__ == "__main__":
    main()
