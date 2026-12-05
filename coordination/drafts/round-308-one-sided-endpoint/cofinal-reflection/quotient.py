"""Explore centered reflection family with small-root/slow negative receiver."""
import argparse
import json
import math
import numpy as np
from scipy.linalg import expm


def operator(m):
    sizes=np.array([1,4*m,4*m,(m*m-8*m)//2,1+(m*m-8*m)//2])
    n=int(sizes.sum())
    T=round(n**(1/3))
    while T**3<n:
        T+=1
    b=4*T
    scale=np.sqrt(sizes/n)
    delta=scale[1]
    plane=np.eye(5)
    res=np.sqrt(sizes[3:]/sum(sizes[3:]))
    plane[3:,3:]=np.column_stack((res,[res[1],-res[0]]))
    j=plane.T@scale
    assert abs(j[4])<1e-12
    ident=np.eye(5)
    e=ident[3]
    shared=j-e*j[3]
    sin=np.linalg.norm(shared)
    u=shared/sin
    U=ident+(j[3]-1)*(np.outer(e,e)+np.outer(u,u))+sin*(np.outer(u,e)-np.outer(e,u))
    assert np.linalg.norm(U@e-j)<1e-12
    base=np.zeros((5,5))
    base[0,4]=base[4,0]=1
    base[1,1]=1
    base[2,2]=-1
    mixing=np.zeros_like(base)
    mixing[1,4],mixing[2,4]=1.2,-1.075
    mixing[4,:]=-mixing[:,4]
    slow=np.zeros_like(base)
    slow[1,2],slow[2,1]=-0.25,0.25
    rot=plane@U@expm(delta*mixing)@expm(slow/b)
    K=rot@base@rot.T
    assert np.linalg.norm(K@K-(np.eye(5)-np.outer(scale,scale)))<1e-12
    return sizes,n,T,b,delta,K


def run(m):
    sizes,n,T,b,delta,K=operator(m)
    a=math.isqrt(T)
    sf=np.sqrt(sizes/(n*T))
    sf[0]=1.0
    alpha=(2*b-1)/(2*b+1)

    def phi(row):
        x=np.abs(row)
        x[0]=math.hypot(2,row[0])
        return x

    cold=np.zeros(5)
    warm=np.zeros(5)
    credit=0.0
    max_fast=0.0
    cuts=[]
    for s in range(b):
        F=np.hypot(warm,2*sf)
        if s==a:
            credit+=abs(cold[2])
        if s>a:
            credit+=(F[2]+warm[2])/2
        if s in (a,b//4,b//2,3*b//4,b-1):
            cuts.append([s,*(cold[1:3]/(delta*b)),cold[0]])
        cold=(cold+K@phi(cold))/2
        warm=(warm+K@F)/2
        max_fast=max(max_fast,abs(cold[0]))
    w=cold.copy()
    for step in range(80*b):
        new=alpha*(K@phi(w))
        if step%64==0 and np.linalg.norm(new-w)<5e-13:
            break
        w=new
    R=max(0,-cold[2]-credit-(b-a)*delta/200)
    w_raw_ratio=abs(w[2])/R if R else math.inf
    print(json.dumps(dict(m=m,n=n,T=T,b=b,delta_b=delta*b,R_scaled=R/(delta*b),
                          w_act_scaled=(w[1:3]/(delta*b)).tolist(),R2_over_sqrt_T=R*R/math.sqrt(T),
                          weak_ratio=w_raw_ratio,credit_scaled=credit/(delta*b),
                          terminal_scaled=(cold[1:3]/(delta*b)).tolist(),
                          max_fast=max_fast,cuts=cuts,steps=step)),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("m",type=int,nargs="+")
    for m in parser.parse_args().m:
        run(m)
