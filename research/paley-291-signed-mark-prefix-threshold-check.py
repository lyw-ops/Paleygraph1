"""Replay R291 on frozen sources, exact scalar controls and an illustrative timing."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import re
from runpy import run_path

import numpy as np
from scipy.optimize import linprog


def pins():
    mission = Path("coordination/missions/round-291/signed-mark-prefix-threshold.md")
    sources = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", mission.read_text(), re.M)
    assert len(sources) == 6
    sources.extend([
        ("coordination/round-290.json", "00ce89146c47b2c274ad1cb8f1dd76f1e32e9b1bd6fd050bc9951755207c0c75"),
        ("coordination/checkpoints/round-290.md", "e2cf96b5baf69dbc1ae253baa2b99bea551297e5b2b32383b0fad2840b26a772"),
        ("research/paley-289-audit-adjoint-float.py", "0cbb35c5d7c81b974790f0d421f42e946db4b3a19d20799c036bf559d2d921af"),
    ])
    for name, digest in sources:
        assert sha256(Path(name).read_bytes()).hexdigest() == digest, name
    print("Pinned source digests matched:", len(sources))


def scalar():
    count = 0
    for v in map(Q, [0, Q(1, 3), 1]):
        for H in map(Q, [1, 3]):
            for c in map(Q, [Q(1, 4), 2]):
                for extra in map(Q, [0, 2]):
                    r = c + H*v + extra
                    for err in [Q(-1), Q(0), H*v, 2*H*v, r, r+1]:
                        D = max(0, r-err)
                        left = v*max(0, c-D)
                        assert left <= v*max(0, abs(err)-H*v) <= err**2/(4*H)
                        count += 1
    # Nontrivial equality in the factor 1/4 at D>0.
    v, H, c, r, err = map(Q, [1, 1, 2, 3, 2])
    assert v*(c-(r-err)) == err**2/(4*H) == 1
    print("Exact row substitutions:", count, "plus quadratic equality case")


def interval(f):
    from math import gcd
    from flint import acb, arb, ctx

    assert ctx.prec == 1024
    s = f["s"]
    n, T, a, b, x, y, K, dot = (s[key] for key in ("n", "T", "a", "b", "x", "z", "K", "dot"))
    assert s["p"] == 181 and f["early"] == [1] and f["late"] == [2] and a == 2
    m = b-2
    zero, one = arb(0), arb(1)
    mask, nu = (f["ans"][key] for key in ("mask", "nu"))
    early = [w*(l-r) for w,l,r in zip(mask,x[a-1],x[b-1])]
    t = [u*z for u,z in zip(nu,K(early))]
    data = acb.dft([w*z for w,z in zip(mask,K(t))])
    projected = acb.dft([z if sg == -1 and n//gcd(n,k) > 2 else zero
                          for k,(z,sg) in enumerate(zip(data,s["symbol"]))], inverse=True)
    assert all(z.imag.contains(0) for z in projected)
    xi = [z.real for z in projected]
    assert all(z == 0 for z in s["u2"])
    ua = []
    for xj, Aj, Bj, kv in zip(x[a],s["neg"][a],s["B"],K(s["v"])):
        if Bj == 0 or xj > 0:
            ua.append(zero)
        else:
            assert xj < 0 and Aj > 0
            ua.append(-Bj*kv/Aj)
    pre = [zero]*n
    interior = [zero]*n
    for step in range(b):
        slope = []
        for i,(xc,yw) in enumerate(zip(x[step],y[step])):
            E = (xc**2+4).sqrt() if i == 0 else abs(xc)
            F = (yw**2+(4 if i == 0 else 4*one/(n*T))).sqrt()
            slope.append((xc+yw)/(E+F))
            if i == 0:
                amplitude = (E-slope[0]*xc)/2
        def evolve(z, drive):
            image = K([u*t for u,t in zip(slope,z)])
            return [(u+t)/2+drive*k for u,t,k in zip(z,image,s["ker"])]
        pre = evolve(pre, amplitude if step < a else zero)
        interior = evolve(interior, amplitude if a <= step < m else zero)
        if step+1 == a:
            early_work = dot(ua,pre)
        if step+1 == m:
            A = early_work-dot(xi,pre)
            B = -dot(xi,interior)
    C = dot(s["v"],[s["theta"]+z for z in s["beta"]])
    prefix_paid = interior_paid = zero
    for i in s["S"]:
        c = s["theta"]+s["beta"][i]
        depth = -pre[i]-interior[i]
        assert depth > c and pre[i] < 0
        cap = s["v"][i]*c/depth
        prefix_paid -= cap*pre[i]
        interior_paid -= cap*interior[i]
    total_excess, delta = A+B-C, A-prefix_paid
    assert B-interior_paid < delta
    assert arb("-0.271580") < total_excess < arb("-0.271577")
    assert arb("0.024156") < delta < arb("0.024159")
    print("1024-bit Arb p=181 illustrative: shortage=0, pooled in "
          "(-0.271580,-0.271577), two-block slack in (0.024156,0.024159); "
          "prefix cut attains the maximum")


def interval_warm(build):
    from flint import arb

    s = build(dict(p=2069, T=11, eta="1/200"))
    n, T, a, b, x, y, K = (s[key] for key in ("n", "T", "a", "b", "x", "z", "K"))
    q = int((arb(a)/s["G"]).floor().unique_fmpz())
    assert q == 1
    zero, one = arb(0), arb(1)
    F = [zero]*n
    for step in range(b):
        source = []
        for i,(xc,yw,old) in enumerate(zip(x[step],y[step],F)):
            cold = (xc**2+4).sqrt() if i == 0 else abs(xc)
            warm = (yw**2+(4 if i == 0 else 4*one/(n*T))).sqrt()
            slope = (xc+yw)/(cold+warm)
            entry = slope*old
            if i == 0 and step < b-q:
                entry += cold-slope*xc
            source.append(entry)
        F = [(u+k)/2 for u,k in zip(F,K(source))]
    active = [i for i in s["S"] if s["beta"][i] > 0]
    assert len(active) == 2
    warm = s["dot"](s["v"],s["beta"])
    assert arb("0.000043795") < warm < arb("0.000043797")
    shortage = zero
    budget = zero
    for i in s["S"]:
        c = s["theta"]+s["beta"][i]
        shortage += s["v"][i]*(c-(-F[i]).max(zero)).max(zero)
        budget += s["v"][i]*c
    assert shortage == 0 and arb("0.03490628") < budget < arb("0.03490629")
    print("1024-bit Arb p=2069 receiver only: warm rows=2,",
          "combined budget", budget.str(12), "shortage", shortage.str(12))


def floating():
    f = run_path("research/paley-289-audit-adjoint-float.py")
    interval(f)
    interval_warm(f["build"])
    s = f["s"]
    assert s["p"] == 181 and f["late"] == [2]
    a, b, n = (s[key] for key in ("a", "b", "n"))
    m = b-max(f["late"])
    x, slope, intercept, K, v, xi, ua, ub = (f[key] for key in
            ("x", "slope", "r", "K", "v", "xi", "ua", "ub"))
    theta, H = float(s["theta"]), float(s["H"])
    beta = np.asarray(s["beta"], dtype=float)
    mark = np.eye(1, n).ravel()
    col = K(mark)
    def step(t, z):
        return (z+K(slope[t]*z))/2
    def back(lo, hi, test):
        z = test.copy()
        for t in reversed(range(lo, hi)):
            z = (z+slope[t]*K(z))/2
        return z
    pre = np.zeros(n)
    interior = np.zeros(n)
    prefix_history = [pre]
    for t in range(b):
        pre = step(t, pre)
        interior = step(t, interior)
        if t < a:
            pre += col*intercept[t, 0]/2
        if a <= t < m:
            interior += col*intercept[t, 0]/2
        prefix_history.append(pre)
        if t+1 == m:
            zm = interior.copy()
    actual_pre = x[a].copy()
    for t in range(a, b):
        actual_pre = step(t, actual_pre)
    u = back(m,b,ub)-np.mean([back(m,b-k,xi) for k in f["late"]],axis=0)
    A = f["mark"][:a].sum()
    B = f["mark"][a:m].sum()
    face = v > 0
    z = pre+interior
    c = theta+beta
    cap = np.where(z<=0, v, 0.)
    neg = z<0
    cap[neg] *= np.minimum(1., c[neg]/(-z[neg]))
    C = v@c
    left = v@np.maximum(c-np.maximum(-z, 0), 0)
    E = np.linalg.norm(z-x[b])
    h = np.zeros(n)
    mask = interior < 0
    h[mask] = v[mask]*np.minimum(1., beta[mask]/(-interior[mask]))
    w = u+back(m,b,h)
    rem = v@np.maximum(beta-np.maximum(-interior, 0), 0)
    breaks = [0., .5, 1.]
    for pi, zi in zip(pre[face], interior[face]):
        if pi != zi:
            root = -zi/(pi-zi)
            if 0 < root < 1:
                breaks.append(root)
    def gap(t):
        return t*A+(1-t)*B-cap@np.maximum(-t*pre-(1-t)*interior, 0)
    dual = max(0., max(map(gap, breaks)))
    # Minimize the nonnegative common slack of the two signed inequalities.
    matrix = np.column_stack((np.stack([pre[face], interior[face]]), [-1., -1.]))
    result = linprog(np.r_[np.zeros(face.sum()), 1.], A_ub=matrix, b_ub=[-A,-B],
                     bounds=[(0,cj) for cj in cap[face]]+[(0,None)], method="highs")
    assert result.success
    fa = prefix_history[a]
    exposed = fa@ua+np.mean([prefix_history[a-k]@xi for k in f["late"]])
    checks = [
        A-exposed-fa@back(a,m,u), B-zm@u, zm@w-rem-(B-v@beta),
        (A+zm@w-rem-theta*v.sum())-(A+pre@cap+zm@w+interior@(cap-h)-left),
        left-(C+z@cap), 2*gap(.5)-(A+B-C+left), result.fun-dual,
        max(0.,left-E**2/(4*H)), max(0.,np.linalg.norm(actual_pre-pre)-np.linalg.norm(x[a]-fa)),
    ]
    assert max(map(abs,checks)) < 1e-11
    print(f"float64 p=181 illustrative a,m,b={a},{m},{b} "
          f"W_pre={A:.10g} W_int={B:.10g} Theta+V={C:.10g} "
          f"excess={A+B-C:.10g} shortage={left:.10g} "
          f"two-block slack={dual:.10g} max-residual={max(map(abs,checks)):.3g}")


if __name__ == "__main__":
    pins()
    scalar()
    floating()
