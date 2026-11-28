"""Recover subgroup flags independently, using Euler's criterion rather than a full Fourier symbol."""
import csv,math
from pathlib import Path
from collections import Counter
rows=list(csv.DictReader(Path('research/paley-220-pair-spread-census-rows.csv').open()))
def primes_of(n):
    out=[]
    for d in range(2,math.isqrt(n)+1):
        if n%d==0:
            out.append(d)
            while n%d==0: n//=d
    return out+([n] if n>1 else [])
count=Counter()
for r in rows:
    p=int(r['p'])
    if p>10**7: continue
    n=(p-1)//2
    factors=primes_of(n)
    g=next(pow(t,2,p) for t in range(2,p) if all(pow(t,2*n//q,p)!=1 for q in factors))
    divs=sorted({v for k in range(1,math.isqrt(n)+1) if n%k==0 for v in (k,n//k)},reverse=True)
    best={1:1,p-1:1}
    for order in divs:
        if order==1: break
        h=pow(g,n//order,p)
        chi=pow(1-h,n,p)
        if best[chi]>1: continue
        a=h
        for j in range(2,order):
            a=a*h%p
            if pow(1-a,n,p)!=chi: break
        else: best[chi]=order
        if min(best.values())>1: break
    assert list(best.values())==[int(r[k]) for k in ('subgroup_plus','subgroup_minus')]
    count['all']+=1
    if p<25000 and min(best.values())>=9: count['both in census']+=1
print(count)

