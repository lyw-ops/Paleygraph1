"""HiGHS vertex comparison, optimal-face optimality and independent full-orbit checks."""
import csv
import importlib.util
from math import hypot, sqrt
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.fft import irfft, rfft
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('lp220', HERE/'paley-220-pair-spread-census-lp.py')
lp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lp)
sys.path.insert(0,str(HERE.parent))
from theta import paley_sign, optimize

def check(p):
    r = lp.calc(p)
    s = paley_sign(p)
    n=len(s)
    h=n//2
    z=np.zeros(n)
    def K(x):
        return irfft(s[:h+1]*rfft(x),n)
    aroots=[]
    for _ in range(4*r['T']):
        phi=np.abs(z)
        phi[0]=hypot(z[0],2.)
        aroots.append((phi[0]+z[0])/2)
        z=(z+K(phi))/2
    out=dict(p=p,rho_diff=np.mean(aroots)-r['rho'],energy_b_diff=z@z-r['energy_b'])
    # Check the first-order variational inequality on the optimum face using
    # an LP with the candidate QP gradient as objective, independently per sign.
    cos=np.cos((2*np.pi/n)*np.arange(n))
    qnorm=vnorm=0.
    for side,name in ((1,'plus'),(-1,'minus')):
        row,fftrow=optimize(s,side)
        out[f'theta_{name}_diff']=fftrow[0]-r['theta_'+name]
        vnorm+=row[1:]@row[1:]
        js=np.flatnonzero(s[:h+1]==side)
        if not len(js):
            out['gradient_gap_'+name]=0.
            continue
        cand,err=lp.general_half(n,s[:h+1],side,cos)
        F=irfft(cand,n)
        qnorm+=F[1:]@F[1:]
        C=lp.matrix(np.arange(1,h+1),js,cos)
        obj=F[js]  # half the gradient with respect to the inverse-pair masses
        test=linprog(obj,A_ub=-C,b_ub=np.ones(h),A_eq=np.ones((1,len(js))),
                     b_eq=[fftrow[0]-1],bounds=(None,None),method='highs')
        assert test.success
        out['gradient_gap_'+name]=F[1:]@F[1:]-test.fun
    out.update(vertex_norm=vnorm,face_norm=qnorm,census_norm_diff=qnorm-r['norm_sq'])
    return out

if __name__=='__main__':
    rows=[check(p) for p in (5,29,97,317,541,1009,1213,2081,2293)]
    with (HERE/'paley-220-pair-spread-census-audit.csv').open('w') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
