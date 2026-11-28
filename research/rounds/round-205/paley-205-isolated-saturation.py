from fractions import Fraction as R
from math import floor,ceil
from itertools import product, combinations
from functools import lru_cache
from flint import arb,ctx,fmpq,fmpq_poly as Poly
import numpy as np
from scipy.optimize import linprog
ctx.prec=144
S=10**12
def exact_sign(a,b): # a+b sqrt(2)
    if a*b>=0: return 1 if a+b>0 else (-1 if a+b<0 else 0)
    s=(a*a>2*b*b)-(a*a<2*b*b)
    return s if a>0 else -s
for q in [5,13,17,29,37,41]:
    Q={i*i%q for i in range(1,q)}
    gg=next(g for g in range(2,q) if len({pow(g,j,q) for j in range(q-1)})==q-1)
    n=len(Q)
    s=[0 if j==0 else 1 if (1-pow(gg,2*j,q))%q in Q else -1 for j in range(n)]
    cs=[arb.cos_pi_fmpq(fmpq(2*j,n)) for j in range(n)]
    if q<37:
        dic={5:([1],1),13:([10,9,4,1,9],29),29:([0,227,2209,11450,436,5678,0,53,7240,4840,0,7640,0,5296,10510,3332,756,8460,2476,0,8412,644],40000)}
        if q==17: vals=[(0,1),(2,-1),(3,-2),(0,0),(-2,2),(-2,2),(4,-2)]; den=4
        else:
            w,den=dic[q];vals=[(v,0) for v in w]
        keys=sorted({tuple(sorted((min(i,n-i),min(j,n-j)))) for i in range(1,n) for j in range(1,n) if min(s[i],s[j])<0})
        assert len(keys)==len(vals)
        weights=dict(zip(keys,vals))
        cells={(i,j):weights.get(tuple(sorted((min(i,n-i),min(j,n-j)))),(0,0)) for i in range(n) for j in range(n)}
        cells[0,0]=(den,0)
        assert all(exact_sign(a,b)>=0 for a,b in cells.values())
        for coord in range(2):
            for t in range(n):
                pairs=[v for k,v in cells.items() if k[coord]==t]
                assert all(sum(u)==z for u,z in zip(zip(*pairs),(den,0)))
        zcount=0
        for k,l in product(range(n),repeat=2):
            if q==17:
                ct=[(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)]
                a,b=0,0
                for (i,j),(u,v) in cells.items():
                    m,h=ct[(i*k+j*l)%n]
                    a+=m*u+2*h*v;b+=m*v+h*u
                assert exact_sign(a,b)>=0
                zcount+=a==b==0
            elif k*l:
                value=sum(u*cs[(i*k+j*l)%n] for (i,j),(u,v) in cells.items())
                assert value>=0
        print("exact full objective",q,n,"quadratic zero modes" if q==17 else "","%s"%zcount if q==17 else "")
    else:
        # Certified primal on H giving sqrt(n) lower cap when possible, and reported near-bound at 41.
        js=[j for j in range(1,n) if s[j]<0 and j<=n-j]; pairs=[[j,n-j] if j<n-j else [j] for j in js]
        c=np.array([len(pts) for pts in pairs])
        arr=np.array([[float(sum(cs[k*j%n] for j in pts)) for pts in pairs] for k in range(n)])
        res=linprog(-c,A_ub=-arr,b_ub=np.ones(n),bounds=(None,None)); assert res.success
        w=[round(v*S) for v in res.x]
        need=max(-(sum(wi*sum(cs[k*j%n] for j in pts) for wi,pts in zip(w,pairs))).lower() for k in range(n))
        den=max(S,int(need.ceil().unique_fmpz()))
        lb=1+R(sum(int(z)*u for z,u in zip(c,w)),den)
        print("cap lower",q,min(n,floor(lb**2*10**8)/10**8))
t=Poly([0,1]); D=t*t+3*t-2; N=(t*t-1)/2; one=Poly([1])
# Common denominator for alpha and beta
E=(t*t-1)*(t-1)**2*D*(t+1)
B=(t+1)**2*(t*t-1); A=-(t-1)**2*D*(t+1)+2*(t+1)*(t*t-1)
assert E+(2+t*(-2))*B+(t*t-1)*A==0
assert E+(N-1-t)*A-(2*N-1+(N-1)*t)*B==0
Knum=(t+1)**2*D-4*t*(t+1)
assert 4*D*(E-N*(N-2)*A+2*N*(N-1)*B)==E*Knum
Y=(t-2)*(t+1)**3;Z=4*(t+2)*(t-1)**2
assert 4*D+Y+Z==Knum
assert -4*D*N*(N-2)+Y*(t*t-1)+Z*(N-1-t)==0
assert 4*D*2*N*(N-1)+Y*(2-2*t)-Z*(2*N-1+(N-1)*t)==0
print("robust primal and dual coefficient identities verified as rational polynomials")
