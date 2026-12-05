import json, math, runpy
import numpy as np
from scipy.optimize import linprog
from scipy.fft import rfft
domain=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
for r,sq in ((13,True),(173,False),(31,True),(1009,False),(53,True),(2801,False)):
 q=r**(1+sq)
 symbol=domain["square_symbol" if sq else "prime_symbol"](r)
 n=len(symbol); T=domain["window"](n)
 j=np.arange(n//2+1)
 weights=np.full(j.size,2.0); weights[[0,-1]]=1
 rng=np.random.default_rng(q)
 for sign in (-1,1):
  forbidden=np.flatnonzero(sign*symbol[:n//2+1]<0)
  A=np.vstack((np.ones(j.size),np.cos(2*np.pi*np.outer(forbidden,j)/n)))
  rhs=np.zeros(len(A));rhs[0]=math.sqrt(n)
  candidates=[]
  e0=np.zeros(j.size); e0[0]=1
  trials=[e0]
  for _ in range(6):
   z=np.zeros(j.size)
   i=rng.choice(j,size=min(8,j.size),replace=False)
   z[i]=rng.random(i.size)*np.exp(np.linspace(-1,1,i.size))
   trials.append(z)
  for c in trials:
   prev=0
   for _ in range(8):
    opt=linprog(-c,A_eq=A,b_eq=rhs,bounds=(0,None),method="highs")
    assert opt.success,opt.message
    y=opt.x/weights
    E=float(np.dot(weights,y*y))
    f=np.r_[y,y[-2:0:-1]]
    err=float(np.max(np.abs(rfft(f)[:len(j)][forbidden]),initial=0.0))
    assert abs(f.sum()-math.sqrt(n))<1e-6 and err<1e-6
    if E<=prev+1e-9:break
    prev=E;c=y
   candidates.append((E,err,float(f.max()),int(np.count_nonzero(f>=1e-8))))
  root=candidates[0]
  best=max(candidates)
  print(json.dumps(dict(q=q,sq=sq,sign=sign,n=n,T=T,root_seed_energy=root[0],best_energy=best[0],normalized=best[0]/math.sqrt(T),max_entry=best[2],support=best[3],opposite_error=best[1])),flush=True)
