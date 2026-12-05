import json
import math
import runpy
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.fft import irfft, rfft

path = Path("coordination/drafts/round-305-strict-sector-replay/check.py")
helpers = {"__name__": "strict_sector"}
exec(compile(path.read_text().split("\nparser = argparse.ArgumentParser", 1)[0],
             str(path), "exec"), helpers)
domain = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
exact_domain = runpy.run_path("research/paley-303-abel-sign-cone-check.py")
ctx.prec = 160

answers = {}
for p, degree in ((31, 2), (1009, 1), (103, 2), (10193, 1)):
    symbol = exact_domain["field_symbol"](p, degree)
    n = len(symbol)
    T = domain["window"](n)
    h = 4 * T * T
    t = arb(1) / (2 * h)
    kappa = (1 - t) / (1 + t)
    op = [-kappa * value for value in symbol]
    op_float = np.asarray([float(value) for value in op[:n//2+1]])
    trial = np.zeros(n)
    for step in range(65 * h):
        activation = abs(trial)
        activation[0] = math.hypot(2, trial[0])
        proposed = irfft(op_float * rfft(activation), n=n)
        if step % 64 == 0 and np.linalg.norm(proposed - trial) < 2e-13:
            break
        trial = proposed

    z = [helpers["certified_dyadic"](value) for value in trial]
    f = [abs(value) for value in z]
    f[0] = (4 + z[0] * z[0]).sqrt()
    kz = helpers["certified_multiplier"](op, f)
    radius = (sum((a-b)**2 for a,b in zip(kz,z)).sqrt() / (1-kappa)).upper()
    enclosed = [value + arb(0,radius) for value in z]
    root = enclosed[0]
    scale = 2 / ((4 + root * root).sqrt() + root)
    q = p**degree

    # V belongs to the negative problem; reflect it using exact even activation.
    duals = {
        -1: [scale * (abs(value) - value) / 2 for value in enclosed[1:]],
        1: [(abs(value) + value) / (2 * scale) for value in enclosed[1:]],
    }
    for sign, dual in duals.items():
        energy = sum(value * value for value in dual) / arb(T).sqrt()
        answers[q, sign] = energy
        print(json.dumps(dict(q=q, sign=sign, h=h, b=4*T, steps=step,
                              fixed_point_radius=str(radius),
                              normalized_dual_energy=str(energy))), flush=True)

for q, p in ((31**2, 1009), (103**2, 10193)):
    assert answers[q,-1].lower() > 16
    assert all(answers[entry].upper() < 1 for entry in ((q,1), (p,-1), (p,1)))
