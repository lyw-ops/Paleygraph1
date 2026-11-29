"""R259 actual prime forward screens and signed inversion-atom ledgers."""
import argparse
import json
import sys
from itertools import chain
from math import isqrt, sqrt
from pathlib import Path

import numpy as np
from scipy.fft import irfft, rfft
from scipy.special import expit

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from theta import paley_sign


def near(a, b, tol=2e-10):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def orbit(p, eta, full):
    symbol = paley_sign(p)
    n = len(symbol)
    T = next(j for j in range(1, n+1) if j**3 >= n)
    a, b = isqrt(T), 4*T
    mirror = (-np.arange(n)) % n
    assert np.array_equal(symbol, symbol[mirror])
    spectrum = symbol[:n//2+1]

    def K(arr):
        return irfft(rfft(arr, axis=-1) * spectrum, n=n, axis=-1)

    width = np.full(n, 2/sqrt(n*T))
    width[0] = 2
    root = np.zeros(n)
    root[0] = 1
    k = K(root)
    near(k[0], -1/n)
    warm, cold, occ = (np.zeros(n) for _ in range(3))
    states = []
    for t in range(b):
        phi = np.hypot(warm, width)
        if t == a:
            prefix = cold.copy()
        if t == a+1:
            start = warm.copy()
        if t > a:
            occ += np.exp(np.arcsinh(warm/width))*width/2
            if full:
                states.append(warm)
        warm = (warm+K(phi))/2
        cold = (cold+K(np.hypot(cold, 2*root)))/2
    near(cold, cold[mirror])
    c = eta*(b-a)/sqrt(n)
    g = np.maximum(-cold-abs(prefix)-occ-c, 0)
    g[0] = 0
    H = np.linalg.norm(g)
    v = g/H if H else g
    S = np.flatnonzero(v)
    assert np.array_equal(v > 0, v[mirror] > 0)
    rep = S[S <= mirror[S]]
    mirrorrep = mirror[rep]
    multi = 1+(rep != mirrorrep).astype(int)
    weight = v[rep]*np.sqrt(multi)
    E = float(cold @ cold)
    debit = dict(C=float(occ @ v), D=float(c*v.sum()))
    out = dict(p=p, eta=eta, T=T, sites=len(S), atoms=len(rep),
               singletons=int((multi == 1).sum()), H=H, E=E, **debit)
    if not len(rep):
        near(H, 0)
        out['empty'] = True
        return out
    def angles():
        z = np.zeros(n)
        for t in range(b):
            if t > a:
                yield np.arcsinh(z[rep]/width[rep])-np.arcsinh(z[0]/2)
            if full:
                if t >= a and t+1 < b:
                    z = states[t-a]
            elif t+1 < b:
                z = (z+K(np.hypot(z, width)))/2

    angles = np.stack(list(angles()))
    plus = expit(-2*angles)
    minus = expit(2*angles)
    diff = np.diff(plus, axis=0)
    V = np.linalg.norm(diff*weight, axis=1).sum()
    W = np.linalg.norm(abs(diff).sum(axis=0)*weight)
    # Square proxy includes both sites in each nonsingleton atom.
    prices = np.exp(np.stack((2*angles, -2*angles)))*multi*k[rep]**2
    length = len(angles)
    cuts = sorted(set([0, length//4, length//2, 3*length//4, length]))
    pieces = list(zip(cuts, cuts[1:]))
    opts = [np.ones(length), np.zeros(length)]
    for left in cuts[1:-1]:
        step = (np.arange(length) < left).astype(float)
        opts.extend((step, 1-step))
    choices = np.stack(opts)
    costs = choices @ (prices[0]-prices[1]) + prices[1].sum(axis=0)
    best = choices[costs.argmin(axis=0)].T
    fixed = np.broadcast_to(prices[0].sum(axis=0) <= prices[1].sum(axis=0), angles.shape)
    instant = angles <= 0
    common = np.empty_like(instant)
    for left, right in pieces:
        common[left:right] = prices[0,left:right].sum() <= prices[1,left:right].sum()
    schedules = dict(plus=np.ones_like(plus), minus=np.zeros_like(plus),
                     fixed=fixed, shared=common, short=best, instant=instant, soft=plus)
    out.update(V=float(V), W=float(W), amplitude_frob=float(np.linalg.norm(minus*weight)),
               crossing_atoms=int(np.any(np.diff(instant,axis=0),axis=0).sum()),
               crossing_events=int(np.count_nonzero(np.diff(instant,axis=0))),
               min_lambda=float(plus.min()), grid=[a+1+x for x in cuts[1:-1]],
               price={}, switches={}, minus_cells={})
    if full:
        out['jump_nuclear'] = float(np.linalg.svd(diff*weight, compute_uv=False).sum())
        out['amplitude_nuclear'] = float(np.linalg.svd(minus*weight, compute_uv=False).sum())
    for name, sol in schedules.items():
        if name != 'soft':
            out['price'][name] = float(np.where(sol, prices[0], prices[1]).sum())
            out['switches'][name] = int(np.count_nonzero(np.diff(sol,axis=0)))
            out['minus_cells'][name] = int((sol == 0).sum())
    if not full:
        return out

    # Each row starts with the full weighted mirror atom (one site at a fixed point).
    u = np.zeros((len(rep),n))
    ix = np.arange(len(rep))
    u[ix,rep] = v[rep]
    u[ix,mirrorrep] = v[mirrorrep]
    u -= u.mean(axis=1)[:,None]
    summaries = []
    source = affine = mix_inside_max = marked_resid = 0.
    for j in reversed(range(length)):
        z = states[j]
        phi = np.hypot(z,width)
        gamma = np.arcsinh(z/width)
        eps = width/phi
        m = z/phi
        qs = np.exp([-gamma[0],gamma[0]])
        near(np.prod(qs),1)
        obs = K(u)
        mh = obs*m
        mu = mh.mean(axis=1)
        before = (u+mh-mu[:,None])/2
        r, s = before @ k, before[:,0]
        rn, sn = u @ k, u[:,0]
        R = np.stack((r-s,r+s))
        Rn = np.stack((rn-sn,rn+sn))
        qs2 = qs[:,None]
        # exp(+-gamma)*epsilon is the stable evaluation of 1+-m.
        coeff = np.stack((qs[0]*np.exp(gamma), -qs[1]*np.exp(-gamma)))*eps*k
        total = coeff @ obs.T
        mark = coeff[:,:1]*obs[:,0]
        inside = coeff[:,rep]*obs[ix,rep]+coeff[:,mirrorrep]*obs[ix,mirrorrep]*(multi-1)
        outside = total-mark-inside
        actual_src = eps[0]*rn
        M = np.stack((qs[0]*mu, -qs[1]*mu))
        resid = total + M + 2*qs2*(Rn-R)-actual_src
        marked_resid = max(marked_resid,float(abs(resid).max()))
        near(resid,0)
        mix_inside = plus[j]*inside[0]+minus[j]*inside[1]
        mix_inside_max = max(mix_inside_max,float(abs(mix_inside).max()))
        near(mix_inside,0)
        # Check the signed slope difference including all intermediate donors.
        den = np.cosh(gamma[0])-m[rep]*np.sinh(gamma[0])
        comm = ((obs*(m[None,:]-m[rep,None])) @ k)/den
        near(plus[j]*total[0]+minus[j]*total[1],comm)
        source += actual_src.sum()
        affine += np.sum(obs.sum(axis=0)[1:]*eps[1:]*width[1:])/2
        summaries.append((qs2,R,Rn,inside,outside,mark,M))
        u = before
    summaries.reverse()
    B0 = prefix @ u.sum(axis=0)+abs(prefix) @ v
    endpoint = (warm-cold) @ v+(prefix-start) @ u.sum(axis=0)
    e = endpoint-affine
    near(H+B0+debit['D']+debit['C']+source,e)
    out.update(source=float(source), B0=float(B0), e=float(e), affine=float(affine),
               endpoint=float(endpoint), mix_inside_max=mix_inside_max, marked_resid=marked_resid,
               ledgers={})
    # The exact interval of integrated signed inside attainable by a static mixture.
    integrated = sum(row[3] for row in summaries)
    signed_rows = np.stack([row[3] for row in summaries])
    signed_choices = choices @ (signed_rows[:,0]-signed_rows[:,1])+integrated[1]
    for name, count in [('signed_fixed',2),('signed_short',len(choices))]:
        chosen = abs(signed_choices[:count]).argmin(axis=0)
        plan = choices[chosen].T
        schedules[name] = plan
        out[name+'_abs'] = float(abs(signed_choices[chosen,ix]).sum())
        out['switches'][name] = int(np.count_nonzero(np.diff(plan,axis=0)))
        out['minus_cells'][name] = int((plan==0).sum())
    lo, hi = integrated.min(axis=0), integrated.max(axis=0)
    desired = np.clip(0.,lo,hi)
    den = integrated[0]-integrated[1]
    theta = np.divide(desired-integrated[1],den,out=np.zeros_like(den),where=den!=0)
    near(theta,np.clip(theta,0,1))
    schedules['balanced'] = np.broadcast_to(theta,plus.shape)
    out.update(static_nonbrackets=int(np.count_nonzero((lo>0)|(hi<0))),
               static_nearest_abs=float(abs(desired).sum()),
               aggregate_interval=[float(lo.sum()),float(hi.sum())])
    out['events'] = {}
    for name, sol in schedules.items():
        if name in ('signed_short','instant'):
            times, columns = np.nonzero(np.diff(sol,axis=0))
            out['events'][name] = [[int(rep[c]),a+2+int(t),int(sol[t+1,c])]
                                   for t,c in zip(times,columns)]
        parts = dict(inside=0., exterior=0., mark=0., mean=0., endpoint=0., J=0., coef=0.)
        for j,(q,R,Rn,ins,ext,mark,mean) in enumerate(summaries):
            lam = np.stack((sol[j],minus[j] if name=='soft' else 1.-sol[j]))
            for key, val in zip(('inside','exterior','mark','mean'),(ins,ext,mark,mean)):
                parts[key] += np.sum(lam*val)
            if j == 0:
                parts['endpoint'] -= np.sum(lam*q*R)
            if j == length-1:
                parts['endpoint'] += np.sum(lam*q*Rn)
            if j:
                parts['coef'] += np.sum((qold-q)*R*lam)
                parts['J'] += np.sum(qold*R*(old-lam))
            qold,old = q,lam
        total = sum(parts[k] for k in ('inside','exterior','mark','mean'))+2*sum(
            parts[k] for k in ('endpoint','J','coef'))
        near(total,source)
        parts['joint'] = -B0-debit['D']-debit['C']-parts['exterior']-2*parts['J']
        parts['source_resid'] = float(total-source)
        if name == 'balanced':
            near(parts['inside'],desired.sum())
            near(parts['J'],0.)
        out['ledgers'][name] = parts
    soft = out['ledgers']['soft']
    fixedplus = out['ledgers']['plus']
    direct = sum(np.sum((q[1]*(Rn[1]-R[1])-q[0]*(Rn[0]-R[0]))*minus[j])
                 for j,(q,R,Rn,*_) in enumerate(summaries))
    near(direct,sum(soft[k]-fixedplus[k] for k in ('coef','endpoint','J')))
    phase_max = max(max(float(q[0,0]),float(q[1,0])) for q,*_ in summaries)
    assert abs(direct) < (4*phase_max)*out['amplitude_nuclear']+1e-12
    out['rebased_increment'] = float(direct)
    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--full', nargs='*', type=int, default=[])
    parser.add_argument('--screen', nargs='*', type=int, default=[])
    parser.add_argument('--eta', type=float, default=.005)
    args = parser.parse_args()
    for prime, full in chain(((p,True) for p in args.full), ((p,False) for p in args.screen)):
        print(json.dumps(orbit(prime,args.eta,full), sort_keys=True, allow_nan=False), flush=True)
