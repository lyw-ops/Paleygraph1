import json, math, runpy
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
    h = 4 * domain["window"](n)
    t = arb(1) / (2 * h)
    kappa = (1 - t) / (1 + t)
    for sign in (-1, 1):
        op = [sign * kappa * value for value in symbol]
        op_float = np.asarray([float(value) for value in op[:n//2+1]])
        trial = np.zeros(n)
        for _ in range(65 * h):
            activation = abs(trial)
            activation[0] = math.hypot(2, trial[0])
            trial = irfft(op_float * rfft(activation), n=n)
        z = [helpers["certified_dyadic"](value) for value in trial]
        f = [abs(value) for value in z]
        f[0] = (4 + z[0]**2).sqrt()
        kz = helpers["certified_multiplier"](op, f)
        r = (sum((a-b)**2 for a,b in zip(kz,z)).sqrt() / (1-kappa)).upper()
        enclosed = [value + arb(0,r) for value in z]
        root = enclosed[0]
        scale = 2 / ((4 + root**2).sqrt() + root)
        d = [scale * (abs(value) - value) / 2 for value in enclosed[1:]]
        moment = n * arb(n).sqrt() * sum((value * value) * (value * value) * value for value in d)
        assert moment.lower() > 0
        q = p**degree
        answers[q, sign] = moment
        print(json.dumps(dict(q=q, sign=sign, h=h, fixed_point_radius=str(r),
                              normalized_fifth=str(moment))), flush=True)

for q, p in ((31**2, 1009), (103**2, 10193)):
    assert answers[q,-1].lower() > 300000
    assert all(answers[entry].upper() < 160 for entry in ((q,1), (p,-1), (p,1)))

