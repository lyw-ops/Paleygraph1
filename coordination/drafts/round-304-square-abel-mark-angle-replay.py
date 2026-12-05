from math import log, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path.cwd() / "python"))
from square_control import square_field_sign

def binary64_replay():
    for r in (31, 103, 317, 1009):
        symbol = square_field_sign(r)
        n = len(symbol)
        T = 1
        while T**3 < n:
            T += 1
        b = 4*T
        x = np.zeros(n)
        half = symbol[:n//2+1]
        rho = (b-1)/b
        weight = 1/b
        mean = second = max_energy = 0.
        for t in range(20*b):
            angle = np.arcsinh(x[0]/2)
            mean += weight*angle
            second += weight*angle**2
            if t <= b:
                max_energy = max(max_energy,np.dot(x,x))
            phi = abs(x)
            phi[0] = np.hypot(x[0],2)
            x = (x + irfft(half*rfft(phi), n=n))/2
            weight *= rho
        print(f"{r}^2 T={T} b={b}: Mark={mean:.9f}, equilibrium={log((r-1)/sqrt(n)):.9f}, variance={second-mean**2:.9f}, M_b/sqrt(T)={max_energy/sqrt(T):.3f}", flush=True)


def interval_replay():
    from flint import acb, arb, ctx

    ctx.prec = 160
    r, b = 31, 32
    symbol = [int(s) for s in square_field_sign(r)]
    n = len(symbol)
    count = 40*b
    rho = arb(b-1)/b
    weight = arb(1)/b
    root_n = arb(n).sqrt()
    radius = arb(0)
    row = [arb(0)]*n
    mean = arb(0)
    second = arb(0)
    for _ in range(count):
        angle = ((row[0]+arb(0, radius))/2).asinh()
        mean += weight*angle
        second += weight*angle**2

        phi = [abs(x) for x in row]
        phi[0] = (row[0]**2+4).sqrt()
        image = acb.dft([sign*z for sign,z in zip(symbol, acb.dft(phi))], inverse=True)
        next_row = [(x+z.real)/2 for x,z in zip(row, image)]
        radius = (radius + root_n*max(x.rad() for x in next_row)).upper()
        row = [x.mid() for x in next_row]
        weight *= rho

    tail_squared_scale = arb(count+b-1)/2
    tail_mass = rho**count
    mean += arb(0, (tail_mass*tail_squared_scale.sqrt()).upper())
    second += arb(0, (tail_mass*tail_squared_scale).upper())
    variance = second - mean**2
    distance = (arb(r-1)/root_n).log() - mean
    assert arb("0.08452381") < mean < arb("0.08452383")
    assert arb("0.00591858") < variance < arb("0.00591861")
    assert distance > arb("0.2297")
    print("31^2 true Abel 160-bit mean", mean.str(22))
    print("31^2 true Abel 160-bit variance", variance.str(22))
    print("31^2 true Abel 160-bit distance from equilibrium", distance.str(22))


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Replay the square Abel angle controls")
    parser.add_argument("--interval", action="store_true", help="enclose the true infinite Abel value at 31 squared")
    args = parser.parse_args()
    if args.interval:
        interval_replay()
    else:
        binary64_replay()
