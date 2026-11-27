"""Round 219 zero-floor dynamics. Run from the repository root."""
import csv
from concurrent.futures import ThreadPoolExecutor
from math import sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft

HERE = Path(__file__).resolve().parent
PREFIX = HERE / "paley-219-mass-trajectory"
# Use the audit's independent field indexing and the roadmap's cell matrix.
AUDIT = runpy.run_path(str(HERE / "paley-218-audit-recompute.py"))
ETAS = (0.005, 0.02, 0.05, 0.1)
PROBS = (0.01, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99)


def cyclic(sign):
    """Return K on even inputs, represented on 0,...,h for n=2h.

    With endpoint input weights 1/2, K is Toeplitz(c[abs(i-j)]) plus
    Hankel(c[i+j]). Reflect the input about h/2 for the latter. Its
    Toeplitz column is c[h-abs(i-j)]. Embed both in one smooth FFT and
    obtain the spectrum of the reversed input by conjugation and a phase.
    """
    n = len(sign)
    h = n // 2
    assert n == 2*h and np.array_equal(sign[1:], sign[:0:-1])
    column = fft.irfft(sign[:h+1].astype(float), n)[:h+1].copy()
    length = fft.next_fast_len(n+1, real=True)

    def spectrum(c):
        padded = np.zeros(length)
        padded[:h+1] = c
        padded[-h:] = c[:0:-1]
        return fft.rfft(padded).real.copy()

    direct = spectrum(column)
    freq = np.arange(length//2+1, dtype=np.int64)
    flip = spectrum(column[::-1]) * np.exp((-2j*np.pi/length) * ((freq*h) % length))
    def apply(x):
        padded = np.zeros(length)
        padded[:h+1] = x
        padded[0] *= 0.5
        padded[h] *= 0.5
        transformed = fft.rfft(padded, overwrite_x=True)
        second = transformed.conj()
        second *= flip
        transformed *= direct
        transformed += second
        return fft.irfft(transformed, length, overwrite_x=True)[:h+1]

    mult = np.full(h+1, 2.0)
    mult[[0, -1]] = 1
    rng = np.random.default_rng(n)
    x = rng.standard_normal(h+1)
    full = np.r_[x,x[-2:0:-1]]
    reference = fft.irfft(fft.rfft(full)*sign[:h+1], n)
    err = float(np.max(np.abs(reference[:h+1]-apply(x))))
    assert err < 1e-10
    return mult, apply, err


def weighted_quantiles(x, mult):
    order = np.argsort(x)
    cum = np.cumsum(mult[order], dtype=np.int64)
    # Type 7, identical to linear interpolation on all n-1 physical entries.
    rank = (cum[-1]-1)*np.array(PROBS)
    low = np.floor(rank).astype(np.int64)
    high = np.ceil(rank).astype(np.int64)
    left = x[order[np.searchsorted(cum, low+1)]]
    right = x[order[np.searchsorted(cum, high+1)]]
    return left+(rank-low)*(right-left)


def experiment(job):
    kind, order = job
    if kind == 'walsh':
        model = AUDIT['walsh_cells'](order)
        mult, apply, err = model.mult, model.apply, 0.0
    else:
        sign = (AUDIT['prime_setup'](order)[2] if kind == 'prime'
                else AUDIT['square_setup'](order))
        mult, apply, err = cyclic(sign)
    n = int(mult.sum())
    T, a, b = AUDIT['window'](n)
    d = b - a
    q = 2*n+1
    assert q <= 32_000_000
    y = np.zeros(len(mult))
    trajectory, distributions, endpoints = [], [], []
    weights = mult[1:]
    S = step_sum = 0.0
    max_tel = 0.0
    # Every iteration is measured, including the step out of the last state.
    for t in range(16*T+1):
        if n > 4_000_000 and t in (T,4*T,8*T,12*T):
            print(kind, order, t, "of", 16*T, flush=True)
        act = np.abs(y)
        act[0] = np.hypot(y[0],2*sqrt(n))
        g = float(mult @ act)/(2*n)
        deficit = (1-g)*(1+g)
        new = apply(act)
        new += y
        new *= 0.5
        delta = new-y
        step = float(mult @ (delta*delta))/n
        bulk = y[1:]
        neg = np.minimum(bulk,0)
        energy = float(mult @ (y*y))/n
        eneg = float(weights @ (neg*neg))/n
        epos = float(weights @ (np.maximum(bulk,0)**2))/n if kind=='square' else None
        minimum, maximum = float(bulk.min()),float(bulk.max())
        max_tel = max(max_tel,abs(energy-2*S+step_sum))
        keys = (t in {0,1,2,4,8,16,32,T,2*T,4*T,8*T,16*T})
        for side in ((1,-1) if kind=='square' else (1,)):
            info = dict(kind=kind,order=order,side=side,n=n,T=T,t=t)
            lo,hi = (minimum,maximum) if side==1 else (-maximum,-minimum)
            trajectory.append(dict(**info,g=g,deficit=deficit,energy=energy,
                                   negative=eneg if side==1 else epos,step=step,
                                   ymin=lo,ymax=hi,partial=S,step_sum=step_sum))
            if keys:
                v = side*bulk
                quant = weighted_quantiles(v,weights)
                v2 = v*v
                moments = [weights @ u/(n-1) for u in (v,v2,v2*v,v2*v2)]
                distributions.append(dict(**info,**dict(zip([f'q{p}' for p in PROBS],quant)),
                                          **dict(zip(['m1','m2','m3','m4'],moments))))
            if t==b:
                v = side*bulk
                endpoint = dict(**info,root=float(side*y[0]),
                                y0_l2=sqrt(float(weights @ (v*v))/n),
                                y0_mean_abs=float(weights @ np.abs(v))/(n-1),
                                y0_neg_max_over_d=max(0,-lo)/d,
                                y0_pos_max_over_d=max(0,hi)/d)
                for eta in ETAS:
                    hinge = np.maximum(-v-eta*d,0)
                    endpoint[f'Z{eta}'] = float(weights @ (hinge*hinge))
                endpoints.append(endpoint)
        S += deficit
        step_sum += step
        y = new
    for endpoint in endpoints:
        endpoint.update(kernel_check=err if kind!='walsh' else '',max_energy_identity=max_tel)
    print(kind,order,'complete',flush=True)
    return trajectory, distributions, endpoints


def main():
    primes = [1009,1013,1021,1033,10009,10037,10061,10169,
              100049,100057,100069,100109,1000033,1000037,1000081,1000117,
              10000121,10000141,10000169,10000189]
    jobs = [('prime',p) for p in primes]+[('square',r) for r in (31,97,313,997,3163)]
    jobs += [('walsh',2**k) for k in range(2,12)]
    # Start the small controls alongside the largest primes. Save completed
    # rows incrementally, then put the final output in deterministic order.
    jobs = jobs[-10:]+jobs[:12]+jobs[-15:-11]+jobs[12:16]+jobs[16:20]+[('square',3163)]
    assert len(jobs)==len(set(jobs))==35
    from concurrent.futures import as_completed
    tables = [[],[],[]]
    names = ('steps','bulk','endpoints')
    with ThreadPoolExecutor(max_workers=3) as executor:
        pending = [executor.submit(experiment,job) for job in jobs]
        for future in as_completed(pending):
            for table,rows,name in zip(tables,future.result(),names):
                with open(f'{PREFIX}-{name}.csv','a' if table else 'w',newline='') as f:
                    writer = csv.DictWriter(f,fieldnames=list(rows[0]))
                    if not table:
                        writer.writeheader()
                    writer.writerows(rows)
                table.extend(rows)
    for name,table in zip(('steps','bulk','endpoints'),tables):
        table.sort(key=lambda r:(r['kind'],r['order'],r['side'],r['t']))
        with open(f'{PREFIX}-{name}.csv','w',newline='') as f:
            writer = csv.DictWriter(f,fieldnames=list(table[0]))
            writer.writeheader()
            writer.writerows(table)


if __name__ == '__main__':
    main()
