"""Two even Fourier LPs via a warm complementary basis and parametric simplex."""
import argparse
import importlib.util
from math import sqrt
from pathlib import Path
import warnings

import numpy as np
from scipy import linalg, optimize

spec = importlib.util.spec_from_file_location('orbit220', Path(__file__).with_name('paley-220-pair-spread-census-orbit.py'))
o = importlib.util.module_from_spec(spec)
spec.loader.exec_module(o)


def matrix(freq, support, cos):
    return cos[np.multiply.outer(freq, support) % len(cos)]


def solve_half(n, sign, side, active, cos):
    js = np.flatnonzero(sign == side)
    if not js.size:
        return np.ones(len(sign)), np.array([]), np.array([]), 0.
    B = matrix(active, js, cos)
    with warnings.catch_warnings():
        warnings.simplefilter('error', linalg.LinAlgWarning)
        lu = linalg.lu_factor(B, overwrite_a=True, check_finite=False)
    rhs = -np.ones(js.size)
    x = linalg.lu_solve(lu, rhs, check_finite=False)
    dual = linalg.lu_solve(lu, rhs, trans=1, check_finite=False)
    row = np.zeros(len(sign))
    row[0] = 1
    row[js] = x/2
    if sign[-1] == side:
        row[-1] *= 2
    spectrum = o.evenfft(row)
    err = max(abs(spectrum[active]).max(), abs(1+dual.sum()-spectrum[0]))
    return spectrum, x, dual, err


def ratio(num, den, direction):
    valid = direction & (den > 1e-12)
    ratios = np.full(len(num), np.inf)
    ratios[valid] = np.maximum(num[valid], 0)/den[valid]
    i = ratios.argmin()
    if not np.isfinite(ratios[i]):
        raise ArithmeticError('no leaving index')
    return i


def path_basis(n, s, z, cos):
    """Track perturbed rhs/cost to zero by primal and dual simplex pivots.

    h are inactive spectral slacks; q are active dual multipliers. The
    tableau is slack_N=h+D slack_I, dual_I=q-D.T dual_N. Shifts r,w make
    both feasible at sufficiently high mu, then transform with each pivot.
    """
    js = np.flatnonzero(s == 1)
    m = len(js)
    order = np.argsort(z[1:],kind='stable')+1
    I, N = np.sort(order[:m]), np.sort(order[m:])
    if not m:
        return I, N, 0
    B = matrix(I,js,cos)
    with warnings.catch_warnings():
        warnings.simplefilter('error',linalg.LinAlgWarning)
        fac = linalg.lu_factor(B, overwrite_a=True, check_finite=False)
    C = matrix(N,js,cos)
    D = np.asfortranarray(linalg.lu_solve(fac, C.T, trans=1, check_finite=False).T)
    del C
    h = 1-D.sum(axis=1)
    q = linalg.lu_solve(fac, -np.ones(m), trans=1, check_finite=False)
    return pivot(n,I,N,D,h,q)


def pivot(n,I,N,D,h,q):
    r = np.ones(len(h))
    w = np.ones(len(q))/sqrt(n)
    for pivots in range(3000):
        if min(h.min(),q.min()*sqrt(n)) > -2e-10:
            return np.sort(I), np.sort(N), pivots
        mh = np.divide(-h,r,out=np.full_like(h,-np.inf),where=r>1e-12)
        mq = np.divide(-q,w,out=np.full_like(q,-np.inf),where=w>1e-14)
        j, i = mh.argmax(), mq.argmax()
        mu = max(mh[j],mq[i])
        if mh[j]>=mq[i]:
            i = ratio(q+mu*w,D[j],D[j]>0)
        else:
            j = ratio(h+mu*r,-D[:,i],D[:,i]<0)
        pivot = D[j,i]
        col = D[:,i].copy()/pivot
        row = D[j].copy()
        for a in (h,r):
            v = -a[j]
            a += v*col
            a[j] = v/pivot
        for a in (q,w):
            v = a[i]/pivot
            a -= v*row
            a[i] = v
        # D' = D - col row, then replace the pivot row and column.
        D = linalg.blas.dger(-1., col, row, a=D, overwrite_a=1)
        D[:,i] = col
        D[j,:] = -row/pivot
        D[j,i] = 1/pivot
        I[i], N[j] = N[j], I[i]
    raise ArithmeticError('parametric simplex iteration cap')


