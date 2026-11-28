"""Independent physical-coordinate comparison. Run from the frozen root."""
import argparse
import csv
from collections import defaultdict
from math import hypot, isqrt, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import rfft, irfft
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from square_control import square_field_sign
from theta import prime_field_generator, optimize

def read(suffix):
    with (HERE / ('paley-219-mass-trajectory-' + suffix + '.csv')).open() as f:
        return list(csv.DictReader(f))

def key(row):
    return row['kind'], int(row['order']), int(row['side'])

def prime_symbol(p):
    # Walk a different generator whenever possible. All recorded statistics
    # are invariant under reindexing by a character group automorphism.
    h = pow(prime_field_generator(p), -2, p)
    a = 1
    squares = {i*i % p for i in range(1,(p+1)//2)}
    sign = []
    for j in range((p-1)//2):
        sign.append(0 if a == 1 else 1 if (1-a)%p in squares else -1)
        a = a*h % p
    assert a == 1
    return np.array(sign)

def walsh_action(m):
    # Apply the orthogonal swaps directly on the full physical orbit.
    n = 2*m*m
    sheets, u, v = np.unravel_index(np.arange(n), (2,m,m))
    block = ((sheets == 0) & (v == 0)).astype(float)
    V = block-block.mean()
    U = -block/m
    U[0] += 1
    W = np.array([(-1)**(int(x&y).bit_count()) if y else 0
                  for x,y in zip(u,v)], dtype=float)
    V,U,W = (x/np.linalg.norm(x) for x in (V,U,W))
    def apply(x):
        return x-x.mean()-2*V*(V@x)+(U-W)*((W-U)@x)
    return n, apply

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--large', action='store_true')
    args = parser.parse_args()
    steps = defaultdict(list)
    for row in read('steps'):
        steps[key(row)].append(row)
    bulk = {(key(r),int(r['t'])):r for r in read('bulk')}
    endpoints = {key(r):r for r in read('endpoints')}
    jobs = sorted(k for k in steps if k[0]=='prime' and
                  (10**6<k[1]<=10**7 if args.large else k[1]<10**6))
    if not args.large:
        jobs += [('square',r,s) for r in (31,97) for s in (-1,1)]
        jobs += [('walsh',m,1) for m in (4,8,16,32)]
    for job in jobs:
        kind,order,side = job
        if kind == 'walsh':
            n,apply = walsh_action(order)
        else:
            symbol = side*(prime_symbol(order) if kind=='prime' else square_field_sign(order))
            n = len(symbol)
            half = symbol[:n//2+1]
            def apply(x):
                return irfft(half*rfft(x), n)
        T=1
        while T**3<n:
            T+=1
        b,d=4*T,4*T-isqrt(T)
        z=np.zeros(n)
        total=speed=rhosum=0.
        errors=defaultdict(float)
        def check(col,value,row):
            errors[col]=max(errors[col],abs(value-float(row[col])))
        for t in range(16*T+1):
            phi=abs(z)
            phi[0]=hypot(z[0],2)
            g=phi.sum()/(2*sqrt(n))
            rho=(phi[0]+z[0])/2
            if t<b:
                rhosum+=rho
            nxt=(z+apply(phi))/2
            step=np.sum((nxt-z)**2)
            bulk_y=sqrt(n)*z[1:]
            neg=np.minimum(z[1:],0.)
            vals=dict(g=g,deficit=1-g*g,energy=z@z,negative=neg@neg,
                      step=step,partial=total,step_sum=speed,
                      ymin=bulk_y.min(),ymax=bulk_y.max())
            row=steps[job][t]
            for col,x in vals.items():
                check(col,x,row)
            if (job,t) in bulk:
                probs=(.01,.1,.25,.5,.75,.9,.99)
                r=bulk[job,t]
                for prob,q in zip(probs,np.quantile(bulk_y,probs)):
                    check('q'+str(prob),q,r)
                for k in range(1,5):
                    check('m'+str(k),np.mean(bulk_y**k),r)
            if t==b:
                r=endpoints[job]
                for eta in (.005,.02,.05,.1):
                    hinge=np.maximum(-bulk_y-eta*d,0)
                    check('Z'+str(eta),hinge@hinge,r)
                check('root',sqrt(n)*z[0],r)
            total+=vals['deficit']
            speed+=step
            if t<16*T:
                z=nxt
        rho=rhosum/b
        print(job, 'rho',rho,'max_abs_by_column',dict(sorted(errors.items())),flush=True)
        if kind=='prime':
            # Numerically feasible comparison rows: projection onto each
            # support followed by a constant lift to remove its negative min.
            lower=[]
            for s in (1,-1):
                A=(phi+s*z)/2
                row=(A+A.mean()+s*apply(A))/2
                lift=max(0.,-row.min())
                lower.append((row[0]+lift)/(sqrt(n)*(row.mean()+lift)))
            k= np.exp(-np.arcsinh(z[0]/2))
            product=k*rho
            if order<=10200:
                _,spectrum=optimize(symbol,-1)
                k=spectrum[0]/sqrt(n)
                product=k*rho
            print('product',order,rho,k,product,'LP' if order<=10200 else '16T-root proxy',
                  'cone product interval (rounded)',rho*lower[1],rho/lower[0],flush=True)
        assert max(errors[c] for c in vals)<1e-7
        assert all(errors['Z'+str(e)]<1e-5 for e in (.005,.02,.05,.1))

if __name__=='__main__':
    main()
