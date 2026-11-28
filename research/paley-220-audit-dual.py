"""Capped opposite-subspace dual and independent cone repair on four finite orbits."""
import csv, math, importlib.util
from pathlib import Path
import numpy as np
from scipy import optimize, sparse, fft
R=Path('research')
spec=importlib.util.spec_from_file_location('ind',R/'paley-220-audit-independent.py')
ind=importlib.util.module_from_spec(spec);spec.loader.exec_module(ind)
for p in (13,97,317,997,1009):
    s=ind.character(p);n=len(s);h=n//2
    k=np.arange(1,h+1)
    weights=np.where(k==h,1,2)
    for side in (1,-1):
        js=np.flatnonzero(s[:h+1]==side)
        opp=np.flatnonzero(s[:h+1]==-side)
        A=np.cos(2*np.pi*(np.outer(k,js)%n)/n)
        B=np.cos(2*np.pi*(np.outer(k,opp)%n)/n)-1
        for cap in (3,4,8):
            raw=optimize.linprog(-np.ones(len(js)),A_ub=np.vstack([-A,A]),b_ub=np.r_[np.ones(h),np.full(h,cap-1)],
                                 bounds=(None,None))
            dual=optimize.linprog(np.r_[-np.ones(len(opp))*np.sqrt(n),cap*weights/np.sqrt(n)],
                 A_ub=sparse.hstack([-sparse.csr_matrix(B),-sparse.eye(h)]),b_ub=np.ones(h),
                 bounds=[(None,None)]*len(opp)+[(0,None)]*h)
            assert raw.success and dual.success
            print('dual',p,side,cap,(1-raw.fun)/np.sqrt(n),np.sqrt(n)+dual.fun-(1-raw.fun)/np.sqrt(n))
rows={int(r['p']):r for r in csv.DictReader((R/'paley-220-pair-spread-census-rows.csv').open())}
for p in (51913,100049,278689,1000033):
    s=ind.character(p);n=len(s);T=math.ceil(np.cbrt(n)-1e-10)
    z,_=ind.evolve(s,8*T)
    phi=abs(z);phi[0]=np.hypot(2,z[0])
    vec=[]
    for side in (1,-1):
        x=(phi+side*z)/2
        kx=fft.irfft(fft.rfft(x)*s[:n//2+1],n)
        v=(x+x.mean()+side*kx)/2
        v+=max(0.,-min(v))
        vec.append(v*(np.sqrt(n)/v.sum()))
    u,v=vec
    pi=u[0]*v[0];obj=np.sum((u-v)**2)+8*T*(1-np.sqrt(pi))
    r=rows[p]
    print('repair',p,pi,float(r['kappa_lo'])/float(r['kappa_hi']),obj,float(r['energy_b'])/4)
proof=list(csv.DictReader((R/'paley-220-pair-spread-proof-sectionE.csv').open()))
for r in proof:
    if r['vector']=='lp_optimal_minus':
        v=rows[int(r['p'])];k=float(v['kappa']);bn=k*float(v['deficit_minus'])-k*k
        print('E',r['p'],k-float(r['v_root']),bn-float(r['v_bulk_norm_sq']),[float(r['g_window'])+eta+np.sqrt(bn/float(v['n']))*float(r['H_eta'+str(eta)])-float(r['m'])*k for eta in (.005,.02,.1)])

