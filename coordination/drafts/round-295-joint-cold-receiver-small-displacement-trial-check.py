"""Check the added lag-displacement rows on the genuine p=181 orbit."""

from contextlib import redirect_stdout
from inspect import getsourcelines
from io import StringIO
from runpy import run_path
import sys

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    prior = run_path("coordination/drafts/round-295-joint-cold-warm-receiver-soft-row-trial-check.py")
    replay = prior["main"]
    lines, start = getsourcelines(replay)
    capture_line, = [start + i + 1 for i, line in enumerate(lines)
                     if line.strip() == "weights = [(one+2*m-abs(one-2*m))/2 if i not in Z else zero for i, m in enumerate(maxima)]"]
    fields = ("n", "cold", "Z", "Q", "K", "identity", "column", "dot", "check_zero", "f", "lam", "Kv", "eta", "phi", "weights")
    records = {}

    def capture(frame, event, arg):
        if event == "line" and frame.f_lineno == capture_line:
            loc = frame.f_locals
            records[loc["early"], loc["late"]] = tuple(loc[key] for key in fields)
        return capture

    def trace(frame, event, arg):
        if event == "call" and frame.f_code is replay.__code__:
            return capture

    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        with redirect_stdout(StringIO()):
            replay()
    finally:
        sys.settrace(previous_trace)

    assert set(records) == {(1, 19), (0, 18), (0, 6), (2, 20)}
    # The inherited physical replay certifies P_Z^-=0 on this fixture.
    added_persistent = 0
    for (early, late), values in records.items():
        n, cold, Z, Q, K, identity, column, dot, check_zero, f, lam, Kv, eta, phi, weights = values
        u = cold[late]-cold[early]
        parts = [u[i, 0] for i in range(n)]
        phi_gap = column([phi(0, late, i)-phi(0, early, i) for i in range(n)])
        velocity = (K*phi_gap-u)/2
        energy = -dot(u, velocity)
        displacement_weight = []
        for height in parts:
            scaled_square = n*height*height
            cap = (one+scaled_square+abs(one-scaled_square))/2
            displacement_weight.append(one/cap)
        assert (one-sum((w*h*h for w, h in zip(displacement_weight, parts, strict=True)), zero)).lower() > -tolerance
        negative = Q*u
        added_energy = sum((displacement_weight[i]*negative[i, 0]*negative[i, 0] for i in range(n)), zero)
        assert (4*energy+2-added_energy).lower() > 0
        enlarged = [(w+b+abs(w-b))/2 for w, b in zip(weights, displacement_weight, strict=True)]

        def gram(weight):
            diagonal = arb_mat([[weight[i] if i == j else zero for j in range(n)] for i in range(n)])
            return Q*diagonal*Q

        old_mass = lam*dot(f, (gram(weights)+lam*identity).solve(f))
        mass = lam*dot(f, (gram(enlarged)+lam*identity).solve(f))
        assert mass.upper() < old_mass.lower()
        usable = {i for i, weight in enumerate(enlarged) if weight.lower() > eta}
        old_usable = {i for i, weight in enumerate(weights) if weight.lower() > eta}
        assert old_usable.issubset(usable)
        for i, height in enumerate(parts):
            if (height*height).upper() < (one/(n*eta)).lower():
                assert i in usable
        added_persistent += len(usable.intersection(Z))

        trial = column([-Kv[i, 0] if i in usable else zero for i in range(n)])
        residual = f-Q*trial
        for item in (residual+Q*(Kv+trial)).entries():
            check_zero(item)
        penalty = lam*sum((trial[i, 0]*trial[i, 0]/enlarged[i] for i in usable), zero)
        assert (lam/eta-penalty).lower() > 0
        threshold_cost = dot(residual, residual)+penalty
        assert mass.upper() < threshold_cost.lower()

        smooth = column([-w*Kv[i, 0]/(w+lam) for i, w in enumerate(enlarged)])
        smooth_residual = f-Q*smooth
        smooth_penalty = lam*sum((smooth[i, 0]*smooth[i, 0]/w for i, w in enumerate(enlarged)), zero)
        smooth_cost = dot(smooth_residual, smooth_residual)+smooth_penalty
        smooth_upper = sum((lam*Kv[i, 0]*Kv[i, 0]/(w+lam) for i, w in enumerate(enlarged)), zero)
        assert mass.upper() < smooth_cost.lower() and smooth_cost.upper() < smooth_upper.lower()
        print("pair", (early, late), "old/new usable rows", len(old_usable), len(usable),
              "usable persistent rows", len(usable.intersection(Z)))
        for name, value in (("old mass", old_mass), ("new mass", mass), ("hard trial", threshold_cost),
                            ("soft trial", smooth_cost)):
            print(name, value.str(13))

    assert added_persistent > 0


if __name__ == "__main__":
    main()
