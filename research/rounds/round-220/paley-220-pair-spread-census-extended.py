"""Memory-bounded LP crossover on the low-|z| coordinates of the larger selected rows."""
import argparse
from math import sqrt
import importlib.util
from pathlib import Path
import warnings

import numpy as np
from scipy import linalg

spec=importlib.util.spec_from_file_location('lp220',Path(__file__).with_name('paley-220-pair-spread-census-lp.py'))
lp=importlib.util.module_from_spec(spec)
spec.loader.exec_module(lp)
o=lp.o


def basis(n, active, js, cos):
    B=np.empty((len(js),len(js)),order='F')
    for lo in range(0,len(js),64):
        J=js[lo:lo+64]
        B[:,lo:lo+len(J)]=lp.matrix(active,J,cos)
    with warnings.catch_warnings():
        warnings.simplefilter('error',linalg.LinAlgWarning)
        return linalg.lu_factor(B,overwrite_a=True,check_finite=False)


def primaldual(n,s,side,active,cos,lu):
    js=np.flatnonzero(s==side)
    rhs=-np.ones(len(js))
    x=linalg.lu_solve(lu,rhs,check_finite=False)
    q=linalg.lu_solve(lu,rhs,trans=1,check_finite=False)
    row=np.zeros(len(s))
    row[js]=x/2
    row[-1]*=2
    row[0]=1
    u=o.evenfft(row)
    dual=np.zeros(len(s))
    dual[active]=q/2
    dual[-1]*=2
    dual[0]=1
    stat=o.evenfft(dual)[js]
    err=max(abs(u[active]).max(),abs(stat).max(),abs(u[0]-1-q.sum()),-u.min())
    return u,q,err


def restricted(n,s,z,cos,frac):
    js=np.flatnonzero(s==1)
    m=len(js)
    order=np.argsort(z[1:],kind='stable')+1
    I,N=np.sort(order[:m]),np.sort(order[m:])
    width=min(m,len(N),max(32,round(frac*m)))
    coreI,coreN=np.sort(order[:m-width]),np.sort(order[m+width:])
    nearI,nearN=np.sort(order[m-width:m]), np.sort(order[m:m+width])
    lu=basis(n,I,js,cos)
    u,q,_=primaldual(n,s,1,I,cos,lu)
    cols=np.searchsorted(I,nearI)
    D=np.empty((width,width),order='F')
    for lo in range(0,width,64):
        rows=nearN[lo:lo+64]
        C=lp.matrix(rows,js,cos)
        inv=linalg.lu_solve(lu,C.T,trans=1,overwrite_b=True,check_finite=False)
        D[lo:lo+len(rows)]=inv[cols].T
    del lu
    newI,newN,piv=lp.pivot(n,nearI,nearN,D,u[nearN].copy(),q[cols].copy())
    return np.sort(np.r_[coreI,newI]),np.sort(np.r_[coreN,newN]),piv,width


def calc(p):
    row,roots,z,s=o.run(p)
    n=row['n']
    cos=np.cos((2*np.pi/n)*np.arange(n))
    K=o.kernel(n,s)
    for _ in range(28*row['T']):
        z=.5*(z+K(o.activation(z)))
    for frac in (.025,.06,.15):
        I,N,piv,width=restricted(n,s,z,cos,frac)
        U,qu,eu=primaldual(n,s,1,I,cos,basis(n,I,np.flatnonzero(s==1),cos))
        V,qv,ev=primaldual(n,s,-1,N,cos,basis(n,N,np.flatnonzero(s==-1),cos))
        emin=min(qu.min(),qv.min())
        if max(eu,ev)<1e-7 and emin>1e-11:
            break
    else:
        raise ArithmeticError(f'{p}: no verified full basis')
    u,v=U/sqrt(n),V/sqrt(n)
    k=v[0]
    gap=U[0]*V[0]/n-1
    assert abs(gap)<1e-8
    dm,dp=o.deficits(u,v,n)
    zstar=u-v
    return dict(**row,kind='LP-unique-restricted',theta_plus=U[0],theta_minus=V[0],kappa=k,
                product=k*row['rho'],gap_rel=gap,gap_abs=n*gap,norm_sq=o.sq(u)+o.sq(v)-2,
                residual=sqrt(o.sq(.5*(K(o.activation(zstar))-zstar))),deficit_minus=dm,deficit_plus=dp,
                schur_error=max(abs(dm-o.sq(v)/k),abs(dp-o.sq(u)*k)),basis_error=max(eu,ev),
                min_dual=emin,pivots=piv,crossover_width=width,roots=roots)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--primes',nargs='+',type=int,required=True)
    args=parser.parse_args()
    o.saved(args.primes,'extended',calc,1)
