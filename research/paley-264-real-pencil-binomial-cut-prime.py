"""Exact-input finite mean scores with outward Arb projector error bounds."""
import json
from math import isqrt

import numpy as np
from flint import acb, arb, ctx


def vec(values):
    return np.array(list(values), dtype=object)


def norm(x):
    return sum((v**2 for v in x), arb(0)).sqrt()


def assigned(x):
    if x > 0:
        return 1
    if x < 0 or x.is_zero():
        return -1
    raise ValueError(f"undecided sign {x}")


def certified_projection(pencil, approx, cutoff, receiver):
    # As in the R262 sharp-arc replay, certify each dyadic trial by its residual.
    values, basis = np.linalg.eigh(approx)
    recon = vec([arb(0)]*len(receiver))
    kept = recon.copy()
    error = arb(0)
    for eig, column in zip(values, basis.T, strict=True):
        lam = arb(float(eig))
        y = vec(arb(float(value)) for value in column)
        dist = abs(abs(lam)-cutoff)
        assert dist > 0
        coef = y@receiver
        error += abs(coef)*norm(pencil(y)-lam*y)/dist
        recon += coef*y
        if abs(lam) < cutoff:
            kept += coef*y
        else:
            assert abs(lam) > cutoff
    return kept, (error+norm(receiver-recon)).upper()


def case(p):
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    n = (p-1)//2
    h = next(g for g in range(2, p) if len({pow(g,k,p) for k in range(p-1)}) == p-1)
    symbol = [pow((1-pow(h,2*k,p)) % p, n, p) for k in range(n)]
    symbol = [s if s != p-1 else -1 for s in symbol]
    assert symbol[0] == 0 and set(symbol[1:]) == {-1, 1} and symbol[1:] == symbol[:0:-1]

    def K(y):
        freq = [z*d for z, d in zip(acb.dft(list(y)), symbol, strict=True)]
        return vec(z.real for z in acb.dft(freq, inverse=True))

    def center(y):
        return y-sum(y, arb(0))/n

    T = next(t for t in range(1, n+1) if t**3 >= n)
    a, b, s = isqrt(T), 4*T, 3*T
    l, m = a+1, b-a-1
    theta = (b-a)/(200*arb(n).sqrt())
    zero = vec([arb(0)]*n)
    x, phi = [zero.copy()], []
    z, occupation = zero.copy(), zero.copy()
    warm_floor4 = vec([arb(4)]+[arb(4)/(n*T)]*(n-1))
    for t in range(b+1):
        state = x[t]
        phi.append(vec([(state[0]**2+4).sqrt(), *map(abs, state[1:])]))
        x.append((state+K(phi[t]))/2)
        if t < b:
            warm_phi = vec((value**2+floor).sqrt()
                           for value, floor in zip(z, warm_floor4, strict=True))
            if t >= l:
                occupation += (z+warm_phi)/2
            z = (z+K(warm_phi))/2
    raw = -x[b]-abs(x[a])-occupation-theta
    hinge = vec([arb(0)]+[value if assigned(value)>0 else arb(0) for value in raw[1:]])
    H = norm(hinge)
    assert H > 0
    v = hinge/H
    support = [i for i in range(n) if hinge[i] > 0]
    assert all(assigned(x[t][i]) == -1 for t in range(l,b) for i in support)
    vel = [y-z0 for z0, y in zip(x[:-1], x[1:], strict=True)]
    D, Cv, prefix = theta*v.sum(), occupation@v, (x[l]+abs(x[a]))@v
    Z = D+Cv+prefix
    drift = sum(((vel[t]-vel[b])@v for t in range(l,b)), arb(0))
    ledger = H+m*(vel[b]@v)+Z+drift
    assert ledger.contains(0) and ledger.rad() < arb("1e-60")

    slope = vec([x[b][0]/phi[b][0]]+[arb(assigned(value)) for value in x[b][1:]])
    def S(y):
        return center(slope*center(y))

    def pencil(y):
        sy = S(y)
        return K(y)-2*sy+S(K(sy))

    col = np.fft.ifft(symbol).real
    i = np.arange(n)
    k = col[(i[:, None]-i) % n]
    proj = np.eye(n)-1/n
    ss = proj@(np.array(slope, dtype=float)[:, None]*proj)
    approx = k-2*ss+ss@k@ss
    rho = 1/(T*arb(T+2).log())**2
    y, err = certified_projection(pencil, approx, rho, center(v))
    assert err < arb("1e-8")
    mean = phi[b].sum()/(2*arb(n).sqrt())
    qb = center(slope)/arb(n).sqrt()
    hom = vel[s]
    for _ in range(T):
        hom = (hom+K(slope*hom))/2

    def score(vector):
        return (vector@y)+arb(0, (norm(vector)*err).upper())

    inner_mean = score(m*mean*qb)
    inner_true = score(-m*vel[b])
    inner_hom = score(-m*hom)
    correction = -m*(vel[b]-hom)@v
    scores = dict(H=H, D=D, C_v=Cv, prefix=prefix, Z=Z, E_v=drift,
                  whole_activity=correction, true_inner=inner_true, mean_inner=inner_mean,
                  homogeneous_inner_before_input_cut=inner_hom)
    if p == 97:
        assert inner_mean > arb(".07") and inner_true > arb(".06")
    else:
        assert p == 389 and inner_mean < arb("-.025") and inner_true < arb("-.025")
    return dict(p=p, generator=h, T=T, eta="1/200", bits=ctx.prec, visit_rows=0,
                support=support, score_unit="unscaled",
                intervals={name: value.str(8) for name, value in scores.items()})


if __name__ == "__main__":
    ctx.prec = 512
    for prime in (97, 389):
        print(json.dumps(case(prime), sort_keys=True))
