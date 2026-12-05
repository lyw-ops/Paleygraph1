import json, math, runpy
from pathlib import Path
import numpy as np
from flint import arb, ctx
from scipy.fft import irfft, rfft
path=Path("coordination/drafts/round-305-strict-sector-replay/check.py")
helpers={"__name__":"strict_sector"}
exec(compile(path.read_text().split("\nparser = argparse.ArgumentParser",1)[0],str(path),"exec"),helpers)
domain=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
interval_domain=runpy.run_path("research/paley-303-abel-sign-cone-check.py")
ctx.prec=160
results={}
for base,degree in ((31,2),(1009,1),(103,2),(10193,1)):
    symbol=interval_domain["field_symbol"](base,degree)
    n=len(symbol); T=domain["window"](n)
    h=int((2*arb(T)**(arb(9)/10)).ceil().unique_fmpz())
    k=math.isqrt(n-1)+1
    t=arb(1)/(2*h); kappa=(1-t)/(1+t)
    L=2*arb(h)**2/(arb(T)**(arb(3)/2))
    for sign in (-1,1):
        op=[sign*kappa*value for value in symbol]
        op_float=np.asarray([float(value) for value in op[:n//2+1]])
        z=np.zeros(n)
        for _ in range(65*h):
            v=abs(z); v[0]=math.hypot(z[0],2)
            z=irfft(op_float*rfft(v),n=n)
        z_arb=[helpers["certified_dyadic"](value) for value in z]
        f=[abs(value) for value in z_arb]
        f[0]=(4+z_arb[0]**2).sqrt()
        image=helpers["certified_multiplier"](op,f)
        radius=(sum((a-b)**2 for a,b in zip(image,z_arb)).sqrt()/(1-kappa)).upper()
        root=z_arb[0]+arb(0,radius)
        scale=2/((4+root**2).sqrt()+root)
        d=[]
        for value in z_arb[1:]:
            zr=value+arb(0,radius)
            d.append(scale*(abs(zr)-zr)/2)
        # Top-k has the same interval bound by sorting the left or right endpoints separately.
        left=(sum(sorted((v.lower() for v in d),reverse=True)[:k])/L).lower()
        right=(sum(sorted((v.upper() for v in d),reverse=True)[:k])/L).upper()
        assert left>0
        q=base**degree
        results[q,sign]=(left,right)
        print(json.dumps(dict(q=q,sign=sign,h=h,k=k,left=str(left),right=str(right),error=str(radius))),flush=True)
for q,p in ((31**2,1009),(103**2,10193)):
    assert all(results[q,-1][0]>results[entry][1] for entry in ((q,1),(p,-1),(p,1)))
