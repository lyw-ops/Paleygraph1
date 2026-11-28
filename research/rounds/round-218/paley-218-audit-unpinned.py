"""Round 218 audit: the two unprinted columns of the negative-spectrum draft's table.

Recomputes, with the audit's own orbit code, av_h((E-U)_+)/m ("unpinned repair
mean") and av_h(E_+)/m at the two primes of the draft's table, where
h = L_+(0) = 1 + (n-2)/(sqrt(p)+1) and av_h is the mean of the h largest
values with a fractional weight on the last rank.  Floating point only.
"""
import importlib.util
from math import floor, sqrt
from pathlib import Path
import sys

import numpy as np

spec = importlib.util.spec_from_file_location("audit", Path(__file__).with_name("paley-218-audit-recompute.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def av(x, h):
    s = np.sort(x)[::-1]
    k = floor(h)
    return (s[:k].sum() + (h - k) * s[k]) / h


for p in map(int, sys.argv[1:]):
    pos, chi, sign = audit.prime_setup(p)
    model = audit.fft_model(sign, 1)
    n = model.n
    T, a, b = audit.window(n)
    d, rt = b - a, sqrt(n)
    P = audit.run_orbit(model, 1.0 / T, a, b)
    E = rt / (2 * d) * (model.apply(P["zb"] - P["za"]) + P["phib"] - P["phia"])
    U = rt / d * P["usum"]
    m = float((U - E)[0] / rt)
    h = 1 + (n - 2) / (sqrt(p) + 1)
    print(f"p={p} n={n} h={h:.6f} m={m:.10f} av_h((E-U)_+)/m={av(np.maximum(E - U, 0), h) / m:.8f} "
          f"av_h(E_+)/m={av(np.maximum(E, 0), h) / m:.8f} min U={U.min():.3e}")
