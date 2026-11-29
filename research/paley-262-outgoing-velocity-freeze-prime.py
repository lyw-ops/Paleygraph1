"""Exact-input Arb ledgers. Floating Ritz vectors are only trial vectors."""
import json
from math import isqrt

import numpy as np
from flint import acb, arb, ctx


def vector(values):
    return np.array(list(values), dtype=object)


def norm(x):
    return sum((y**2 for y in x), arb(0)).sqrt()


def close(x):
    assert x.contains(0) and x.rad() < arb("1e-60"), x


def sign(x):
    if x > 0:
        return 1
    if x < 0 or x.is_zero():
        return -1
    raise ArithmeticError(f"unresolved sign {x}")


def slow_pair(Q, signs, v, hom, count, omega):
    """Certify the sharp arc |angle| <= omega by projection residual bounds."""
    n = len(v)
    eye = np.eye(n)
    U = np.column_stack([
        [float(x) for x in Q(signs * vector(map(arb, e)))] for e in eye
    ])
    eig, basis = np.linalg.eigh((U + U.T) / 2)
    cutoff = omega.cos()
    recon = vector([arb(0)] * n)
    inside = recon.copy()
    error = arb(0)
    for lam_approx, column in zip(eig, basis.T, strict=True):
        lam = arb(float(lam_approx))
        w = vector(arb(float(x)) for x in column)
        coef = w @ v
        shifted = (Q(signs*w) + signs*Q(w))/2 - lam*w
        gap = abs(lam-cutoff)
        assert gap > 0
        error += abs(coef)*norm(shifted)/gap
        recon += coef*w
        if lam > cutoff:
            inside += coef*w
    error += norm(v-recon)
    assert error < arb("1e-10"), error
    approx = -count * (hom @ inside)
    return approx + arb(0, (count*norm(hom)*error).upper())


def case(p):
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p)+1))
    n = (p-1)//2
    h = next(h for h in range(2,p) if len({pow(h,j,p) for j in range(p-1)}) == p-1)
    euler = [pow(1-pow(h,2*j,p),n,p) for j in range(n)]
    sym = [x if x != p-1 else -1 for x in euler]
    assert sym[0] == 0 and set(sym[1:]) == {-1,1} and sym[1:] == sym[:0:-1]
    T = next(t for t in range(1,n+1) if t**3 >= n)
    a, b, L = isqrt(T), 4*T, 2*T
    l, s, m = a+1, b-L, b-a-1
    theta = arb(b-a)/(200*arb(n).sqrt())

    def K(x):
        freq = [d*y for d,y in zip(sym,acb.dft(list(x)),strict=True)]
        return vector(y.real for y in acb.dft(freq,inverse=True))

    def Q(x):
        return K(x) + x.sum()/n

    zero = vector([arb(0)] * n)
    root = zero.copy()
    root[0] = arb(1)
    floor_sq = vector([arb(4)] + [arb(4)/(n*T)]*(n-1))
    states, phi = [zero], []
    z, occ = zero.copy(), zero.copy()
    for t in range(b+1):
        x = states[-1]
        phi.append(vector([(4+x[0]**2).sqrt(), *map(abs,x[1:])]))
        states.append((x+K(phi[-1]))/2)
        if t < b:
            act = vector((w+y**2).sqrt() for w,y in zip(floor_sq,z,strict=True))
            if t >= l:
                occ += (z+act)/2
            z = (z+K(act))/2
    raw = -states[b] - abs(states[a]) - occ - theta
    g = vector([arb(0)] + [u if sign(u)>0 else arb(0) for u in raw[1:]])
    H = norm(g)
    assert H > 0
    v = g/H
    support = [i for i in range(1,n) if g[i] > 0]
    visits = sum(sign(states[t][i])>0 for i in support for t in range(l,b))
    vel = [y-x for x,y in zip(states[:-1],states[1:],strict=True)]
    D = theta*v.sum()
    C = occ@v
    prefix = (states[l]+abs(states[a]))@v
    Z = D+C+prefix
    V = -m*(vel[b]@v)
    drift = sum(((vel[t]-vel[b])@v for t in range(l,b)),arb(0))
    close(V-Z-drift-H)

    signs = vector([arb(1)] + [arb(sign(y)) for y in states[b][1:]])
    slope = signs.copy()
    slope[0] = states[b][0]/phi[b][0]
    def B(x):
        return (x + Q(signs*x))/2

    r = [(y-phi[b]-slope*(x-states[b]))/2 for x,y in zip(states[:-1],phi,strict=True)]
    k = K(root)
    hom = vel[s].copy()
    parts = {name: zero.copy() for name in ("root", "mean", "initial_activity", "interior_activity")}
    for t in range(s,b):
        fr = ((slope[0]-signs[0])*vel[t][0]/2)*k
        fj = zero - (signs*vel[t]).sum()/(2*n)
        step_error = vel[t+1]-B(vel[t])-fr-fj-K(r[t+1]-r[t])
        for y in step_error:
            close(y)
        hom = B(hom)
        # Abel form: the starting -K r_s is propagated L-1 times.
        for name in parts:
            parts[name] = B(parts[name])
        parts["root"] += fr
        parts["mean"] += fj
        kr = K(r[t])
        if t == s:
            parts["initial_activity"] -= kr
        else:
            parts["interior_activity"] += B(kr)-kr
    for y in vel[b]-hom-sum(parts.values(),zero.copy()):
        close(y)
    pieces = {name: -m*(vector_value@v) for name,vector_value in parts.items()}
    homogeneous = -m*(hom@v)
    total = sum(pieces.values(),arb(0))
    omega = (8*arb(T).log()/L).sqrt()
    slow = slow_pair(Q, signs, v, hom, m, omega)
    close(V-homogeneous-total)
    assert visits == 0 and drift < 0
    if p == 149:
        assert V-Z > 0 and slow-Z-drift < 0 and homogeneous-Z-drift < 0
    elif p == 97:
        assert V-Z < 0 and slow-Z > 0 and homogeneous-Z > 0
    values = dict(H=H, energy=states[b]@states[b], D=D, C=C, prefix=prefix,
                  Z=Z, E_v=drift, V=V, homogeneous=homogeneous, slow=slow,
                  correction=total, true_less_debit=V-Z, slow_less_debit=slow-Z,
                  slow_less_debit_and_drift=slow-Z-drift, **pieces)
    print(json.dumps(dict(p=p, generator=h, T=T, a=a, l=l, b=b, L=L,
                          eta="1/200", omega=omega.str(10), bits=ctx.prec, support=support,
                          visit_incidences=visits, enclosure={k:x.str(10) for k,x in values.items()}),
                     sort_keys=True))


if __name__ == "__main__":
    ctx.prec = 768
    for prime in (97,149):
        case(prime)
