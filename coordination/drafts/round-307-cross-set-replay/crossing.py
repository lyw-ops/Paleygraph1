import json, math, runpy
import numpy as np
from scipy.fft import irfft, rfft
domain=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
for base,sq in ((31,True),(1009,False),(103,True),(10193,False),(317,True),(100049,False)):
  signv=domain["square_symbol" if sq else "prime_symbol"](base)
  q=base**(1+sq); n=len(signv); T=domain["window"](n); h=math.ceil(2*T**.9)
  t=1/(2*h); L=2*h*h/T**1.5
  k=math.isqrt(n-1)+1; m=math.isqrt(n*n//(4*q))
  for sigma in (-1,1):
    kap=(1-t)/(1+t); mult=-sigma*signv[:n//2+1]; z=np.zeros(n)
    for step in range(40*h):
        w=abs(z); w[0]=math.hypot(z[0],2)
        znew=-kap*irfft(mult*rfft(w),n=n)
        if step%25==0 and np.linalg.norm(znew-z)<1e-13: break
        z=znew
    scale=2/(math.hypot(z[0],2)+z[0])
    x=scale*np.maximum(z,0); d=scale*np.maximum(-z,0)
    x[0]=1; d[0]=scale**2
    a=x.sum()/math.sqrt(n); gamma=(1+t*t)/(1-t*t)
    ix=np.argsort(-d[1:],kind="stable")+1
    assert d[ix[k-1]]>0
    sel=np.zeros(n); sel[ix[:m]]=1
    Ksel=irfft(mult*rfft(sel),n=n)
    s=d[ix[:m]].sum()
    hroot=d[0]*Ksel[0]
    hint=np.dot(d[ix[:m]],Ksel[ix[:m]])
    near=np.dot(d[ix[m:k]],Ksel[ix[m:k]])
    far=np.dot(d[ix[k:]],Ksel[ix[k:]])
    balance=gamma*s-kap*a*m/math.sqrt(n)-hroot-hint-near-far
    assert abs(balance)<1e-8 and abs(hint)<=.5*s+1e-12
    print(json.dumps(dict(q=q,square=sq,sigma=sigma,h=h,m=m,k=k,scaledS=s/L,R=(near+far)/L,near=near/L,far=far/L,internal=hint/s,balanced_error=abs(balance))),flush=True)
