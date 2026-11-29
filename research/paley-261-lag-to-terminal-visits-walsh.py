"""Binary64 five-cell arithmetic for the separate coherent-reflection comparison."""

import json
from math import isqrt, sqrt

import numpy as np


def case(m):
    n = 2*m*m
    T = int(round(n**(1/3)))
    T += (T**3 < n)
    assert (T-1)**3 < n <= T**3
    a, b = isqrt(T), 4*T
    l, d = a+1, b-a
    ext = n-2*m
    sizes = np.array([1, m-1, m, ext//2, ext//2])
    scale = np.sqrt(sizes)
    j = scale/sqrt(n)
    axis = np.array([1, 1, 0, 0, 0])
    V = scale*(axis-m/n)/sqrt(m*(1-m/n))
    root = np.array([1, 0, 0, 0, 0])
    U = scale*(root-axis/m)/sqrt(1-1/m)
    W = np.array([0, 0, 0, 1, -1])/sqrt(2)
    K = np.eye(5) - np.outer(j, j) - 2*np.outer(V, V) - np.outer(U-W, U-W)
    np.testing.assert_allclose(K@K, np.eye(5)-np.outer(j,j), atol=2e-15)
    cold = np.zeros((b+2, 5))
    warm = np.zeros(5)
    floor = 2*scale/sqrt(n*T)
    floor[0] = 2
    occ = np.zeros(5)
    phi = np.zeros((b+1, 5))
    for t in range(b+1):
        phi[t] = np.hypot(cold[t], 2*root)
        cold[t+1] = (cold[t]+K@phi[t])/2
        if t < b:
            act = np.hypot(warm, floor)
            if t >= l:
                occ += np.where(warm < 0, floor**2/(2*(act+abs(warm))), (act+warm)/2)
            warm = (warm+K@act)/2
    theta = 0.1*d/sqrt(n)
    g = np.maximum(-cold[b]-abs(cold[a])-occ-theta*scale, 0)
    g[0] = 0
    H = np.linalg.norm(g)
    v = g/H
    assert np.array_equal(v,[0,1,0,0,0]) and np.all(cold[l:b+1,1] < 0)
    # Compare every earlier time to b. Use the full lag law with outgoing b+1.
    t = slice(l,b)
    vel = np.diff(cold,axis=0)
    state_delta = cold[b] - cold[t]
    phi_delta = phi[b] - phi[t]
    root_loss = (state_delta[:,0]**2 - phi_delta[:,0]**2)/2
    mean_loss = (phi_delta@j)**2/2
    speed_loss = np.sum((vel[b]-vel[t])**2,axis=1)
    bulk_loss = np.sum(abs(cold[b,1:]*cold[t,1:])-cold[b,1:]*cold[t,1:],axis=1)
    full = speed_loss+root_loss+mean_loss+bulk_loss
    full_direct = np.sum(state_delta**2,axis=1) - np.sum((cold[b+1]-cold[l+1:b+1])**2,axis=1)
    np.testing.assert_allclose(full_direct, full, atol=3e-12, rtol=2e-8)
    # The backward uses the actual honest cold signs on all cells.
    u = v - j*(j@v)
    col = K@root
    first = 0.
    for s in reversed(range(l,b)):
        row = K@u
        mask = np.where(cold[s]>0, 1., -1.)
        mask[0] = cold[s,0]/phi[s,0]
        first += (phi[s,0]-cold[s,0])*np.dot(col[1:]*(mask[1:]>0), row[1:])
        tmp = mask*row
        u = (u+tmp-j*(j@tmp))/2
    B = cold[l]@u + abs(cold[a])@v
    D, C = theta*(scale@v), occ@v
    gamma = sqrt(2)-1
    numbers = dict(full_drop_sum=full.sum(), limit_full=64/3*((1-1/sqrt(2))*gamma)**2,
                   bulk_flip_loss=bulk_loss.sum(), speed_loss=speed_loss.sum(),
                   root_loss=root_loss.sum(), mean_loss=mean_loss.sum(),
                   E_over_sqrtT=cold[b]@cold[b]/sqrt(T), first_over_T14=first/T**.25,
                   H_over_T14=H/T**.25, main_over_T14=(-B-D-C-first)/T**.25)
    print(json.dumps(dict(m=m, n=n, T=T, eta=0.1, approx={k:float(f"{v:.9g}") for k,v in numbers.items()}),
                     sort_keys=True),flush=True)


if __name__ == "__main__":
    for size in (2**10, 2**14, 2**18, 2**20):
        case(size)
