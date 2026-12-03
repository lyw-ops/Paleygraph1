"""Replay the two-sided temporal cut on the unchanged p=181 aligned source."""

from contextlib import redirect_stdout
from inspect import getsourcelines
from io import StringIO
from runpy import run_path
import sys

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, tolerance = arb(0), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    prior = run_path("coordination/drafts/round-295-joint-cold-aligned-source-check.py")
    replay = prior["main"]
    lines, start = getsourcelines(replay)
    capture_line, = [start + i + 1 for i, line in enumerate(lines)
                     if line.strip() == "k = kernel(adjoint)"]
    records = {}
    cold = None

    def on_line(frame, event, arg):
        nonlocal cold
        if event == "line" and frame.f_lineno == capture_line and frame.f_locals["sign"] == 1:
            loc = frame.f_locals
            cold = loc["cold"]
            records[loc["s"]] = tuple(loc[key] for key in ("h", "residuals", "k", "keep", "slopes"))
        return on_line

    def trace(frame, event, arg):
        if event == "call" and frame.f_code is replay.__code__:
            return on_line

    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        with redirect_stdout(StringIO()):
            replay()
    finally:
        sys.settrace(previous_trace)

    stop, n = len(records), len(cold[0])
    assert (stop, n, sorted(records)) == (18, 90, list(range(18)))
    above, check_zero = (base[key] for key in ("above", "zero"))
    radius, lower = 1, 2
    upper = stop-2*radius
    height_checks = recent_sources = persistent = 0
    full = other = retained = recent = recent_abs = energy = damping = zero
    for s, (h, residual, readout, keep, slope) in sorted(records.items()):
        for i in range(1, n):
            term = residual[i]*readout[i]/2
            full += term
            if not keep[i] or not lower <= s < upper:
                other += term
                continue

            visits = range(s-radius, s+radius+1)
            sign_stable = all(above(cold[t][i], zero) for t in visits)
            if sign_stable:
                retained += term
                persistent += 1
                continue

            recent_sources += 1
            recent += term
            recent_abs += abs(term)
            energy += cold[s][i]*h[i]
            damping += (1-slope[i]*slope[i])*readout[i]*readout[i]

    for s in range(lower, upper):
        left, right = s-2*radius, s+2*radius
        for i in range(1, n):
            y = cold[s][i]
            visits = range(s-radius, s+radius+1)
            if not above(y, zero) or all(above(cold[t][i], zero) for t in visits):
                continue
            opposite = -cold[left][i]*cold[right][i]
            products = opposite if above(opposite, zero) else zero
            squared = zero
            for v in range(left, right-1):
                difference = cold[v+2][i]-2*cold[v+1][i]+cold[v][i]
                squared += difference*difference
            bound = 4*products + 16*(2*radius)**3*squared
            assert (y*y-bound).upper() < tolerance
            height_checks += 1

    assert 0 < recent_sources <= height_checks and persistent > 0
    check_zero(full-other-retained-recent)
    cauchy = (energy*damping).sqrt()
    assert recent_abs.upper() < cauchy.lower()
    print("recent positive heights checked", height_checks)
    print("removed aligned recent and persistent site-times", recent_sources, persistent)
    for name, value in (("full joint work", full), ("other deletions", other), ("recent signed", recent),
                        ("recent absolute", recent_abs), ("weighted bound", cauchy), ("persistent", retained)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
