"""Replay the mixed hard-to-soft value comparison from the Paley checkout."""
import argparse
import json
import math
from pathlib import Path
import runpy

import numpy as np
from flint import arb, ctx
from scipy.fft import irfft, rfft

source = Path("coordination/drafts/round-305-strict-sector-replay/check.py")
helpers = {"__name__": "strict_sector"}
exec(compile(source.read_text().split("\nparser = argparse.ArgumentParser", 1)[0],
             str(source), "exec"), helpers)
domain = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
interval_domain = runpy.run_path("research/paley-303-abel-sign-cone-check.py")
ctx.prec = 160


def fixed_point_capacity(symbol, h, outward):
    n = len(symbol)
    penalty = arb(1) / (2*h)
    contraction = (1-penalty) / (1+penalty)
    multiplier = np.asarray([float(contraction)*value for value in symbol[: n//2+1]])
    row = np.zeros(n)
    for _ in range(120*h):
        activation = abs(row)
        activation[0] = math.hypot(2, row[0])
        row = irfft(multiplier*rfft(activation), n=n)
    if not outward:
        return 4/(math.hypot(2,row[0])+row[0])**2

    trial = [helpers["certified_dyadic"](value) for value in row]
    activation = [abs(value) for value in trial]
    activation[0] = (4+trial[0]**2).sqrt()
    image = helpers["certified_multiplier"]([contraction*s for s in symbol], activation)
    distance = (sum((a-b)**2 for a,b in zip(trial,image)).sqrt() / (1-contraction)).upper()
    root = trial[0]+arb(0,distance)
    return 4/((4+root**2).sqrt()+root)**2


def replay(p, degree, outward):
    if outward:
        symbol = [-a for a in interval_domain["field_symbol"](p,degree)]
    else:
        kind = "prime" if degree == 1 else "square"
        symbol = [-int(a) for a in domain[kind+"_symbol"](p)]
    n = len(symbol)
    T = domain["window"](n)
    L = arb(T+2).log()/2
    h = int((2*arb(T)**(arb(9)/10)).ceil().unique_fmpz())
    inverse = h*(np.array(symbol[: n//2+1]) > 0)
    inverse[0] = 1
    depth = 4096 if h > 6 else 2048
    multiplier, lower, upper = helpers["propose"](inverse,2*h,n,depth)
    if outward:
        lower,outer_upper = helpers["hard_interval"](symbol,2*h,multiplier)
        upper=outer_upper
    if degree == 2:
        if outward:
            closed = (2*arb(p-1)/(p+1)+(2/arb(h))*(arb(p-1)/(p+1))**2)
            assert lower.lower() <= closed.upper() and closed.lower() <= upper.upper()
        else:
            closed = 2*(p-1)/(p+1)+2*((p-1)/(p+1))**2/h
            assert lower-1e-10 <= closed <= upper+1e-10
    soft = fixed_point_capacity(symbol,h,outward)
    gap = lower-soft,upper-soft
    scale = arb(T)**(arb(3)/2)/h if outward else T**1.5/h
    print(json.dumps({
        "field": p**degree, "h":h, "outward":outward,
        "hard_lower":str(lower), "hard_upper":str(upper), "soft":str(soft),
        "gap_lower":str(gap[0]), "gap_upper":str(gap[1]),
        "scaled_gap_lower":str(gap[0]*scale), "scaled_gap_upper":str(gap[1]*scale),
    }),flush=True)
    return gap


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--medium",action="store_true")
args=parser.parse_args()
if args.medium:
    for case in ((100049,1),(317,2)):
        replay(*case,False)
else:
    for p,r in ((1009,31),(10193,103)):
        prime = replay(p,1,True)
        square = replay(r,2,True)
        assert prime[0].lower()>0
        assert prime[1].upper()<square[0].lower()
