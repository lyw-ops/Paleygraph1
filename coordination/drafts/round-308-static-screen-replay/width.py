import json, math, runpy
import numpy as np
from scipy.fft import irfft, rfft
domain=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
for r,sq in ((13,True),(173,False),(31,True),(1009,False),(103,True),(10193,False)):
 q=r**(1+sq)
 s=domain["square_symbol" if sq else "prime_symbol"](r)
 n=len(s); T=domain["window"](n); b=4*T
 y=np.zeros(n); previous=None
 for h in ((b+1)/2,b,4*T*T):
  t=1/(2*h); lam=t/(1-t)
  blend=-(1-t)/(1+t)*s[:n//2+1]
  for it in range(math.ceil(48*h)):
   act=abs(y);act[0]=math.hypot(2,y[0])
   im=irfft(blend*rfft(act),n=n)
   if it%32==0 and np.linalg.norm(im-y)<2e-13: break
   y=im
  act=abs(y);act[0]=math.hypot(2,y[0])
  residual=float(np.linalg.norm(irfft(blend*rfft(act),n=n)-y))
  E=float(y@y)
  rec=dict(q=q,square=sq,T=T,b=b,h=h,lam=lam,E=E,residual=residual)
  if previous is not None:
   ell,Ep,yp=previous
   rhs=(ell-lam)/(ell+lam)*(E-Ep)
   lhs=np.dot(y-yp,y-yp)
   assert E>=Ep-1e-8 and lam*math.sqrt(E)<=ell*math.sqrt(Ep)+1e-8 and lhs<=rhs+1e-8
   rec.update(E_ratio=E/Ep,increment2=float(lhs),upper_increment2=float(rhs))
  previous=lam,E,y.copy()
  print(json.dumps(rec),flush=True)
