"""Independent float64 adjoint diagnostic from the R289 audit; not a certificate."""
from pathlib import Path
from runpy import run_path
from math import isqrt
import json, numpy as np
from flint import ctx
ctx.prec=1024
folder=Path("research")
def module(k):
    return run_path(str(next(folder.glob(f"paley-{k}-*-check.py"))))
r279,r280,r281,r282,r283=[module(k) for k in (279,280,281,282,283)]
get=r281["returned_fields"]
build=r279["setup"]()
controls=list(map(json.loads,r283["bind"]().splitlines()))
timings=list(map(json.loads,next(folder.glob("paley-284-*-interval.jsonl")).read_text().splitlines()))
def vec(values):
    return np.array(values,dtype=float)
for control,timing in zip(controls,timings,strict=True):
    p,M,eta=[control[k] for k in ("p","M","eta")]
    if (p,M,eta) not in [(53,4,"119/1000"),(97,2,"1/200"),(97,4,"1/200"),(181,2,"119/1000")]: continue
    T=next(t for t in range(1,p) if t**3>=(p-1)//2)
    s=build(dict(p=p,T=T,eta=eta))
    ans=get(r283["control"],["nu","mask","charge","phys"],s,M,control,r282,r281,r279["stages"],r280)
    phys=ans["phys"]
    n,a,b,G,theta=[s[k] for k in ("n","a","b","G","theta")]
    G,theta=float(G),float(theta)
    mask,nu=map(vec,(ans["mask"],ans["nu"]))
    x,y,A,C,v,B,U,sym=map(vec,[s[k] for k in ("x","z","neg","cold","v","B","U","symbol")])
    def K(f):
        return np.fft.ifft(sym*np.fft.fft(f)).real
    early,late=timing["lags"]
    f=mask*np.mean([x[a-k]-x[b-k] for k in early],axis=0)
    t=nu*K(f)
    Df=mask*K(t)
    orders=n//np.gcd(np.arange(n),n)
    xi=np.fft.ifft(((sym==-1)&(orders>max(2,isqrt(T))))*np.fft.fft(Df)).real
    lB=K(v)*np.divide(B,A[a],out=np.zeros(n),where=A[a]>1e-100)
    m0,lost=vec(phys["m0"]),np.array(phys["rejected"])
    F,W,u2=map(vec,[s[k] for k in ("F","W","u2")])
    X=(W<=M**3*abs(U))&lost&(m0>1/G)&(U>0)&(u2>0)&(u2<=M*float(s["t1"]))&(A[a]<=M**3*u2/G**2)
    lD=-m0*X*K(v*((-x[b])<=M*theta))
    for power,sites in s["blocks"].items():
        vR=np.zeros(n); vR[sites]=v[sites]
        high=max(1/(M**3*T),M**2/(T**1.5*(2**power*theta)**2))
        gate=m0*(~lost)*(abs(F)<=high)
        lD+=(1-gate)*K(vR)
    lD*=u2>0
    price=float(ans["charge"])
    V=v@vec(s["beta"]); threshold=theta*v.sum()
    residuals=[price-(threshold+V-A[a]@lB+A[b]@lD)]
    coldw=np.zeros(n); coldw[0]=1
    warmw=np.full(n,1/(n*T)); warmw[0]=1
    E=np.sqrt(x[:b]**2+4*coldw); Fw=np.sqrt(y[:b]**2+4*warmw)
    slope=(x[:b]+y[:b])/(E+Fw); r=E-slope*x[:b]
    rho=4*(warmw-coldw)/(E+Fw)
    def back(e,u):
        lam=u.copy(); marked=np.zeros(b); bulk=0.; floors=0.
        for s0 in reversed(range(e)):
            ks=K(lam)
            marked[s0]=r[s0,0]*ks[0]/2
            bulk+=r[s0,1:]@ks[1:]/2
            floors+=rho[s0]@ks/2
            lam=(lam+slope[s0]*ks)/2
        residuals.extend([u@x[e]-marked.sum()-bulk,u@(y[e]-x[e])-floors])
        return marked,bulk
    ua=-lB*(x[a]<0); ub=lD*(x[b]<0)
    de=(A[a,0]-max(-x[a,0],0))*lB[0]-(A[b,0]-max(-x[b,0],0))*lD[0]
    mark,bulk=back(a,ua); markb,bulkb=back(b,ub); mark+=markb; bulk+=bulkb
    for k in late:
        ml,bl=back(a-k,xi); mr,br=back(b-k,xi)
        mark+=(ml-mr)/len(late); bulk+=(bl-br)/len(late)
    lag=xi@(C[b]-C[a]+np.mean([(x[a]-x[a-k])-(x[b]-x[b-k]) for k in late],axis=0))
    residuals.append(xi@U-price-(mark.sum()-V-threshold+lag+de+bulk))
    probe=U
    early_u=mask*K(nu*probe)
    score=0.
    for k in early:
        ml,bl=back(a-k,early_u); mr,br=back(b-k,early_u)
        score+=(ml.sum()+bl-mr.sum()-br)/len(early)
    residuals.append(t@probe-score)
    err=max(map(abs,residuals))
    assert err < 1e-12
    print(p,M,"S",len(s["S"]),"z-positive",sum(nu>0),"rectangle-donors",sum(X),"max-residual",format(err,".3g"),flush=True)
