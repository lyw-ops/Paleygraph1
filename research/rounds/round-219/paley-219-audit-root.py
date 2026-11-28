"""Finite checks of the credited-tail inequality and its change of root average."""
from math import isqrt, sqrt
import numpy as np
from scipy.fft import rfft, irfft
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from theta import paley_sign, optimize

for p in (541,757,1009,1013,4861,10009,10037):
    s=paley_sign(p)
    n=len(s)
    T=1
    while T**3<n:
        T+=1
    a,b=isqrt(T),4*T
    d=b-a
    rn=sqrt(n)
    def K(q):
        return irfft(s[:n//2+1]*rfft(q),n)
    v=optimize(s,-1)[1]/rn
    zz=np.zeros((2,n))
    weights=np.zeros((2,n))
    weights[1]=1/(n*T)
    weights[:,0]=1
    sum_plus=np.zeros(n)
    rho=loss=0.
    for t in range(b):
        ph=np.sqrt(zz**2+4*weights)
        ap=(ph+zz)/2
        rho+=ap[0,0]/b
        gam=np.arcsinh(zz[:,0]/2)
        loss+=8*np.sinh(np.diff(gam)[0]/2)**2
        if t>=a:
            sum_plus+=ap[1]/d
        zz=(zz+np.stack([K(q) for q in ph]))/2
    R=rn*(sum_plus+sum_plus.mean()+K(sum_plus))/2
    mark=R[0]/rn
    g=R.mean()
    pair_error=abs(R@v/rn-g)
    slack=min(g+eta+np.linalg.norm(v[1:])*np.linalg.norm(np.maximum(-R-eta,0))/rn-mark*v[0] for eta in (.005,.02,.05,.1))
    assert pair_error<1e-8 and slack>=-1e-8 and loss<=8
    print(p,'m',mark,'rho',rho,'kappa*rho',v[0]*rho,'m-rho',mark-rho,
          'cross-floor root cosh loss',loss,'pair residual',pair_error,'min tail inequality slack',slack)
for p,m in ((541,9),(757,9),(4861,15),(51913,21)):
    s=paley_sign(p)
    assert len(s)%m==0 and np.all(s[len(s)//m::len(s)//m]==-1)
    print('minus subgroup',p,m)

