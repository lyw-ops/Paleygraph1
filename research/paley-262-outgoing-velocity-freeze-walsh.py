"""Binary64 replay on the invariant cells of the centered Walsh comparison."""
import json
from math import isqrt, log, sqrt

import numpy as np


def case(q):
    n = 2*q*q
    T = round(n**(1/3))
    T += int(T**3 < n)
    assert (T-1)**3 < n <= T**3
    a, b, L = isqrt(T), 4*T, T
    l, s, m = a+1, b-L, b-a-1
    scale = np.sqrt([1, q-1, q, n//2-q, n//2-q])
    j = scale/sqrt(n)
    e = np.eye(5)[0]
    axis = np.array([1,1,0,0,0])
    Vaxis = scale*(axis-q/n)/sqrt(q*(1-q/n))
    root_mode = scale*(e-axis/q)/sqrt(1-1/q)
    W = np.array([0,0,0,1,-1])/sqrt(2)
    R = np.column_stack([Vaxis,(root_mode-W)/sqrt(2)])
    Q = np.eye(5)-2*R@R.T
    K = Q-np.outer(j,j)
    np.testing.assert_allclose(K@K,np.eye(5)-np.outer(j,j),atol=2e-15)
    cold = np.zeros((b+2,5))
    phi = np.empty((b+1,5))
    warm = np.zeros(5)
    occ = np.zeros(5)
    width = 2*scale/sqrt(n*T)
    width[0] = 2
    theta = 0.1*(b-a)/sqrt(n)
    for t in range(b+1):
        phi[t] = np.hypot(cold[t],2*e)
        cold[t+1] = (cold[t]+K@phi[t])/2
        if t < b:
            act = np.hypot(warm,width)
            if t >= l:
                occ += np.where(warm < 0, width**2/(2*(act+abs(warm))), (warm+act)/2)
            warm = (warm+K@act)/2
    g = np.maximum(-cold[b]-abs(cold[a])-occ-theta*scale,0)
    g[0] = 0
    H = np.linalg.norm(g)
    v = g/H
    assert np.array_equal(v,np.eye(5)[1]) and np.all(cold[l:b,1]<0)
    signs = np.where(cold[b]>0,1.,-1.)
    signs[0] = 1
    assert np.array_equal(signs,[1,-1,-1,1,-1])
    slope = signs.copy()
    slope[0] = cold[b,0]/phi[b,0]
    U = Q*signs
    B = (np.eye(5)+U)/2
    omega = sqrt(8*log(T)/L)
    eig,basis = np.linalg.eigh((U+U.T)/2)
    slow_basis = basis[:,eig>=np.cos(omega)]
    beta = np.arcsin(np.linalg.svd(R[[0,3],:],compute_uv=False)[-1])
    vel = np.diff(cold,axis=0)
    hom = np.linalg.matrix_power(B,L)@vel[s]
    slow = -m*(v@slow_basis)@(slow_basis.T@hom)
    r = (phi-phi[b]-(cold[:-1]-cold[b])*slope)/2
    # Backward propagation of the test computes each signed forward term.
    w = v.copy()
    parts = dict(root=0.,mean=0.,initial_activity=0.,interior_activity=0.)
    for t in reversed(range(s,b)):
        parts["root"] += (w@K[:,0])*(slope[0]-signs[0])*vel[t,0]/2
        parts["mean"] -= (w@j)*(j@(signs*vel[t]))/2
        kr = K@r[t]
        if t == s:
            parts["initial_activity"] -= w@kr
        else:
            parts["interior_activity"] += (B.T@w-w)@kr
        w = B.T@w
    pieces = {name:-m*value for name,value in parts.items()}
    D = theta*(scale@v)
    C = occ@v
    prefix = (cold[l]+abs(cold[a]))@v
    Z = D+C+prefix
    outgoing = -m*(vel[b]@v)
    homogeneous = -m*(hom@v)
    drift = (vel[l:b]-vel[b]).sum(axis=0)@v
    total = sum(pieces.values())
    np.testing.assert_allclose(H,outgoing-Z-drift,atol=1e-9,rtol=1e-10)
    np.testing.assert_allclose(outgoing,homogeneous+total,atol=1e-8,rtol=1e-9)
    measured = dict(H=H, V=outgoing, Z=Z, E_v=drift, D=D, C=C, prefix=prefix,
                    homogeneous=homogeneous, slow=slow, correction=total, **pieces)
    unit = T**.25
    print(json.dumps(dict(q=q,n=n,T=T,L=L,eta=.1,omega=round(omega,9),
                          T_beta=round(T*beta,9), energy_over_sqrtT=round(cold[b]@cold[b]/sqrt(T),8),
                          over_T14={k:round(float(val/unit),8) for k,val in measured.items()}),
                     sort_keys=True))


if __name__ == "__main__":
    for size in (2**12,2**18,2**20):
        case(size)
