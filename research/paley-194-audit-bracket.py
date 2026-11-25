"""Round 194 audit: independent check of the smoothing brackets and of the 29^3 value.

The sign sequence comes from the audit's own field construction
(research/paley-194-audit-theta.py), not from research/paley-194-nsuniv-field.py.
smoothing.smoothing (repository tool) is used ONLY to propose two candidate spectra;
nothing below depends on its convergence.  For each side the candidate row is projected
on the allowed support, rounded to integers at scale 10^9 and checked by

  mode "arb"    term-by-term Arb sums of exact rationals' cosines (rigorous; no acb.dft);
  mode "float"  numpy rfft of the integer row with an absolute safety margin of 10^3 units
                at scale 10^9 (i.e. 10^-6); NOT rigorous, an independent arithmetic check.

Lower bounds L_+ <= theta_+, L_- <= theta_-; upper bounds n/L_-, n/L_+ (product identity).

Usage:  .venv/bin/python -B research/paley-194-audit-bracket.py ORDER TAU MODE [MAXSTEPS]
"""

import importlib.util
import json
import sys
import time
from fractions import Fraction
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import smoothing as S  # noqa: E402

_spec = importlib.util.spec_from_file_location("audit_theta", ROOT / "research" / "paley-194-audit-theta.py")
AT = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AT)

SCALE = 10**9


def integer_row(sign, side, spec):
    n = len(sign)
    row = np.fft.irfft(spec[:n // 2 + 1], n)
    row = row / row[0]
    half = [SCALE]
    for j in range(1, n // 2 + 1):
        if sign[j] == side:
            v = row[j] if 2 * j == n else (row[j] + row[n - j]) / 2
            half.append(int(round(SCALE * float(v))))
        else:
            half.append(0)
    return half  # a_0..a_{n/2}; a_{n-j} = a_j


def lower_float(n, half, margin=1000):
    full = np.array(half + half[-2:0:-1], dtype=np.float64)
    assert len(full) == n
    spec = np.fft.rfft(full).real
    m = max(0, int(np.ceil(-spec[1:].min())) + margin)
    total = sum(half) + sum(half[1:-1]) + m
    return max(Fraction(1), Fraction(total, SCALE + m))


def lower_arb(n, half, prec=160):
    from flint import arb, ctx, fmpq

    ctx.prec = prec
    cos = [arb(fmpq(2 * r, n)).cos_pi() for r in range(n)]
    support = [(j, a) for j, a in enumerate(half) if j > 0 and a != 0]
    worst = None
    for k in range(1, n // 2 + 1):
        acc = arb(SCALE)
        for j, a in support:
            w = a if 2 * j == n else 2 * a
            acc += w * cos[(j * k) % n]
        lo = acc.lower()
        if worst is None or lo < worst:
            worst = lo
    m = max(0, -int(worst.floor().unique_fmpz()))
    total = sum(half) + sum(half[1:-1]) + m
    return max(Fraction(1), Fraction(total, SCALE + m))


def main():
    order, tau, mode = sys.argv[1], float(sys.argv[2]), sys.argv[3]
    max_steps = int(sys.argv[4]) if len(sys.argv) > 4 else 200000
    t0 = time.time()
    p, k = AT.parse(order)
    q, n, f, g, s = AT.sign_sequence(p, k)
    t_field = time.time() - t0
    vector, metrics = S.smoothing(s, tau, 1e-10, max_steps)
    weights = np.full(n, 4 * tau / n)
    weights[0] = 4
    total = np.sqrt(vector ** 2 + weights)
    lows = {}
    for side, spec in ((1, (total + vector) / 2), (-1, (total - vector) / 2)):
        half = integer_row(s, side, spec)
        lows[side] = lower_arb(n, half) if mode == "arb" else lower_float(n, half)
    lo_p, lo_m = lows[1], lows[-1]
    up_p = Fraction(n) / lo_m
    out = {"order": order, "q": q, "n": n, "tau": tau, "mode": mode, "modulus_low_first": f,
           "steps": metrics[-1], "residual": metrics[-2],
           "plus_lower": float(lo_p), "plus_upper": float(up_p),
           "minus_lower": float(lo_m), "minus_upper": float(Fraction(n) / lo_p),
           "width_plus": float(up_p - lo_p), "theta_tau": float(lo_p) * tau,
           "delta_lower": float(lo_p) - sqrt(n), "delta_upper": float(up_p) - sqrt(n),
           "plus_lower_exact": f"{lo_p.numerator}/{lo_p.denominator}",
           "plus_upper_exact": f"{up_p.numerator}/{up_p.denominator}",
           "seconds_field": round(t_field, 1), "seconds": round(time.time() - t0, 1)}
    print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
