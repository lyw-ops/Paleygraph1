"""Outward enclosures of the two square controls using the exact cold start."""

import json
import sys
from pathlib import Path

from flint import acb, arb, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from square_control import square_field_sign


def millionths(value):
    scaled = value * 10**6
    lo = int(scaled.lower().floor().unique_fmpz())
    hi = int(scaled.upper().ceil().unique_fmpz())
    if hi - lo > 2:
        raise ArithmeticError("enclosure too wide")
    return [lo, hi]


def measure(base):
    # This routine constructs the sign via integer operations in F_(base^2).
    symbol = [int(entry) for entry in square_field_sign(base)]
    n = len(symbol)
    assert symbol[0] == 0 and symbol[1:] == symbol[:0:-1]
    T = 1
    while T**3 < n:
        T += 1
    b = 4 * T
    ctx.prec = max(512, 2 * b * (n.bit_length() + 4))
    zero = arb(0)
    x = [zero] * n
    work = {1: zero, -1: zero}
    for _ in range(b):
        phi = [abs(entry) for entry in x]
        phi[0] = (4 + x[0]**2).sqrt()
        freq = [s * z for s, z in zip(symbol, acb.dft(phi), strict=True)]
        h = [z.real for z in acb.dft(freq, inverse=True)]
        y = [(old + incoming) / 2 for old, incoming in zip(x, h, strict=True)]
        for side in (1, -1):
            # Continuous formula avoids having to decide the sign at a tie.
            amount = sum(((-side * new).max(zero) * (side * (old - incoming))
                          for new, old, incoming in zip(y[1:], x[1:], h[1:], strict=True)), zero)
            work[side] += amount.max(zero)
        x = y
    for side in (1, -1):
        N = sum(((-side * entry).max(zero)**2 for entry in x[1:]), zero)
        print(json.dumps(dict(base=base, T=T, side=side, precision=ctx.prec,
                              work_scaled_millionths=millionths(work[side] / arb(T).sqrt()),
                              N_scaled_millionths=millionths(N / arb(T).sqrt()))), flush=True)


if __name__ == "__main__":
    for value in sys.argv[1:]:
        measure(int(value))
