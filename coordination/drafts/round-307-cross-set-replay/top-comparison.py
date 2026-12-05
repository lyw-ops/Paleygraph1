import json, math, runpy
import numpy as np
from scipy.fft import irfft, rfft
domain=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
for base,is_square in ((1009,True),(1032193,False)):
    symbol=domain["square_symbol" if is_square else "prime_symbol"](base)
    n=len(symbol); T=domain["window"](n); h=math.ceil(2*T**.9)
    t=1/(2*h); L=2*h*h/T**1.5; k=math.isqrt(n-1)+1
    mult=symbol[:n//2+1]
    for sign in (-1,1):
        kappa=(1-t)/(1+t)
        z=np.zeros(n)
        current=1.
        for step in range(40*h):
            f=abs(z); f[0]=math.hypot(z[0],2)
            zz=sign*kappa*irfft(mult*rfft(f),n=n)
            if step%25==0:
                current=np.linalg.norm(zz-z)
                if current<1e-13: break
            z=zz
        root=2/(math.hypot(z[0],2)+z[0])
        x=root*np.maximum(z,0); d=root*np.maximum(-z,0)
        x[0]=1; d[0]=root**2
        idx=np.argpartition(d[1:],-k)[-k:]+1
        assert min(d[idx])>1e-13
        m=np.zeros(n); m[idx]=1
        Km=irfft(mult*rfft(m),n=n)
        S=d[idx].sum()
        d_K=d[idx]@Km[idx]
        root_K=(x[0]+d[0])*Km[0]
        x_out_K=x[1:]@Km[1:]
        d_out_K=d[1:]@Km[1:]-d_K
        checksum=sum((d_K,root_K,x_out_K,d_out_K))+sign*S/kappa
        assert abs(checksum)<1e-7
        above=[float(np.maximum(d[idx]-c*L/math.sqrt(n),0).sum()/L) for c in (.1,.2,.4,.8)]
        out={"q":base**(1+is_square),"square":is_square,"sign":sign,"h":h,"steps":step,"residual":current,"S_over_L":S/L,"internal_share":-sign*kappa*d_K/S,"root_share":-sign*kappa*root_K/S,"outside_x_share":-sign*kappa*x_out_K/S,"outside_d_share":-sign*kappa*d_out_K/S,"positive_excess_over_L":above}
        if is_square:
            comb= np.arange(base-1,n,base-1,dtype=int)
            out.update(comb_d_share=float(d[comb].sum()/S),comb_in_top=int(np.count_nonzero(idx%(base-1)==0)))
        print(json.dumps(out),flush=True)
