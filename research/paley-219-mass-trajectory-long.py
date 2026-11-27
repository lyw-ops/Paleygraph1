"""Independent fixed-size, long-time check on the smallest four primes."""
import csv
from math import hypot, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import rfft, irfft

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from theta import paley_sign


def main():
    with (HERE/'paley-219-mass-trajectory-long.csv').open('w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(('p','n','t','energy','negative','ymin','ymax','g','partial','step'))
        for p in (1009,1013,1021,1033):
            sign = paley_sign(p)
            n = len(sign)
            T = next(k for k in range(1,n+1) if k**3>=n)
            half = sign[:n//2+1]
            z = np.zeros(n)
            sample = {4*T,16*T,*(2**k for k in range(8,18))}
            partial = 0.0
            for t in range(max(sample)+1):
                act = np.abs(z)
                act[0] = hypot(z[0],2)
                g = float(act.sum())/(2*sqrt(n))
                nxt = 0.5*(z+irfft(half*rfft(act),n))
                if t in sample:
                    delta = nxt-z
                    neg = np.minimum(z[1:],0)
                    writer.writerow((p,n,t,z@z,neg@neg,sqrt(n)*min(z[1:]),
                                     sqrt(n)*max(z[1:]),g,partial,delta@delta))
                partial += (1-g)*(1+g)
                z = nxt


if __name__ == '__main__':
    main()
