"""Check nested donor-mask bounds in exact arithmetic and on a genuine orbit."""

from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from itertools import product
from runpy import run_path

from flint import arb, ctx


def gates(M, U, D, F, W, q0, q1, receiver_depth=None):
    height = abs(U) if receiver_depth is None else receiver_depth
    low, high = q0/M**3, M*q1
    in_band = low < height <= high and W <= M**3*abs(U)
    kept = in_band and abs(F) > low
    return in_band, kept, F/D if kept else 0


def rational_check():
    low, high = Q(1, 16), Q(1)
    u_values = tuple(Q(i, 32) for i in (-48, -32, -3, -2, -1, 0, 1, 2, 3, 16, 32, 48))
    shifts = tuple(Q(i, 128) for i in (-32, -8, -1, 0, 1, 8, 32))
    counts = [0, 0, 0, 0]
    for u, du, extra, gamma, gp, w, r in product(
        u_values, shifts, (Q(0), Q(3, 32)),
        (Q(0), Q(1, 4), Q(1)), (Q(0), Q(1, 4), Q(1)),
        (Q(0), Q(1, 64), Q(1, 2), Q(4)), (None, Q(3, 4)),
    ):
        if r is not None and u < Q(3, 8):
            continue
        d, dp = u-extra, u+du-extra
        f, fp = gamma*d, gp*dp
        args = (u, d, f, w, low, high, r)
        smaller, current, larger = (gates(M, *args) for M in (Q(1, 2), Q(1), Q(2)))
        trial = gates(Q(1), u+du, dp, fp, w, low, high, r)
        if abs(du)+abs(fp-f) <= low/4:
            assert smaller[1] <= trial[1] <= larger[1]
            counts[0] += 1
        if abs(du) <= abs(u)/4:
            assert smaller[0] <= trial[0] <= larger[0]
            counts[1] += 1
        assert abs(trial[2]-current[2]) <= larger[2]-smaller[2]+4*(abs(du)+abs(fp-f))/low
        counts[2] += trial[2] != current[2]
        counts[3] += 1
    assert all(counts)
    print("Exact brackets and mask changes", counts)


def physical_check():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    r279 = run_path("research/paley-279-signed-retention-rate-gap-check.py")
    projection = run_path("coordination/drafts/round-296-water-level-prefix-stability-check.py")
    clip = projection["clip"]
    with redirect_stdout(StringIO()):
        state = r279["setup"]()(dict(p=389, T=6, eta="1/200"))
    n, T, a, b, x, K, U, W, v = (state[key] for key in ("n", "T", "a", "b", "x", "K", "U", "W", "v"))
    S = set(state["S"])

    def negative(row):
        return [((row[0]**2+4).sqrt()-row[0])/2]+[(-value).max(zero) for value in row[1:]]

    earlier, old_prefix = negative(x[a-1]), negative(x[a])
    du = [old-new for old, new in zip(old_prefix, earlier, strict=True)]
    Up = [u+h for u, h in zip(U, du, strict=True)]
    D = state["diff"]
    Dp = [d+h for d, h in zip(D, du, strict=True)]
    budget = state["theta"]*arb(n).sqrt()/(4*state["flat"])
    _, Bp = clip([-d for d in Dp], budget)
    F, Fp = state["F"], [d+u for d, u in zip(Dp, Bp, strict=True)]
    q0, q1 = one/T, one/(4*arb(T).sqrt())
    assert state["symbol"][n//2] == -1
    p_hat = sum(((-1)**j*u for j, u in enumerate(U)), zero)/n
    pp_hat = sum(((-1)**j*u for j, u in enumerate(Up)), zero)/n
    Z, Zp = ([(-1)**j*h for j in range(n)] for h in (p_hat, pp_hat))
    Kv = K(v)

    def mask(M, field, D_arg, F_arg):
        return [gates(M, u, d, f, W[j], q0, q1, -x[b][j] if j in S else None)
                for j, (u, d, f) in enumerate(zip(field, D_arg, F_arg, strict=True))]

    load, middle, bounds = [], [], []
    for M in map(arb, (1, 4, 16)):
        smaller, original, larger = (mask(t, U, D, F) for t in (M/2, M, 2*M))
        trial = mask(M, Up, Dp, Fp)
        weights = [arb(hi[2])-lo[2] for lo, hi in zip(smaller, larger, strict=True)]
        assert all(w.lower() >= -tol for w in weights)
        test_load = sum((w*abs(vv*z) for w, vv, z in zip(weights, Kv, Z, strict=True)), zero)
        test_middle = sum((u*u for u, lo, hi in zip(U, smaller, larger, strict=True)
                           if hi[0] and not lo[0]), zero)
        delta = zero
        for j, old in enumerate(original):
            change = abs(du[j])+abs(Fp[j]-F[j])
            assert (abs(trial[j][2]-old[2])-weights[j]-4*M**3*T*change).upper() < tol
            delta += Kv[j]*(trial[j][2]*Zp[j]-old[2]*Z[j])
        quotient_bound = max(abs(z) for z in Z)*4*M**3*T*sum(
            (abs(vv)*(abs(h)+abs(fp-f)) for vv, h, fp, f in zip(Kv, du, Fp, F, strict=True)), zero)
        norm_du = sum((h*h for h in du), zero).sqrt()
        assert (abs(delta)-test_load-quotient_bound-norm_du).upper() < tol
        changed_band = sum((U[j]**2 for j, old in enumerate(original)
                            if old[0] != trial[j][0]), zero).sqrt()
        assert (changed_band-test_middle.sqrt()-4*norm_du).upper() < tol
        load.append(test_load)
        middle.append(test_middle)
        bounds.append(abs(delta).str(9))
    assert sum(load, zero) > zero and sum(middle, zero) > zero
    assert (sum(load, zero)-sum((abs(x*y) for x, y in zip(Kv, Z, strict=True)), zero)).upper() < tol
    assert (sum(middle, zero)-sum((u*u for u in U), zero)).upper() < tol
    print("p=389 full parity changes", bounds, "weighted nested loads", [x.str(8) for x in load])


if __name__ == "__main__":
    rational_check()
    physical_check()
