"""R256 double-precision prime replay, split rows, and tilted reflection control."""
import argparse
from math import ceil, isqrt, log, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import dct

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from theta import paley_sign


def window(n):
    t = round(n ** (1 / 3))
    t += t**3 < n
    assert (t-1)**3 < n <= t**3
    return t, isqrt(t), 4*t


def prime(p, split=False, bands=True, eta=.005):
    n = (p-1)//2
    T, a, b = window(n)
    s = sqrt(n)
    c = paley_sign(p)[:n//2+1]
    mult = np.full(c.size, 2)
    mult[[0, -1]] = 1
    def kernel(x):
        return dct(c*dct(x, type=1), type=1)/n
    def dot(x, y):
        return (mult*x)@y
    mark = np.zeros(c.size)
    mark[0] = 1.
    k = kernel(mark)
    width = np.full(c.size, 2/sqrt(n*T))
    width[0] = 2.
    cold = np.zeros(c.size)
    warm = cold.copy()
    occupation = cold.copy()
    blocks = np.array_split(np.arange(a+1, b), ceil(log(2+T)))
    ends = {int(block[-1]) for block in blocks}
    # Each band and whole-block flag can be accumulated before S is known.
    lows = (.05, .1, .2)
    counts = np.zeros((3, c.size), dtype=int)
    weighted_counts = counts.copy()
    plus_bad, minus_bad = [], []
    bad_p = np.zeros(c.size, dtype=bool)
    bad_m = bad_p.copy()
    states = {}
    for t in range(b):
        phi = np.hypot(warm, width)
        plus, minus = (phi+warm)/2, (phi-warm)/2
        if t == a:
            start = cold.copy()
        if a < t:
            occupation += plus
            if bands:
                normalized = plus*s
                for idx, u in enumerate(lows):
                    use = (u <= normalized) & (normalized <= 10)
                    counts[idx] += use
                    if minus[0] <= 2:
                        weighted_counts[idx] += use
            bad_p |= plus > T**.125*width/2
            bad_m |= minus > T**.125*width/2
            if t in ends:
                plus_bad.append(bad_p.copy())
                minus_bad.append(bad_m.copy())
                bad_p.fill(False)
                bad_m.fill(False)
            if split:
                states[t] = warm.copy()
        warm = (warm+kernel(phi))/2
        cold = (cold+kernel(np.hypot(cold, 2*mark)))/2
    hinge = np.maximum(-cold-abs(start)-occupation-eta*(b-a)/s, 0)
    hinge[0] = 0.
    S = hinge > 0
    bad = [sum(mult@(S & mask) for mask in masks) for masks in
           (plus_bad, [x & y for x, y in zip(plus_bad, minus_bad)])]
    if bands:
        print(p, T, mult@S, f'{dot(cold,cold)/sqrt(T):.8g}',
              f'{dot(S,occupation)/T:.8g}', *(counts@(mult*S)),
              *(f'{v:.8g}' for v in sqrt(T)*(weighted_counts@(mult*S*k*k))),
              *bad, flush=True)
    if split:
        H = sqrt(dot(hinge, hinge))
        v = hinge/H if H else hinge
        source_error = observation = weak = weak_sq = 0.
        original_source = original_bulk = prefix = 0.
        coupling_error = 0.
        mixed = 0
        # For a block, propagate to its end through the true suffix first.
        # Each restricted terminal row is a restriction of v at time b.
        for block, bp, bm in zip(blocks, plus_bad, minus_bad):
            pos = np.maximum.reduce([(np.hypot(states[t], width)+states[t])/2 for t in block])
            neg = np.maximum.reduce([(np.hypot(states[t], width)-states[t])/2 for t in block])
            assign = pos <= neg
            mixed += int(np.any(S & assign) and np.any(S & ~assign))
            parts = [v, v*assign, v*~assign]
            pieces = []
            for idx, piece in enumerate(parts):
                row = piece-dot(piece,np.ones_like(piece))/n
                src = 0.
                for t in range(b-1, int(block[0])-1, -1):
                    z = states[t]
                    phi = np.hypot(z,width)
                    h = kernel(row)
                    eps = width/phi
                    slope_h = z/phi*h
                    mean = (mult@slope_h)/n
                    prev = (row+slope_h-mean)/2
                    if t <= block[-1]:
                        src += eps[0]*h[0]
                        if idx == 0:
                            original_bulk += (mult[1:] * width[1:] * eps[1:])@h[1:]/2
                            if t == a+1:
                                prefix = dot(states[t], prev)
                        if idx:
                            sign = 1 if idx == 1 else -1
                            act = (phi+sign*z)/2
                            q = (phi[0]-sign*z[0])/2
                            weak_sites = S & ~(bp if sign == 1 else bm)
                            L = eps*h
                            coeff = sign*2*k*q*act/width
                            weak += mult@(abs(L*coeff)*weak_sites)
                            weak_sq += mult@(coeff**2*weak_sites)
                            observation += dot(L,L)
                            delta = row-prev
                            abel = q*(2*(dot(k,delta)-sign*delta[0])+sign*mean)
                            pair = 2*sign*q*dot(k,act/phi*h)
                            coupling_error = max(coupling_error, abs(pair+abel-eps[0]*h[0]))
                    row = prev
                pieces.append(src)
            original_source += pieces[0]
            source_error = max(source_error, abs(pieces[0]-sum(pieces[1:])))
        telescope = abs(dot(warm, v)-prefix-original_bulk-original_source)
        credit = dot(occupation, v)
        threshold = eta*(b-a)*(mult@v)/s
        assert abs(H + dot(cold, v) + dot(abs(start), v) + credit + threshold) < 2e-9
        assert telescope < 2e-9
        suffix = np.zeros_like(warm)
        max_violation = 0.
        good = S & (abs(warm-cold) <= eta*(b-a)/(2*s))
        for t in reversed(range(a+1, b)):
            z = states[t]
            phi = np.hypot(z, width)
            suffix += phi
            positive_sector = (suffix + kernel(suffix) - (mult@suffix)/n)/2
            rhs = -eta*(b-a)/(2*s) - (mult@suffix)/(2*n) - z - abs(start)
            # Restore the exact earlier-time credit from the running sum.
            if t == b-1:
                earlier = occupation.copy()
            earlier -= (phi+z)/2
            if np.any(good):
                max_violation = max(max_violation, np.max((positive_sector-rhs+earlier)[good]))
        assert max_violation < 2e-9
        assert source_error < 2e-9 and coupling_error < 2e-9
        assert observation <= 2*len(blocks)+1e-9
        assert weak <= sqrt(weak_sq*observation)+1e-9
        print('split', p, 'mixed_blocks', mixed, 'linearity', f'{source_error:.2g}', 'marked', f'{coupling_error:.2g}',
              'telescope', f'{telescope:.2g}', 'loss', f'{observation:.6g}',
              'weak_abs', f'{weak:.6g}', 'suffix_excess', f'{max_violation:.2g}', flush=True)
    return bad


def control(m):
    n = 2*m*m
    T, a, b = window(n)
    counts = np.array([1, m-1, m, n//2-m, n//2-m])
    sizes = np.sqrt(counts)
    j = sizes/sqrt(n)
    aa = np.array([1,1,0,0,0])
    bb = np.array([0,0,1,0,0])
    root = np.array([1,0,0,0,0])
    V = (aa-m/n)*sizes/sqrt(m*(1-m/n))
    N = (bb-m/(n-m)*(1-aa))*sizes
    N /= np.linalg.norm(N)
    U = (root-aa/m)*sizes/sqrt(1-1/m)
    W = np.array([0,0,0,1,-1])*sizes/sqrt(n-2*m)
    angle = -.6/sqrt(m)
    D = np.cos(angle)*N - np.sin(angle)*U
    R = np.cos(angle)*U + np.sin(angle)*N
    K = (np.cos(1/T)*(np.outer(V,V)-np.outer(D,D))
         - np.sin(1/T)*(np.outer(V,D)+np.outer(D,V))
         + np.outer(R,W)+np.outer(W,R))
    np.testing.assert_allclose(K@K, np.eye(5)-np.outer(j,j), atol=3e-14)
    width = 2*sizes/sqrt(n*T)
    width[0] = 2
    cold = np.zeros(5)
    warm = cold.copy()
    occ = cold.copy()
    cells = 0
    for t in range(b):
        phi = np.hypot(warm,width)
        plus = (phi+warm)/2
        if t == a:
            start = cold.copy()
        if a < t:
            occ += plus
            cells += int(.05 <= plus[2]/j[2] <= .16 and (phi[0]-warm[0])/2 <= 2)
        warm = (warm+K@phi)/2
        cold = (cold+K@np.hypot(cold,2*root))/2
    hinge = np.maximum(-cold-abs(start)-occ-.005*(b-a)*j,0)
    hinge[0] = 0
    B = int(hinge[2] > 0)
    print('control', m, T, f'{cold@cold/sqrt(T):.7f}', B, f'{(sizes*(hinge>0))@occ/T:.7f}',
          f'{cells/T:.7f}', f'{sqrt(T)*cells*K[2,0]**2*B:.7f}',
          f'{m*cold[2]/sizes[2]/T:.7f}', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--primes', type=int, nargs='*', default=[])
    parser.add_argument('--split', action='store_true')
    parser.add_argument('--scan', type=int)
    parser.add_argument('--controls', type=int, nargs='*', default=[])
    parser.add_argument('--eta', type=float, default=.005)
    args = parser.parse_args()
    for p in args.primes:
        prime(p, split=args.split, eta=args.eta)
    if args.scan:
        primes = [p for p in range(5,args.scan+1,4)
                  if all(p%k for k in range(2,isqrt(p)+1))]
        bad = np.sum([prime(p, bands=False, eta=args.eta) for p in primes], axis=0)
        print('scan', len(primes), *bad)
    for m in args.controls:
        control(m)
