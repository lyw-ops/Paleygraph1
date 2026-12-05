import json, math, runpy
from fractions import Fraction
import numpy as np
D=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
for r,sq in ((13,True),(173,False),(31,True),(1009,False),(53,True),(2801,False),(103,True),(10193,False),(317,True),(100049,False),(1009,True),(1032193,False)):
 s=D["square_symbol" if sq else "prime_symbol"](r).astype(int)
 n=s.size; T=D["window"](n); q=r**(1+sq)
 modes=np.arange(1,n,dtype=np.int64); orders=n//np.gcd(n,modes)
 for sign in (-1,1):
    a=modes.copy(); order=orders.copy()
    j=1
    witness=None
    while a.size:
        keep=(order>2*j)&(s[(j*a)%n]==sign)
        a,order=a[keep],order[keep]
        if a.size==0: break
        witness=int(a[0]),int(order[0]),j
        j+=1
    k,d,m=witness
    assert d>2*m and all(s[(i*k)%n]==sign for i in range(1,m+1))
    val=1+Fraction(m*(2*m+1),3*(m+1))
    print(json.dumps(dict(q=q,sq=sq,sign=sign,mode=k,order=d,length=m,energy=str(val),scaled=float(val)/math.sqrt(T))),flush=True)
