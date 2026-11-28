"""Cap 8 by column generation in spectral slack coordinates, with explicit reduced-cost checks."""
import importlib.util
import sys
from pathlib import Path
import numpy as np
from scipy import linalg,optimize
spec=importlib.util.spec_from_file_location('independent',Path(__file__).with_name('paley-220-audit-independent.py'))
independent=importlib.util.module_from_spec(spec)
spec.loader.exec_module(independent)
for p in map(int,sys.argv[1:]):
    assert p<=25000
    s=independent.character(p)
    n=len(s)
    z,_=independent.evolve(s,800)
    values=[]
    for side in (1,-1):
        js=np.flatnonzero(s[:n//2+1]==side)
        freq=np.arange(1,n//2+1)
        A=np.cos((2*np.pi/n)*(np.outer(freq,js)%n))
        m=len(js)
        order=np.argsort(side*z[freq])
        I,N=order[:m],order[m:]
        fac=linalg.lu_factor(A[I])
        x0=linalg.lu_solve(fac,-np.ones(m))
        spectrum=1+A@x0
        rhs=np.r_[spectrum[N],8-spectrum]
        cols=np.arange(max(0,m-24),m)
        for it in range(150):
            eye=np.zeros((m,len(cols)))
            eye[cols,np.arange(len(cols))]=1
            dirs=linalg.lu_solve(fac,eye)
            change=A@dirs
            ub=np.vstack([-change[N],change])
            # An artificial common slack supplies a feasible first restricted LP.
            sol=optimize.linprog(np.r_[-dirs.sum(axis=0),1e5],A_ub=np.column_stack([ub,-np.ones(len(ub))]),
                                b_ub=rhs,bounds=(0,None),method='highs')
            assert sol.success
            mu=sol.ineqlin.marginals
            grad=-np.ones(m)+A[N].T@mu[:len(N)]-A.T@mu[len(N):]
            rc=linalg.lu_solve(fac,grad,trans=1)
            available=np.ones(m,dtype=bool)
            available[cols]=False
            new=np.flatnonzero(available & (rc < -1e-8))
            if len(new)==0:
                assert sol.x[-1]<1e-8
                x=x0+dirs@sol.x[:-1]
                out=1+A@x
                assert min(out)>-1e-7 and max(out)<8+1e-7
                values.append(1+x.sum())
                print(p,side,it,len(cols),values[-1],min(out),max(out),min(rc),flush=True)
                break
            cols=np.r_[cols,new[np.argsort(rc[new])[:16]]]
        else:
            raise ValueError('column cap')
    print('product',p,np.prod(values)/n,flush=True)
