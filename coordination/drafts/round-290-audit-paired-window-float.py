from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path
from math import isqrt
import numpy as np
with redirect_stdout(StringIO()):
    a=run_path("research/paley-289-audit-adjoint-float.py")
n=int(a["s"]["n"])
b=int(a["b"])
l=int(a["a"])
s=a["sym"]
D=a["Df"]
A=a["A"]
U=A[b]-A[l]
freq=np.arange(n)
order=n//np.gcd(freq,n)
bank=order==2
neg=(s==-1)&bank
pos=(s==1)&bank
def apply(v,mask):
    return np.fft.ifft(np.fft.fft(v)*mask).real
sig=np.fft.ifft(s*bank).real*n
win=A[b-l:b].mean(axis=0)-A[:l].mean(axis=0)
lag=D@apply(U-win,neg)
twin=apply(D,pos)@win
conv=-np.sum(D[:,None]*win[None,:]*sig[(freq[:,None]-freq[None,:])%n])/n
actual=D@apply(U,neg)
assert abs(actual-lag-twin-conv)<1e-13
print("p=181 order 2, windows",l,"raw_pair",actual,"lag",lag,"twin",twin,"signed_displacement",conv,"residual",actual-lag-twin-conv)
for p in (13,37,61,73,97,109,157,181):
    if (p-1)%6: continue
    z=next(z for z in range(2,p) if pow(z,3,p)==1)
    if pow((1-z)%p,(p-1)//2,p)==1:
        assert pow((1-pow(z,2,p))%p,(p-1)//2,p)==1
        print("genuine all-positive order 3",p,z, "centered 3-class indicator has unequal caps 2/3 and 1/3 before scaling");break