def general_half(n,s,side,cos):
    """HiGHS for singular/degenerate warm bases; project origin on optimum face."""
    js = np.flatnonzero(s==side)
    if len(js)==0:
        return np.ones(len(s)),0.
    C = matrix(np.arange(1,len(s)),js,cos)
    res = optimize.linprog(-np.ones(len(js)), A_ub=-C, b_ub=np.ones(len(C)), bounds=(None,None),method='highs')
    if not res.success:
        raise ValueError(res.message)
    # Whiten pair masses using their Parseval weights; dual-positive active
    # constraints and objective define an affine superset of the optimal face.
    mult = np.where(js==n//2,1.,2.)
    W = np.sqrt(mult)
    A = np.vstack((W, C[-res.ineqlin.marginals>1e-8]*W))
    b = np.r_[-res.fun,-np.ones(len(A)-1)]
    y,_,rank,_ = linalg.lstsq(A,b,cond=1e-12)
    if (1+C@(W*y)).min() < -2e-8:
        Z = linalg.null_space(A,rcond=1e-12)
        L = (C*W)@Z
        slack = 1+C@(W*y)
        varying = np.linalg.norm(L,axis=1)>1e-10
        assert np.min(slack[~varying],initial=0)>-2e-8
        L,slack = L[varying],slack[varying]
        qp = optimize.minimize(lambda t:.5*(t@t), Z.T@(res.x/W-y), jac=lambda t:t,
                               constraints=[optimize.LinearConstraint(L,-slack,np.inf)],
                               method='SLSQP',options={'ftol':1e-13,'maxiter':500})
        if not qp.success:
            raise ValueError(qp.message)
        y += Z@qp.x
    x = W*y
    v = np.r_[1+x.sum(), 1+C@x]
    err = max(abs(v[0]-(1-res.fun)), -v.min(), abs(A@y-b).max())
    assert err < 2e-7
    return v,err


def calc(p):
    r, roots,z,s = o.run(p)
    n = r['n']
    cos = np.cos((2*np.pi/n)*np.arange(n))
    try:
        I,N,piv = path_basis(n,s,z,cos)
        U,_,du,eu = solve_half(n,s,1,I,cos)
        V,_,dv,ev = solve_half(n,s,-1,N,cos)
        emin = min(np.min(du,initial=1.),np.min(dv,initial=1.))
        err = max(eu,ev,-U.min(),-V.min(),abs(U[0]*V[0]/n-1))
        if emin < 1e-10 or err > 1e-7:
            raise ArithmeticError('non-strict or inaccurate basis')
        kind = 'LP-unique'
    except (ArithmeticError,linalg.LinAlgWarning,linalg.LinAlgError,ValueError):
        U,eu = general_half(n,s,1,cos)
        V,ev = general_half(n,s,-1,cos)
        err = max(eu,ev)
        kind, piv, emin = 'LP-face-QP', -1, None
    u, v = U/sqrt(n), V/sqrt(n)
    k = v[0]
    gap = U[0]*V[0]/n-1
    assert abs(gap)<2e-7
    zstar = u-v
    residual = sqrt(o.sq(.5*(o.evenfft(s*o.evenfft(o.activation(zstar)))/n-zstar)))
    dm, dp = o.deficits(u,v,n)
    return dict(**r, kind=kind, theta_plus=U[0], theta_minus=V[0], kappa=k, product=k*r['rho'],
                gap_rel=gap, gap_abs=n*gap, norm_sq=o.sq(u)+o.sq(v)-2, residual=residual,
                deficit_minus=dm, deficit_plus=dp, schur_error=max(abs(dm-o.sq(v)/k),abs(dp-o.sq(u)*k)),
                basis_error=err, min_dual=emin, pivots=piv, roots=roots)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--bound',type=int,default=20000)
    parser.add_argument('--test',type=int,nargs='+')
    parser.add_argument('--selected',type=int,nargs='+')
    args = parser.parse_args()
    if args.test:
        import time
        for p in args.test:
            t=time.monotonic()
            r=calc(p)
            print(p,r['kind'],r['pivots'],r['norm_sq'],r['product'],r['gap_rel'],round(time.monotonic()-t,3),flush=True)
    elif args.selected:
        o.saved(args.selected,'selected',calc,args.workers)
    else:
        o.saved([p for p in range(5,args.bound+1,4) if o.prime(p)],'small',calc,args.workers)
