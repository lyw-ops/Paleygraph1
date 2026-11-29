"""Cold prime screen and signed ledger. All data from this program are binary64."""
import argparse
import json
from math import isqrt
from pathlib import Path
import sys
import runpy

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'python'))
from theta import paley_sign


def primes(bound):
    return [p for p in range(5, bound+1, 4) if all(p % j for j in range(2, isqrt(p)+1))]


def emit(**row):
    print(json.dumps(row, sort_keys=True, allow_nan=False), flush=True)


def orbit(p):
    n = (p-1)//2
    T = next(j for j in range(1, n+1) if j**3 >= n)
    a, b = isqrt(T), 4*T
    symbol = paley_sign(p)
    assert np.array_equal(symbol[1:], symbol[:0:-1])
    def K(u):
        return irfft(rfft(u)*symbol[:n//2+1], n=n)
    root = np.zeros(n)
    root[0] = 1
    warm = root*0
    cold = warm.copy()
    width = np.full(n, 2/np.sqrt(n*T))
    width[0] = 2
    occ = warm.copy()
    rows = []
    for t in range(b):
        phi = np.hypot(warm, width)
        if t == a:
            prefix = cold.copy()
        if t > a:
            occ += np.where(warm < 0, width**2/(2*(phi+abs(warm))), (phi+warm)/2)
            rows.append(cold)
        warm = (warm+K(phi))/2
        cold = (cold+K(np.hypot(cold, 2*root)))/2
    return n,T,a,b,K,K(root),prefix,np.array(rows),cold,occ


def witness(data, eta):
    n,T,a,b,K,k,prefix,rows,end,occ = data
    c = eta*(b-a)/np.sqrt(n)
    gap = -end-abs(prefix)-occ-c
    gap[0] = 0
    g = np.maximum(gap,0)
    H = np.linalg.norm(g)
    v = g/H if H else g
    assert np.allclose(rows[:,1:],rows[:,:0:-1],rtol=0,atol=1e-12)
    assert np.array_equal(g[1:]>0,g[:0:-1]>0)
    return c,gap,H,v


def ledger(data, eta, mode, details=False):
    n,T,a,b,K,k,prefix,x,end,occ = data
    c,gap,H,v = witness(data,eta)
    support = v>0
    N = len(x)
    m = np.where(x >= 0,1.,-1.)
    # Exactly paired masks even if a rounded mirror falls on another side of zero.
    mirror = np.minimum(np.arange(n),(-np.arange(n))%n)
    m = m[:,mirror]
    root = np.hypot(x[:,0],2)
    qp,qm = (root-x[:,0])/2,(root+x[:,0])/2
    eps = 2/root
    radius = T**.25/(np.log(2+T)*T*np.sqrt(max(1,support.sum())))
    if mode == 'fixed-negative':
        m[:,support] = -1
    if mode == 'four-block':
        for group in np.array_split(np.arange(N), min(4,N)):
            y = x[group][:,support]
            positive = (np.maximum(y,0)**2).sum(axis=0)
            negative = (np.minimum(y,0)**2).sum(axis=0)
            m[np.ix_(group,support)] = np.where(positive<=negative,-1,1)
    if mode == 'hysteresis':
        for j in range(1,N):
            small = support & (abs(x[j])<=radius)
            m[j,small] = m[j-1,small]
    m[:,0] = x[:,0]/root
    positive = m==1
    negative = m==-1
    err = abs(x)*(m*x<0)
    err[:,0] = 0
    inputs = negative*v
    names = ('plus','minus','mean','mark','boundary','Q','J','source','defect','increment','overlap')
    s = dict.fromkeys(names,0.)
    # Store the rows for each distinct aggregated terminal, one fixed schedule throughout.
    masks,ids = np.unique(inputs,axis=0,return_inverse=True)
    def back(f):
        u = f-f.mean()
        rs = np.zeros((N+1,2))
        L = np.empty_like(x)
        mu = np.zeros(N)
        rs[N] = [k@u,u[0]]
        for j in reversed(range(N)):
            L[j] = K(u)
            y = m[j]*L[j]
            mu[j] = y.mean()
            before = (u+y-mu[j])/2
            loss = ((u-before)@(u-before) + .5*((eps[j]*L[j,0])**2+n*mu[j]**2))
            np.testing.assert_allclose(u@u-before@before,loss,rtol=1e-11,atol=3e-14)
            u = before
            rs[j] = [k@u,u[0]]
        return rs,L,mu,u
    rv,Lv,muv,u = back(v)
    B = x[0]@u+abs(prefix)@v
    D,C = c*v.sum(),occ@v
    prev = None
    worst = 0.
    visit = (positive & support).any(axis=1)
    bulk_plus = np.zeros(N)
    raw_half = np.zeros(N)
    for j,idx in enumerate(ids):
        if prev != idx:
            rf,Lf,muf,_ = back(masks[idx])
        rp,rm = rf[:,0]-rf[:,1],(rv-rf)[:,0]+(rv-rf)[:,1]
        plus = 2*qp[j]*((k*positive[j])@Lf[j])
        minus = -2*qm[j]*((k*negative[j])@(Lv[j]-Lf[j]))
        mean = qp[j]*muf[j]-qm[j]*(muv[j]-muf[j])
        mark = k[0]*eps[j]*(2*Lf[j,0]-Lv[j,0])
        inc = qp[j]*(rp[j+1]-rp[j])+qm[j]*(rm[j+1]-rm[j])
        src = eps[j]*Lv[j,0]
        raw_half[j],bulk_plus[j] = inc,plus
        signed_plus = (plus+qp[j]*muf[j]+k[0]*eps[j]*Lf[j,0]
                       +2*qp[j]*(rp[j+1]-rp[j]))
        signed_minus = (minus-qm[j]*(muv[j]-muf[j])-k[0]*eps[j]*(Lv[j,0]-Lf[j,0])
                        +2*qm[j]*(rm[j+1]-rm[j]))
        worst = max(worst,abs(src-plus-minus-mean-mark-2*inc),
                    abs(eps[j]*Lf[j,0]-signed_plus),
                    abs(eps[j]*(Lv[j,0]-Lf[j,0])-signed_minus))
        for key,value in [('plus',plus),('minus',minus),('mean',mean),('mark',mark),
                          ('increment',inc),('source',src),('defect',err[j]@Lv[j])]:
            s[key] += value
        s['overlap'] = max(s['overlap'],abs(Lf[j]@(Lv[j]-Lf[j])))
        if j==0:
            s['boundary'] -= qp[j]*rp[j]+qm[j]*rm[j]
        else:
            s['Q'] += (qp[j-1]-qp[j])*rp[j]+(qm[j-1]-qm[j])*rm[j]
            dr,ds = oldrf[j]-rf[j]
            s['J'] += -x[j-1,0]*dr-root[j-1]*ds
        if j==N-1:
            s['boundary'] += qp[j]*rp[N]+qm[j]*rm[N]
        prev,oldrf = idx,rf
    affine = H+B+D+C+s['source']+s['defect']
    restored = H+B+D+C+sum(s[z] for z in ('plus','minus','mean','mark','defect'))+2*sum(s[z] for z in ('J','Q','boundary'))
    abel = s['increment']-s['J']-s['Q']-s['boundary']
    worst = max(worst,abs(affine),abs(restored),abs(abel))
    assert worst < 1e-10
    extra = {}
    if details:
        assert mode == 'honest'
        # On the complement of visiting times the original unsplit terminal is static plus.
        mu_corr = qp*muv
        root_corr = k[0]*eps*Lv[:,0]
        static_half = qp*np.diff(rv[:,0]-rv[:,1])
        rhs = (eps*Lv[:,0])[visit].sum() + (2*static_half+root_corr+mu_corr)[~visit].sum()
        reduced = H+B+C+D+bulk_plus[~visit].sum()
        np.testing.assert_allclose(reduced,-rhs,rtol=0,atol=1e-12)
        extra.update(visit_times=int(visit.sum()),reduced_without_visits=reduced,
                     nonvisit_rectangle=bulk_plus[~visit].sum(),visit_source=(eps*Lv[:,0])[visit].sum())
        slices = []
        for length in sorted({0,1,int(T**.375/np.log(2+T)),int(np.sqrt(T)/np.log(2+T)),N//2,N}):
            start = N-length
            remove = support & (x[start:] >= 0).any(axis=0)
            displacement = np.abs(np.diff(np.vstack((x[start:],end)),axis=0)).sum(axis=0)
            removed = H*np.linalg.norm(v[remove])
            assert removed<=np.linalg.norm(displacement)+1e-12
            retained = v*(~remove)
            restricted_H = H*np.linalg.norm(retained)
            if restricted_H:
                retained /= np.linalg.norm(retained)
            np.testing.assert_allclose(H**2,removed**2+restricted_H**2,atol=1e-14)
            rs,obs,_,ul=back(retained)
            restricted_B = x[0]@ul+abs(prefix)@retained
            restricted_D = c*retained.sum()
            restricted_C = occ@retained
            np.testing.assert_allclose(restricted_H+restricted_B+restricted_C+restricted_D+
                                       eps@obs[:,0],0,atol=1e-12)
            assert not (positive[start:] & (retained>0)).any()
            for t in range(start,N):
                assert H*np.linalg.norm(v*positive[t])<=np.linalg.norm(x[t]-end)+1e-12
            slices.append(dict(length=length,removed=removed,restricted_H=restricted_H,
                               restricted_B=restricted_B,restricted_C=restricted_C,restricted_D=restricted_D,
                               restricted_static_half=(qp*np.diff(rs[:,0]-rs[:,1]))[start:].sum(),
                               intact_moving_half=raw_half[start:].sum(),intact_static_half=static_half[start:].sum()))
        extra['slices']=slices
    return dict(**extra,**s,B=B,C=C,D=D,H=H,energy=end@end,max_residual=worst,
                centered_absolute_price=np.linalg.norm(err-err.mean(axis=1)[:,None],axis=1).sum(),
                block_square_price=np.sqrt(N)*np.linalg.norm(err),mode=mode)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['screen','ledger'])
    parser.add_argument('--bound',type=int,default=12000)
    parser.add_argument('--full-through',type=int,default=2273)
    args = parser.parse_args()
    special = [5077,6257,6673,10069]
    if args.action=='ledger':
        warm_orbit = runpy.run_path(str(Path(__file__).with_name(
            'paley-259-receiverwise-mixed-marks-check.py')))['orbit']
        checked = primes(args.full_through)
        worst = 0.
        for p in sorted(set(checked+special)):
            data=orbit(p)
            for eta in (.005,.0001):
                row=ledger(data,eta,'honest',details=p in special)
                worst=max(worst,row['max_residual'])
                if p in special:
                    warm=warm_orbit(p,eta,True)
                    mixed=warm['ledgers']['soft']
                    wz=sum(mixed[k] for k in ('inside','exterior','mean','mark'))+2*sum(
                        mixed[k] for k in ('endpoint','J','coef'))
                    diff=(warm['B0']+wz-warm['e'])-(row['B']+row['source'])
                    np.testing.assert_allclose(diff,0,atol=1e-12)
                    row.update(warm_B=warm['B0'],warm_restored_source=wz,warm_error=warm['e'],
                               warm_cold_difference=diff)
                    emit(p=p,eta=eta,**row)
                    for mode in ('fixed-negative','hysteresis','four-block'):
                        emit(p=p,eta=eta,**ledger(data,eta,mode))
        emit(full_through=args.full_through,primes=len(checked),extra=special,
             thresholds=[.005,.0001],worst_honest_residual=worst)
        return
    eligible=primes(args.bound)
    for_screen = {}
    for p in eligible:
        data = orbit(p)
        n,T,a,b,_,_,_,x,_,_ = data
        for eta in (.005,.0001):
            c,gap,H,v=witness(data,eta)
            stats=for_screen.setdefault(eta,dict(nonempty=0,ever_positive=[],switched=[],
                      exact_float_zero_sites=0,max_switches=0,min_abs_height=None,min_abs_gap=None,
                      max_visit_first_only=None,max_visit_full_main=None,changed_positive_parts=0,
                      positive_sites=0,switched_sites=0,max_visit_times=0,max_visit_runs=0,max_last_visit_offset=None))
            site=np.flatnonzero(v)
            vals=x[:,site]
            if len(site):
                stats['nonempty']+=1
                magnitude=float(abs(vals).min())
                last=stats['min_abs_height']
                stats['min_abs_height']=min(last,magnitude) if last is not None else magnitude
            margin=float(abs(gap[1:]).min())
            last=stats['min_abs_gap']
            stats['min_abs_gap']=min(last,margin) if last is not None else margin
            active=(vals>0).any(axis=1)
            runs=int(active[0])+int(np.count_nonzero(active[1:] & ~active[:-1]))
            stats['max_visit_times']=max(stats['max_visit_times'],int(active.sum()))
            stats['max_visit_runs']=max(stats['max_visit_runs'],runs)
            if active.any():
                current=int(np.flatnonzero(active)[-1])
                last=stats['max_last_visit_offset']
                stats['max_last_visit_offset']=max(last,current) if last is not None else current
            pos=(vals>0).any(axis=0)
            # Zeros have a separate class; a strict switch here is adjacent opposite signs.
            flips=(vals[:-1]*vals[1:]<0).sum(axis=0)
            stats['max_switches']=max(stats['max_switches'],int(flips.max(initial=0)))
            stats['exact_float_zero_sites']+=int((vals==0).any(axis=0).sum())
            stats['positive_sites']+=int(pos.sum())
            stats['switched_sites']+=int((flips>0).sum())
            if pos.any():
                stats['ever_positive'].append(p)
                full=ledger(data,eta,'honest')
                first=-sum(full[key] for key in ('B','D','C','plus'))
                main=first-full['minus']-2*(full['J']+full['Q'])
                stats['changed_positive_parts']+=int(abs(max(first,0)-max(main,0))>1e-12)
                for key,value in [('max_visit_first_only',first),('max_visit_full_main',main)]:
                    last=stats[key]
                    stats[key]=max(last,value) if last is not None else value
            if flips.any():
                stats['switched'].append(p)
            if p in special:
                histories=[]
                for j in np.flatnonzero(pos & (site<=n//2)):
                    times=np.flatnonzero(vals[:,j]>0)+a+1
                    changes=np.flatnonzero(vals[:-1,j]*vals[1:,j]<0)+a+2
                    histories.append(dict(i=int(site[j]),positive_times=times.tolist(),
                                          switch_times=changes.tolist(),gap=gap[site[j]]))
                emit(p=p,eta=eta,sites=len(site),histories=histories)
    for eta,stats in for_screen.items():
        emit(bound=args.bound,primes=len(eligible),eta=eta,**stats)


if __name__=='__main__':
    main()
