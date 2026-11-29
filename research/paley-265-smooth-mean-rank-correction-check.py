"""Outward finite-prime checks of the smooth score and its first resolvent insertion."""
import json
from math import isqrt

import numpy as np
from flint import acb, acb_mat, arb, arb_mat, ctx
from scipy.linalg import qr


def column(entries):
    return arb_mat([[x] for x in entries])


def diagonal(entries):
    n = len(entries)
    return arb_mat([[entries[i] if i == j else 0 for j in range(n)] for i in range(n)])


def dot(x, y):
    return (x.transpose() * y)[0, 0]


def positive_part(x):
    if x > 0:
        return x
    assert x < 0 or x.is_zero(), x
    return arb(0)


def agrees(x, y):
    for err in (x - y).entries():
        assert err.contains(0) and abs(err) < arb("1e-45"), err


def prime_case(p):
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p) + 1))
    n = (p - 1) // 2
    T = next(t for t in range(1, n + 1) if t**3 >= n)
    a, b, s = isqrt(T), 4*T, 3*T
    l, d, m = a + 1, b - a, b - a - 1
    eta = arb(119)/1000
    theta = eta*d/arb(n).sqrt()
    gen = next(h for h in range(2, p) if len({pow(h, k, p) for k in range(p-1)}) == p-1)
    symbol = [pow((1-pow(gen, 2*k, p)) % p, n, p) for k in range(n)]
    symbol = [s if s != p-1 else -1 for s in symbol]
    assert symbol[0] == 0 and symbol[1:] == symbol[:0:-1] and set(symbol[1:]) == {-1, 1}
    cosines = [(arb(2*k)/n).cos_pi() for k in range(n)]
    kernel = [sum(symbol[k]*cosines[k*i % n] for k in range(n))/n for i in range(n)]
    K = arb_mat([[kernel[(i-j) % n] for j in range(n)] for i in range(n)])
    eye = diagonal([1]*n)
    j = column([1/arb(n).sqrt()]*n)
    J = j*j.transpose()
    P = eye-J
    agrees(K*K, P)

    zero = column([0]*n)
    cold, phi, warm = [zero], [], zero
    occ = zero
    floor4 = [arb(4)] + [arb(4)/(n*T)]*(n-1)
    for t in range(b+1):
        x = cold[-1]
        f = column([(4+x[0, 0]**2).sqrt()] + [abs(value) for value in x.entries()[1:]])
        phi.append(f)
        cold.append((x+K*f)/2)
        if t < b:
            fw = column((z**2+width).sqrt() for z, width in zip(warm.entries(), floor4, strict=True))
            if t >= l:
                occ += (warm+fw)/2
            warm = (warm+K*fw)/2
    prefix_abs = column(map(abs, cold[a].entries()))
    raw = -cold[b]-prefix_abs-occ
    hinge = column([0]+[positive_part(y-theta) for y in raw.entries()[1:]])
    H = dot(hinge, hinge).sqrt()
    assert H > 0
    v = hinge/H
    support = [i for i, y in enumerate(hinge.entries()) if y > 0]
    assert all(cold[t][i, 0] < 0 for t in range(l, b) for i in support)
    vel = [right-left for left, right in zip(cold[:-1], cold[1:], strict=True)]
    w, u = P*v, vel[s]
    D = theta*sum(v.entries())
    Cv = dot(occ, v)
    prefix = dot(cold[l]+prefix_abs, v)
    Z = D+Cv+prefix
    drift = sum(dot(vel[t]-vel[b], v) for t in range(l, b))
    bulk = cold[b].entries()[1:]
    assert all(y < 0 or y > 0 or y.is_zero() for y in bulk)
    signs = [1 if y > 0 else -1 for y in bulk]
    Db = diagonal([1]+signs)
    M = diagonal([cold[b][0, 0]/phi[b][0, 0]]+signs)
    S, Q = P*M*P, K+J
    C = K*S
    A = (P+C)/2
    N = P-C
    pencil = K-2*S+S*K*S
    binary = Q-2*Db+Db*Q*Db
    delta = pencil-binary
    agrees(pencil, K*N*N)
    mu, h = dot(j, phi[b])/2, P*M*j
    agrees(vel[b], N.transpose()*K*phi[b]/2-mu*h)
    residuals = [(phi[t]-phi[b]-M*(cold[t]-cold[b]))/2 for t in range(s, b+1)]
    Y = zero
    for past, current in zip(residuals[:-1], residuals[1:], strict=True):
        Y = A*Y+K*(current-past)
    power = A**T
    agrees(vel[b], power*u+Y)

    G = arb(T+2).log()
    rho, tau = 1/(T*G)**2, G/arb(T).sqrt()
    def resolvent(mat, width, rhs):
        return (acb_mat(mat)-acb(0, width)*acb_mat(eye)).solve(acb_mat(rhs))
    def smooth(width, rhs):
        return width*resolvent(pencil, width, rhs).imag

    low = smooth(rho, w)
    complement = w-low
    ann = -m*dot(power*K*smooth(tau, K*u), smooth(tau, complement))
    activity = -m*dot(Y, complement)
    outer_error = -m*dot(power*u, complement)-ann
    inner_error = -m*dot(K*phi[b], N*low)/2
    exact_mean = m*mu*dot(h, low)
    reconstructed = ann+activity+outer_error+inner_error+exact_mean-Z-drift
    assert (H-reconstructed).contains(0) and abs(H-reconstructed) < arb("1e-45")

    rv = resolvent(binary, rho, v)
    rh = resolvent(binary, rho, h)
    base = m*mu*rho*(acb_mat(h.transpose())*rv)[0, 0].imag
    first = -m*mu*rho*(rh.transpose()*acb_mat(delta)*rv)[0, 0].imag
    # Trial columns only. The outward residual below certifies their adequacy.
    trial = np.array(delta.tolist(), dtype=float)
    _, upper, pivots = qr(trial, pivoting=True)
    count = int(np.count_nonzero(abs(np.diag(upper)) > 1e-9))
    assert 0 < count <= 11
    cols = [int(i) for i in pivots[:count]]
    X = arb_mat([[delta[i, k] for k in cols] for i in range(n)])
    W = arb_mat([[delta[i, k] for k in cols] for i in cols])
    residual = delta-X*W.solve(X.transpose())
    residual_norm = sum((abs(value).upper()**2 for value in residual.entries()), arb(0)).sqrt()
    # The pencil reconstructed with X W^{-1} X^t is self-adjoint.
    # Each nonreal resolvent has norm at most 1/rho.
    price = m*mu*dot(h, h).sqrt()*dot(v, v).sqrt()*residual_norm/rho
    assert price < arb("1e-45")
    rx = resolvent(binary, rho, X)
    xt = acb_mat(X.transpose())
    local = acb_mat(W)+xt*rx
    update = (rh.transpose()*acb_mat(X)*local.solve(xt*rv))[0, 0]
    woodbury = base-m*mu*rho*update.imag+arb(0, price.upper())
    assert woodbury.overlaps(exact_mean) and woodbury.rad() < arb("1e-45")
    corrected = base+first
    replaced = ann+activity+outer_error+inner_error+corrected-Z-drift
    assert abs(replaced-(H+corrected-exact_mean)) < arb("1e-45")
    if p == 181:
        assert H > arb(".002") and replaced < arb("-.51")
    else:
        assert p == 53 and corrected > 0 and exact_mean < 0

    fields = dict(H=H, D=D, C_v=Cv, prefix=prefix, Z=Z, E_v=drift,
                  energy=dot(cold[b], cold[b]), woodbury_mean=woodbury, smooth_annulus=ann,
                  smooth_complementary_activity=activity, outer_error=outer_error,
                  inner_error=inner_error, exact_mean=exact_mean, baseline=base,
                  insertion=first, first_order_mean=corrected, substituted_excess=replaced)
    assert all(value.rad() < arb("1e-45") for value in fields.values())
    return dict(p=p, generator=gen, T=T, eta="119/1000", precision=ctx.prec,
                support=support, strict_visits=0, trial_columns=count,
                intervals={key: value.str(12) for key, value in fields.items()})


if __name__ == "__main__":
    ctx.prec = 384
    for prime in (53, 181):
        print(json.dumps(prime_case(prime), sort_keys=True))
