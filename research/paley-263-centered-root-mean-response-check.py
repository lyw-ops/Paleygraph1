"""Outward exact-input checks of the centered and binary ledgers (python-flint)."""
import json
from math import comb, isqrt

import numpy as np
from flint import acb, arb, ctx


def vector(values):
    return np.array(list(values), dtype=object)


def magnitude(x):
    return (x @ x).sqrt()


def close(x):
    for entry in np.asarray(x, dtype=object).flat:
        assert entry.contains(0) and entry.rad() < arb("1e-60"), entry


def label(x, tie=-1):
    if x > 0:
        return 1
    if x < 0:
        return -1
    if x.is_zero():
        return tie
    raise ArithmeticError(f"unresolved sign {x}")


def binomial(h, j):
    return arb(comb(h, j)) / (2**h) if j <= h else arb(0)


def iterate(op, x, steps):
    for _ in range(steps):
        x = op(x)
    return x


def case(p, eta_num, eta_den):
    n = (p - 1) // 2
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p) + 1))
    hgen = next(h for h in range(2, p)
                if len({pow(h, j, p) for j in range(p - 1)}) == p - 1)
    squares = {j*j % p for j in range(1, p)}
    symbol = [0 if j == 0 else (1 if (1-pow(hgen, 2*j, p)) % p in squares else -1)
              for j in range(n)]
    assert symbol[1:] == symbol[:0:-1]

    def K(x):
        freq = [v * sign for v, sign in zip(acb.dft(list(x)), symbol, strict=True)]
        return vector(v.real for v in acb.dft(freq, inverse=True))

    T = next(t for t in range(1, n+1) if t**3 >= n)
    a, b = isqrt(T), 4*T
    l, m, d = a+1, b-a-1, b-a
    theta = arb(eta_num)*d/(eta_den*arb(n).sqrt())
    zero = vector([arb(0)]*n)
    root = zero.copy()
    root[0] = arb(1)
    k = K(root)
    floor4 = vector([arb(4)] + [arb(4)/(n*T)]*(n-1))
    x, phi = [zero.copy()], []
    warm, occupation = zero.copy(), zero.copy()
    for t in range(b+1):
        state = x[t]
        phi.append(vector([(4+state[0]**2).sqrt(), *map(abs, state[1:])]))
        x.append((state+K(phi[t]))/2)
        if t < b:
            activation = vector((y**2+w).sqrt() for y, w in zip(warm, floor4, strict=True))
            if t >= l:
                occupation += (warm+activation)/2
            warm = (warm+K(activation))/2
    raw = -x[b]-abs(x[a])-occupation-theta
    g = vector([arb(0)] + [v if label(v) > 0 else arb(0) for v in raw[1:]])
    H = magnitude(g)
    v = zero if H.is_zero() else g/H
    sites = [i for i in range(1, n) if g[i] > 0]
    visits = sum(label(x[t][i]) > 0 for t in range(l, b) for i in sites)
    delta = [y-z for y, z in zip(x[1:], x[:-1], strict=True)]
    D, Cv, prefix = theta*v.sum(), occupation@v, (x[l]+abs(x[a]))@v
    Z = D+Cv+prefix
    E = sum(((delta[t]-delta[b])@v for t in range(l, b)), arb(0))

    def score(y):
        return -m*(y@v)

    V = score(delta[b])
    close(H-V+Z+E)
    signs = vector([arb(1)]+[arb(label(q)) for q in x[b][1:]])
    M = signs.copy()
    M[0] = x[b][0]/phi[b][0]
    eps = 2/phi[b][0]
    r = [(phi[t]-phi[b]-M*(x[t]-x[b]))/2 for t in range(b+1)]
    close(r[b])
    close(phi[b]-M*x[b]-2*eps*root)
    close(1-M[0]**2-eps**2)

    def C(y):
        return K(M*y)

    def A(y):
        return (y+C(y))/2

    def B(y):
        product = signs*y
        return (y+K(product)+product.sum()/n)/2

    def adjoint_C(y):
        z = M*K(y)
        return z-z.sum()/n

    def adjoint_A(y):
        return (y+adjoint_C(y))/2

    def block(L, individual=False):
        s = b-L
        hom_a = iterate(A, delta[s], L)
        hom_b = iterate(B, delta[s], L)
        rooted, mean = zero.copy(), zero.copy()
        # Each input is routed twice, through A and through B.
        inputs = ("mark", "bulk")
        channels = {(name, tag): zero.copy() for name in ("A", "B") for tag in inputs}
        abel = {name: zero.copy() for name in ("A", "B")}
        W, sk, sx = zero.copy(), zero.copy(), zero.copy()
        xi = delta[s]-K(r[s])
        close(xi-(A(x[s])-x[s])-eps*k)
        forward_price_sq = arb(0)
        total_loss = arb(0)
        U = [(state[0]/2).asinh() for state in x[s:b+1]]
        heights = [q[0]/eps for q in r[s:b+1]]
        diffs = {tag: zero.copy() for tag in inputs}
        rows = []
        for t in range(s, b):
            h = b-1-t
            change = r[t+1]-r[t]
            marked = k*change[0]
            bulk = K(change-root*change[0])
            fr = k*((M[0]-1)*delta[t][0]/2)
            fj = zero-(signs*delta[t]).sum()/(2*n)
            close(delta[t+1]-A(delta[t])-marked-bulk)
            close(A(delta[t])-B(delta[t])-fr-fj)
            rooted, mean = B(rooted)+fr, B(mean)+fj
            if individual:
                row = {}
                for tag, y in zip(inputs, (marked, bulk), strict=True):
                    diff = iterate(A, y, h)-iterate(B, y, h)
                    # Noncommutative telescoping checks this individual input.
                    state, correction = y, zero.copy()
                    for _ in range(h):
                        binary_product = signs*state
                        rank_root = k*((M[0]-1)*state[0]/2)
                        rank_mean = zero-binary_product.sum()/(2*n)
                        correction = B(correction)+rank_root+rank_mean
                        state = A(state)
                    close(diff-correction)
                    diffs[tag] += diff
                    row[tag] = score(diff).str(12)
                rows.append(row)
            for name, op in (("A", A), ("B", B)):
                for tag, y in zip(inputs, (marked, bulk), strict=True):
                    channels[name, tag] = op(channels[name, tag])+y
                kr = K(r[t])
                abel[name] = op(abel[name])+(-kr if t == s else op(kr)-kr)
            W = A(W)+K(r[t])
            sk, sx = A(sk)+k, A(sx)+xi
            ell = phi[t+1][0]*phi[t][0]-x[t+1][0]*x[t][0]-4
            q = (U[t+1-s]+U[t-s])/2
            close(heights[t-s]-((U[t-s]-U[-1]).cosh()-1))
            weighted_loss = (q-U[-1]).sinh()**2*ell
            close(2*(change[0]/eps)**2-weighted_loss)
            forward_price_sq += weighted_loss
            total_loss += ell
        for name in ("A", "B"):
            close(abel[name]-channels[name, "mark"]-channels[name, "bulk"])
        close(delta[b]-hom_a-abel["A"])
        close(delta[b]-hom_b-rooted-mean-abel["B"])
        close(rooted+mean-(hom_a-hom_b)-(abel["A"]-abel["B"]))
        if individual:
            for tag in inputs:
                close(diffs[tag]-channels["A", tag]+channels["B", tag])
        close(x[b]-iterate(A, x[s], L)-eps*sk-W)
        close(x[b]-x[s]-sx-W)
        end = iterate(A, xi, L)+A(W)-W
        close(delta[b]-end)
        late_drift = sx+W-L*end
        close(x[b]-x[s]-L*delta[b]-late_drift)
        if s >= l:
            close(E-(x[s]-x[l]-(m-L)*delta[b]+late_drift)@v)
        if s == l:
            close(H+D+Cv+(iterate(A, x[l], L)+abs(x[a])+eps*sk+W)@v)
        # Check the exact binomial input, its Abel endpoint and the synthesis.
        coeff, impulse, recovered = [], k, zero.copy()
        for j in range(L):
            value = sum((binomial(h, j)*(heights[L-h]-heights[L-1-h])
                         for h in range(L)), arb(0))
            shifted = -binomial(L-1, j)*heights[0]
            shifted += sum(((binomial(h, j)-binomial(h-1, j))*heights[L-h]
                            for h in range(1, L)), arb(0))
            close(value-shifted)
            coeff.append(value)
            recovered += eps*value*impulse
            impulse = C(impulse)
        mark = channels["A", "mark"]
        close(recovered-mark)
        # Squared prices remain valid for the exact zero receiver.
        u = v-v.sum()/n
        bound = u@u
        for op in (adjoint_A, adjoint_C):
            w = u
            for _ in range(L):
                z = op(w)
                defect = eps**2*(k@w)**2+((M*K(w)).sum())**2/n
                drop = defect/2+(w-z)@(w-z) if op is adjoint_A else defect
                close(w@w-z@z-drop)
                w = z
        slack = arb("1e-58")
        assert total_loss < delta[s]@delta[s]-delta[b]@delta[b]+slack
        assert (v@mark)**2 < bound*forward_price_sq+slack
        coeff_sq = sum((c**2 for c in coeff), arb(0))
        assert mark@mark < coeff_sq+slack
        metrics = dict(A=score(hom_a), B=score(hom_b), power_difference=score(hom_a-hom_b),
                       root_B=score(rooted), mean_B=score(mean), joint_B=score(rooted+mean),
                       A_less_debit_and_drift=score(hom_a)-Z-E,
                       marked_norm_sq=mark@mark, binomial_price_sq=coeff_sq,
                       forward_price_sq=forward_price_sq,
                       direct_mark_score=score(eps*coeff[0]*k),
                       root_forward_loss=total_loss,
                       radius=max(abs(state[0]-x[b][0]) for state in x[s:b+1]))
        if individual:
            power = delta[s]
            mixture = zero.copy()
            for j in range(L+1):
                mixture += binomial(L, j)*power
                power = C(power)
            close(mixture-hom_a)
        for tag in inputs:
            for name in ("A", "B"):
                metrics[f"{name}_{tag}"] = score(channels[name, tag])
            metrics[f"difference_{tag}"] = score(channels["A", tag]-channels["B", tag])
        return metrics, rows

    for length in sorted({1, m, *([b] if p <= 13 else [])}):
        block(length)
    metrics, rows = block(T, individual=True)
    assert visits == 0
    if p == 53:
        assert H > arb(".0088") and metrics["A_less_debit_and_drift"] < arb("-.0056")
    if p == 389:
        assert metrics["power_difference"] < arb("-.0126") and metrics["joint_B"] > arb(".0144")
    if p == 13:
        for t in range(b-T, b+1):
            assert all(label(x[t][i]) == label(x[b][i]) for i in range(1,n))
    metrics.update(H=H, V=V, D=D, C_v=Cv, prefix=prefix, Z=Z, E_v=E, energy=x[b]@x[b])
    return dict(p=p, generator=hgen, eta=f"{eta_num}/{eta_den}", T=T, a=a, l=l, b=b, m=m,
                L=T, support=sites, visits=visits, bits=ctx.prec, difference_by_time=rows,
                enclosure={key: val.str(12) for key, val in metrics.items()})


if __name__ == "__main__":
    ctx.prec = 768
    for tie in (-1, 1):
        assert label(arb(0), tie) == tie
        for earlier in (-2, 0, 3):
            residual = (abs(earlier)-tie*earlier)//2
            assert tie*earlier+2*residual == abs(earlier)
    for spec in ((5, 1, 1), (13, 1, 200), (53, 21, 100), (389, 1, 200)):
        print(json.dumps(case(*spec), sort_keys=True))
