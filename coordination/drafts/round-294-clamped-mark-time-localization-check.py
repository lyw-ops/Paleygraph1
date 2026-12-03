"""Check time-block approximation on the unchanged p=181 clamped replay."""

from contextlib import redirect_stdout
from inspect import getsourcelines
from io import StringIO
from runpy import run_path
import sys

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero = arb(0)
    tolerance = arb("1e-50")
    fixture = run_path("coordination/drafts/round-294-one-clamped-mark-readout-check.py")
    replay = fixture["replay"]
    lines, start = getsourcelines(replay)
    readout_line, = [start + i + 1 for i, line in enumerate(lines)
                     if line.strip() == "k = kernel(adjoint)"]
    samples = {}

    def on_replay_line(frame, event, arg):
        if event == "line" and frame.f_lineno == readout_line:
            state = frame.f_locals
            s = state["s"]
            mark = state["cold"][s][0]
            samples[s] = ((mark * mark + 4).sqrt() / 2, state["k"][0])
        return on_replay_line

    def trace(frame, event, arg):
        if event == "call" and frame.f_code is replay.__code__:
            return on_replay_line

    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        with redirect_stdout(StringIO()):
            replay()
    finally:
        sys.settrace(previous_trace)

    def square_sum(values):
        return sum((x * x for x in values), zero)

    def check_zero(value):
        assert value.contains(0) and abs(value).upper() < tolerance

    assert sorted(samples) == list(range(18))
    cuts = (0, 2, 6, 10, 14, 18)
    exact = sum((g * k for g, k in samples.values()), zero)
    fitted = error = amplitude_error_sq = absolute_error = zero
    for left, right in zip(cuts[:-1], cuts[1:], strict=True):
        amplitudes, observations = zip(*(samples[s] for s in range(left, right)))
        size = right - left
        mean = sum(amplitudes, zero) / size
        residual = [g - mean for g in amplitudes]
        check_zero(sum(residual, zero))
        local_error_sq = square_sum(residual)
        increments = (b - a for a, b in zip(amplitudes[:-1], amplitudes[1:], strict=True))
        assert (size * size * square_sum(increments) - local_error_sq).lower() > 0
        products = [dg * k for dg, k in zip(residual, observations, strict=True)]
        fitted += mean * sum(observations, zero)
        error += sum(products, zero)
        absolute_error += sum(map(abs, products), zero)
        amplitude_error_sq += local_error_sq

    check_zero(exact - fitted - error)
    error_bound = (amplitude_error_sq * square_sum(k for _, k in samples.values())).sqrt()
    assert abs(error).upper() <= absolute_error.lower()
    assert absolute_error.upper() < error_bound.lower()
    for name, value in (("exact", exact), ("block means", fitted), ("signed error", error),
                        ("absolute product error", absolute_error), ("Cauchy bound", error_bound)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
