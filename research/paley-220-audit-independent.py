"""Independent Fourier LP witnesses, minimum-norm faces, endpoint and proximal-program checks."""
import argparse
import csv
import math
from pathlib import Path
import warnings
import numpy as np
from scipy import fft, linalg, optimize

HERE = Path(__file__).resolve().parent
def factors(n):
    out = []
    for d in range(2,math.isqrt(n)+1):
        if n%d == 0:
            out.append(d)
            while n%d == 0:
                n //= d
    return out + ([n] if n>1 else [])

def character(p):
    n = (p-1)//2
    g = next(g for g in range(2,p) if all(pow(g,2*n//d,p)!=1 for d in factors(2*n)))
    # Inverted generator, full spectrum rather than DCT.
    gen = pow(g,-2,p)
    chi = np.full(p,-1)
    chi[0] = 0
    chi[np.arange(1,n+1,dtype=np.int64)**2%p] = 1
    powers = np.empty(n,dtype=int)
    t = 1
    for i in range(n):
        powers[i] = t
        t = t*gen%p
    return chi[(1-powers)%p]

def evolve(s,steps,z=None):
    n = len(s)
    if z is None:
        z = np.zeros(n)
    roots = []
    for _ in range(steps):
        phi = abs(z)
        phi[0] = math.hypot(2,z[0])
        roots.append(z[0])
        z = (z + fft.irfft(fft.rfft(phi)*s[:n//2+1],n))*.5
    return z,np.asarray(roots)

def half(s,side,guess):
    n = len(s)
    js = np.flatnonzero(s[:n//2+1]==side)
    weights = np.where(js*2==n,1.,2.)
    m = len(js)
    if not m:
        return 1.,0.,1.,1.,0.,0.
    cos = np.cos(2*np.pi*np.arange(n)/n)
    def mat(k):
        return cos[np.multiply.outer(k,js)%n]
    freq = np.arange(1,n//2+1)
    A = mat(freq)
    def LP(cap=None):
        B = -A if cap is None else np.vstack([-A,A])
        rhs = np.ones(len(B))
        if cap is not None:
            rhs[len(A):] = cap-1
        return optimize.linprog(-np.ones(m), A_ub=B,b_ub=rhs,bounds=(None,None),method='highs')
    if n<1800:
        lp = LP()
        assert lp.success
        x = lp.x
        if n in (14,48):
            # Full face, with just the optimum-value constraint; no inherited active set.
            grad = lambda x: 2*x/weights
            qp = optimize.minimize(lambda x:np.sum(x*x/weights),x,jac=grad,
                   constraints=[optimize.LinearConstraint(A,-1.,np.inf),
                                optimize.LinearConstraint(np.ones((1,m)),-lp.fun,-lp.fun)],
                   method='SLSQP',options={'ftol':1e-13,'maxiter':1000})
            assert qp.success,qp.message
            x = qp.x
            vi = optimize.linprog(grad(x),A_ub=-A,b_ub=np.ones(len(A)),A_eq=[np.ones(m)],
                                  b_eq=[-lp.fun],bounds=(None,None))
            assert vi.success and grad(x)@x-vi.fun < 1e-7
        else:
            active = np.where(-lp.ineqlin.marginals>1e-9)[0]
            assert len(active)==m and np.linalg.matrix_rank(A[active])==m
        err = max(abs(x.sum()+lp.fun),max(0.,-(1+A@x).min()))
    else:
        # Origin of coordinates: predicted vertex. Release the uncertain equalities,
        # optimize over their slacks with all remaining spectral inequalities imposed.
        ordered = np.argsort(side*guess[1:n//2+1])
        I = ordered[:m]
        fac = linalg.lu_factor(A[I])
        x0 = linalg.lu_solve(fac,-np.ones(m))
        for q in (12,48,160,400):
            q = min(q,m)
            eye = np.eye(m,q,k=q-m)
            dirs = linalg.lu_solve(fac,eye)
            relaxed = (A@dirs)
            slack0 = 1+A@x0
            others = ordered[m:]
            sol = optimize.linprog(-dirs.sum(axis=0),A_ub=-relaxed[others],b_ub=slack0[others],
                                   bounds=(0,None),method='highs')
            if not sol.success:
                continue
            trial = x0+dirs@sol.x
            binding = np.argsort(abs(1+A@trial))[:m]
            with warnings.catch_warnings():
                warnings.simplefilter('error',linalg.LinAlgWarning)
                try:
                    refined = linalg.lu_factor(A[binding])
                    x = linalg.lu_solve(refined,-np.ones(m))
                    dual = linalg.lu_solve(refined,-np.ones(m),trans=1)
                except linalg.LinAlgWarning:
                    continue
            err = max(max(0.,-(1+A@x).min()),abs(dual.sum()-x.sum()),max(abs((1+A@x)[binding])))
            if min(dual)>0 and err<2e-8:
                break
        else:
            raise ValueError(('failed basis',n,side))
    F = np.zeros(n)
    F[0] = 1
    F[js] = F[-js] = x/weights
    spectrum = fft.rfft(F).real
    peak = max(spectrum[1:])
    captheta = spectrum[0]
    if peak>8+1e-9:
        # Skip costly cold dense LP at very large orders if cap really binds.
        if n>3500:
            captheta = math.nan
        else:
            cap = LP(8)
            assert cap.success
            captheta = 1-cap.fun
    return spectrum[0],np.dot(x,x/weights),peak,captheta,err,np.sum(F**2)

def energy_program(s,T):
    n = len(s)
    h = n//2
    js = np.arange(1,h+1)
    mult = np.where(js==h,1,2)
    A = np.cos(2*np.pi*(np.outer(js,js)%n)/n)
    side = s[1:h+1]
    root = np.array([side==1,side==-1],float)
    C = np.vstack([A*root[0],A*root[1]])
    def fg(x):
        r = 1+root@x
        pi = np.sqrt(np.prod(r)/n)
        return np.dot(x,x/mult)+8*T*(1-pi), 2*x/mult-4*T*pi*((1/r)@root)
    cons = [optimize.LinearConstraint(C,-1,np.inf),optimize.LinearConstraint(root,-.99999,np.inf)]
    # Floor on trial roots is for numerical smoothness; tangent LP below uses full cone.
    sol = optimize.minimize(lambda x:fg(x),np.zeros(h),jac=True,constraints=cons,method='SLSQP',
                            options={'ftol':2e-12,'maxiter':1000})
    val,grad = fg(sol.x)
    lp = optimize.linprog(grad,A_ub=-np.vstack([C,root]),b_ub=np.ones(2*h+2),bounds=(None,None))
    assert lp.success and np.min(1+C@sol.x)>-2e-8
    return val+lp.fun-grad@sol.x,val

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('mode',choices=['lp','proxy','energy'])
    ap.add_argument('primes',type=int,nargs='+')
    args = ap.parse_args()
    saved = {int(r['p']):r for r in csv.DictReader((HERE/'paley-220-pair-spread-census-rows.csv').open())}
    for p in args.primes:
        assert p<=10**7
        s = character(p)
        n = len(s)
        T = math.ceil(np.cbrt(n)-1e-10)
        z,roots = evolve(s,4*T)
        rootmean = np.mean((np.hypot(roots,2)+roots)/2)
        energy = z@z
        r = saved[p]
        if args.mode=='energy':
            lo,hi = energy_program(s,T)
            print(p,energy/4,lo,hi,r['norm_sq'],flush=True)
        elif args.mode=='proxy':
            z,_ = evolve(s,4*T,z)
            k = (math.hypot(2,z[0])-z[0])/2
            phi = abs(z)
            phi[0] = math.hypot(2,z[0])
            u,v = (phi+z)/2,(phi-z)/2
            u,v = u*np.sqrt(n)/u.sum(),v*np.sqrt(n)/v.sum()
            def deficit(a,b):
                return np.sqrt(n)-a[1:]@fft.irfft(fft.rfft(b)**2,n)[1:]
            newer = dict(norm_sq=z@z,kappa=k,product=k*rootmean,rho=rootmean,energy_b=energy,
                         deficit_minus=deficit(u,v),deficit_plus=deficit(v,u))
            print(p,newer,{k:float(v)-float(r[k]) for k,v in newer.items()},flush=True)
        else:
            if n>=1800:
                z,_ = evolve(s,256,z)
            up,un,um,uc,ue,_ = half(s,1,z)
            vp,vn,vm,vc,ve,_ = half(s,-1,z)
            values = dict(theta_plus=up,theta_minus=vp,norm_sq=un+vn,rho=rootmean,
                          product=vp*rootmean/np.sqrt(n),energy_b=energy)
            print(p,*[float(values[k])-float(r[k]) for k in values],um,vm,uc*vc/n,max(ue,ve),flush=True)

if __name__=='__main__':
    main()
