"""Exact-input outward checks of both real receiver rows and the terminal masks."""
from hashlib import sha256
import json
from math import comb, isqrt
from pathlib import Path
import re
from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx, nmod_mat

ROOT = Path(__file__).resolve().parents[1]
STEM = "schur-centered-constant-atoms"
mission = ""
for suffix, digest in [
    (".md", "92994b2b2284e847326da30f7b4d8e952705f8fcc73d04b697e18251cefc9d13"),
    (".brief.md", "ca5e0025580dfd994b6598ad5cf0af598f4170bcc5146a2762605b5c5461a1db"),
]:
    raw = (ROOT / "coordination/missions/round-270" / (STEM + suffix)).read_bytes()
    assert sha256(raw).hexdigest() == digest
    mission += raw.decode() + "\n"
bound = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission, re.M)
bound.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
assert len(dict(bound)) == len(bound) == 15
for name, digest in bound + [("python/theta.py", "95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2")]:
    assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name

old = run_path(str(ROOT / "research/paley-269-schur-two-velocity-tests-check.py"))
col, cols, diag, dot, equal, eye, norm, rows, split = (
    old[k] for k in ("col", "cols", "diag", "dot", "equal", "identity", "norm", "rows", "split")
)
generator = run_path(str(ROOT / "python/theta.py"))["prime_field_generator"]
ii = acb(0, 1)


def pair(left, matrix, right):
    return (acb_mat(left.transpose()) * matrix * acb_mat(right))[0, 0]


def intervals(values):
    assert all(x.rad() < arb("1e-40") for x in values.values())
    return {key: val.str(16) for key, val in values.items()}


def gram_row(j, e, D, Q, L0, R0, neg, xb, theta, scale, Cn, jn, un, T, G, rho, prime):
    y, q = (eye(len(scale)) - j*j.transpose()) * D*j, e-j*dot(j,e)
    V = cols(j, y, q, L0*Q*y, L0*Q*q)
    gram = (acb_mat(V.transpose()) * R0 * acb_mat(V)).imag
    vals, proj = split(gram)
    cut, original = 1/arb(T).sqrt(), T*arb(T).sqrt()*G**2
    assert 0 < vals[0] and vals[-2] < cut < original < vals[-1]
    gram_keep = sum(proj[:-1], arb_mat(5, 5))
    ih = sum((pr/lam.sqrt() for pr, lam in zip(proj, vals)), arb_mat(5, 5))
    eps = 1/(T*arb(T).sqrt()*G**2)
    vals_n, proj_n = split(Cn+jn*jn.transpose())
    assert all(lam < eps or lam > eps for lam in vals_n)
    assert all(-xb[i,0] < G*theta*scale[i] or -xb[i,0] > G*theta*scale[i] for i in neg)
    shallow = col([jn[k,0] if -xb[i,0] < G*theta*scale[i] else 0 for k,i in enumerate(neg)])
    band = [(lam, pr) for lam, pr in zip(vals_n,proj_n) if lam > eps]
    z = -2*sum((pr for _,pr in band), arb_mat(len(neg),len(neg)))*shallow
    k = -sum((pr/(2*lam) for lam,pr in band), arb_mat(len(neg),len(neg)))*shallow
    c, a1, b1 = dot(j,D*j), dot(jn,k), dot(un,k)
    vk = rows(V,neg).transpose()*k
    equal(vk, col([a1,-(1+c)*a1,-a1*j[0,0],2*(1-c)*a1-dot(jn,z),2*b1]))
    left = rho.sqrt()*ih*vk
    removed = norm(proj[-1]*left)
    price = (rho/cut).sqrt()*norm(vk)
    assert 0 < removed < price
    equal(gram_keep*left, gram_keep*(gram_keep*left))
    saved = old["read_row"](269,prime)["intervals"]
    return {**intervals(dict(gram_columns_norm=norm(vk), removed_left_norm=removed,
                             removed_left_bound=price, gram_penultimate=vals[-2], gram_max=vals[-1])),
            "inherited_static_score": saved["static_real"], "inherited_joint": saved["static_signed"]}


def pivot(p, K, f, xb, delta, v, j, e, neg, basis, zero_test, T, G, theta, scale, annular_debit):
    dim = len(scale)
    E = eye(dim)
    P, Q = E-j*j.transpose(), K+j*j.transpose()
    D = diag([-1 if i in neg else 1 for i in range(dim)])
    ell = 1-xb[0,0]/f[0,0]
    M = D-ell*e*e.transpose()
    L0, Lc, L = Q-D, K-P*D*P, K-P*M*P
    rho = 1/(T*G)**2
    t = rho/4

    def resolvent(A):
        return (acb_mat(A*Q*A)-ii*rho*acb_mat(E)).inv()

    R0, Rc, R = map(resolvent, (L0, Lc, L))
    q, h, w, mu = P*e, P*M*j, P*v, dot(j,f)/2
    jn, vn = rows(j,neg), rows(v,neg)
    Pi = (K+P)/2
    un = rows(Pi*e,neg)
    Cn = basis*basis.transpose()
    equal(Cn, rows(rows(Pi,neg).transpose(),neg))
    Rn = (acb_mat(Cn)-ii*t*acb_mat(eye(len(neg)))).inv()
    am = Lc*Q*q
    r, ra, k0 = pair(q,Rc,q), pair(am,Rc,am), dot(q,Q*q)
    mix = 1+ell*pair(q,Rc,am)
    det = mix**2-ell**2*r*(ra-k0)
    jneg, jpos = (E-D)*j/2, (E+D)*j/2
    rB, rN = pair(jpos,R0,jpos), pair(jneg,R0,jneg)
    alpha = 1/(1+pair(jn,Rn,jn))
    omega = alpha*(j[0,0]-pair(jn,Rn,un))
    ds = rB*alpha+rN
    equal(alpha,1-4*rN)
    xiB = ii*omega.conjugate()/rho
    equal(xiB,pair(jpos,R0,e))
    Du = (rB*omega+rN*omega.conjugate())/ds
    Dz = 2*rN*xiB/ds
    zu, zz = Du*mix-Dz*ell*(ra-k0), Dz*mix-Du*ell*r
    d1, d2 = -xiB/ds, (omega/alpha-omega.conjugate())/(2*ds)
    m = 4*T-isqrt(T)-1
    scale_mean = m*mu*rho
    const = scale_mean*alpha*(-2*rB/ds-ell*(zu*d1+zz*d2)/det)/4
    marked = -scale_mean*ell*zz/(2*det)
    jpair, upair = pair(jn,Rn,vn), pair(un,Rn,vn)
    beta = alpha*jpair/4
    equal(d1*beta, pair(q,Rc,w))
    equal(upair/2+d2*beta,pair(am,Rc,w))
    equal(const*jpair+marked*upair, scale_mean*pair(h,R,w))
    cmn, mmn = (const*jpair).imag, (marked*upair).imag
    atom_mean = const.real*zero_test/t
    if p in (97,389):
        assert const.real < 0
        assert (atom_mean > 0) if p == 97 else (atom_mean < 0)
    dn, fn = rows(delta,neg), rows(f,neg)
    cb = (f[0,0]-xb[0,0])/2
    src = rows(Pi*((E+D)/2-e*e.transpose())*delta,neg)
    equal((cb-delta[0,0])*upair, pair(src,Rn,vn)+pair(dn-fn,acb_mat(Cn)*Rn,vn))
    shift = Cn+t*eye(len(neg))
    xi = Pi*((E+D)/2-e*e.transpose())*delta/cb
    anvi = rows(xi,neg)
    db = (dot(xi,xi)-dot(anvi,shift.solve(anvi)))/t
    dn_test = dot(dn,shift.solve(dn))
    out = intervals(dict(positive_relative=db/(arb(T).sqrt()*G**2),
                         negative_relative=dn_test/(arb(T).sqrt()*G**2),
                         constant_coefficient_relative=const.real/scale_mean,
                         constant_mean=cmn,marked_mean=mmn,mean=cmn+mmn,
                         exact_zero_mean=atom_mean,mass=abs(alpha)))
    if p == 97:
        # Positive spectrum of the full-column restriction. The missing left
        # space is exactly the kernel already tested by the constant residual.
        ev, projectors = split(basis.transpose()*basis)
        low = t/arb(T)**(arb(1)/8)
        high = 1/(arb(T)**(arb(7)/4)*G)
        assert all(lam > 0 and (lam < low or lam > low) and (lam < high or lam > high)
                   for lam in ev)
        left, right = basis.transpose()*jn, basis.transpose()*vn
        weights = [dot(left,pr*right)/lam for lam,pr in zip(ev,projectors)]
        low_overlap = zero_test + sum(w for lam,w in zip(ev,weights) if lam < low)
        kernel_pair = ii*zero_test/t
        low_pair = kernel_pair + sum(w/(lam-ii*t) for lam,w in zip(ev,weights) if lam < low)
        middle_pair = sum(w/(lam-ii*t) for lam,w in zip(ev,weights) if low < lam < high)
        high_pair = sum(w/(lam-ii*t) for lam,w in zip(ev,weights) if lam > high)
        equal(jpair,low_pair+middle_pair+high_pair)
        low_error = (const*(low_pair-ii*low_overlap/t)).imag
        assert abs(low_error) < abs(const)*low/t**2*(2*t/abs(alpha)).sqrt()
        assert abs(high_pair) < (2*arb(2).sqrt()/(abs(alpha)*high)).sqrt()
        out["low_positive_modes"] = sum(lam < low for lam in ev)
        out["middle_positive_modes"] = sum(low < lam < high for lam in ev)
        out.update(intervals(dict(low_overlap=low_overlap,low_mean=(const*low_pair).imag,
                                  low_replacement_change=-low_error,high_constant_mean=(const*high_pair).imag)))
        # The full coefficient multiplies the same two real spectral cuts.
        lo, hi = 1/(arb(T)**(arb(5)/2)*G**2), 1/(T*G)
        lo_r, hi_i = max(lo,t/arb(T)**(arb(1)/6)), min(hi,(t*t/(T*G))**(arb(1)/3))
        h = min(1/(arb(T)**(arb(5)/4)*G),lo/abs(alpha))
        assert all(lam < k or lam > k for lam in ev for k in (h,lo,hi,lo_r,hi_i))
        kept_j = kernel_pair+sum(w/(lam-ii*t) for lam,w in zip(ev,weights) if lam < h)
        sw = basis.transpose()*src/cb
        modes = [dot(right,pr*sw)/(lam*(lam-ii*t)) for lam,pr in zip(ev,projectors)]
        bcut = acb(sum(y.real for lam,y in zip(ev,modes) if lo_r < lam < hi),
                   sum(y.imag for lam,y in zip(ev,modes) if lo < lam < hi_i))
        retained = (const*kept_j+marked*bcut).imag
        out.update(intervals(dict(marked_cut_full_coefficient=(marked*bcut).imag,
                                  retained_mean=retained, retained_joint=retained+annular_debit,
                                  physical_mean_joint=cmn+mmn+annular_debit)))
    if p in (53,181):
        out.update(gram_row(j,e,D,Q,L0,R0,neg,xb,theta,scale,Cn,jn,un,T,G,rho,p))
    return out


def run(p, eta_num, eta_den, with_pivot):
    n = (p-1)//2
    gen = generator(p)
    T = next(k for k in range(1,n+1) if k**3 >= n)
    a, b, G = isqrt(T), 4*T, arb(T+2).log()
    m, theta = b-a-1, arb(eta_num)*(b-a)/(eta_den*arb(n).sqrt())
    half = n//2
    dim = half+1
    sizes = [1]+[2]*(half-1)+[1]
    scale = [arb(k).sqrt() for k in sizes]
    cyc = [pow(gen,2*k,p) for k in range(n)]
    assert len(set(cyc)) == n
    sym = [pow(1-x,n,p) for x in cyc]
    sym = [-1 if v == p-1 else v for v in sym]
    assert sym[0] == 0 and sym[1:] == sym[:0:-1] and set(sym[1:]) == {-1,1}
    plus = [k for k in range(dim) if sym[k] == 1]
    cos = [(arb(2*k)/n).cos_pi() for k in range(n)]
    kernel = [sum(sizes[k]*sym[k]*cos[i*k % n] for k in range(dim))/n for i in range(dim)]

    def entry(i,k):
        d = abs(i-k)
        u = min(i+k,n-i-k)
        return scale[i]/scale[k]*(kernel[d]+(sizes[k]-1)*kernel[u])

    K = arb_mat([[entry(i,k) for k in range(dim)] for i in range(dim)])
    j, e = col([z/arb(n).sqrt() for z in scale]), col([1]+[0]*half)
    x = warm = occ = col([0]*dim)
    cold, acts = [], []
    for k in range(b+1):
        cold.append(x)
        f = col([(x[0,0]**2+4).sqrt(), *map(abs,x.entries()[1:])])
        acts.append(f)
        x = (x+K*f)/2
        if k < b:
            fw = col([(warm[i,0]**2 + (4 if i == 0 else arb(4*sizes[i])/(n*T))).sqrt()
                      for i in range(dim)])
            if k > a:
                occ += (warm+fw)/2
            warm = (warm+K*fw)/2
    xb, delta = cold[b], x-cold[b]
    raw = -xb-col(map(abs,cold[a].entries()))-occ-theta*col(scale)
    assert all(x > 0 or x < 0 for x in xb.entries()[1:]+raw.entries()[1:])
    g = col([0]+[x if x > 0 else 0 for x in raw.entries()[1:]])
    H = norm(g)
    assert H > 0
    v = g/H
    neg = [i for i in range(1,dim) if xb[i,0] < 0]
    supp = [i for i in range(1,dim) if g[i,0] > 0]
    assert set(supp) <= set(neg)
    assert all(cold[k][i,0] < 0 for i in supp for k in range(a+1,b))
    basis = arb_mat([[scale[i]*scale[k]*cos[i*k % n]/arb(n).sqrt() for k in plus] for i in neg])
    mod = [[(cyc[i*k % n]+cyc[-i*k % n]) % p for k in plus] for i in neg]
    rank = nmod_mat(mod,p).rank()
    aug = nmod_mat([row+[1] for row in mod],p).rank()
    assert rank == min(len(plus),len(neg)) and aug == min(rank+1,len(neg))
    jn, vn = rows(j,neg), rows(v,neg)
    if rank == len(neg):
        mass = overlap = arb(0)
    else:
        bt = basis.transpose()
        residual = jn-basis*(bt*basis).solve(bt*jn)
        equal(bt*residual, arb_mat(len(plus),1))
        mass, overlap = dot(residual,residual), dot(residual,vn)
        assert mass > 0 and (overlap > 0 or overlap < 0)
        equal(dot(residual,rows(delta,neg)), dot(j,f)*mass/2)
    # Combined endpoint and empty-visit identities use the full actual hinge.
    mean_v, mu = dot(j,v), dot(j,f)/2
    piv = (v+K*v-j*mean_v)/2
    Ev = dot(xb-cold[a+1]-m*delta,v)
    Brec = dot(theta*col(scale)+occ+col(map(abs,cold[a].entries())),v)
    Z = Brec+dot(cold[a+1],v)
    lam = dot(v,piv)
    score = H+m*mu*mean_v+Z+Ev
    equal(score,-m*dot(f,piv))
    equal(H+Brec+mu*mean_v,dot(delta,v)+dot(f,v-piv))
    assert H+Brec+mu*mean_v < norm(delta)+norm(f)*(1-lam).sqrt()
    total_f = sum(acts[a+1:b], arb_mat(dim,1))
    equal(H+Z+mean_v*dot(j,total_f)/2, -dot(total_f,piv))
    out = dict(p=p, T=T, precision=ctx.prec, eta=f"{eta_num}/{eta_den}", generator=gen,
               negative_even=neg, positive_frequency_even=plus, hinge_even=supp,
               positive_visits=0, rank=rank, augmented_rank=aug, rows=len(neg), cols=len(plus))
    out["intervals"] = intervals(dict(atom_norm_squared=mass,hinge_overlap=overlap,H=H,
                                      lambda_v=lam,B_rec=Brec,combined_terminal=score))
    if with_pivot:
        debit = None
        if p == 97:
            E = eye(dim)
            P, Q = E-j*j.transpose(), K+j*j.transpose()
            M = diag([xb[0,0]/f[0,0]]+[-1 if i in neg else 1 for i in range(1,dim)])
            L = K-P*M*P
            lam2 = (L*Q*L)**2
            def smooth(r):
                return (lam2+r**2*E).solve(r**2*E)
            mid = smooth(G/arb(T).sqrt())
            wp = (E-smooth(1/(T*G)**2))*P*v
            lag = cold[3*T+1]-cold[3*T]
            C = K*P*M*P
            ys = -m*dot(delta-((E+C)/2)**T*lag,wp)
            donor, rec = K*mid*K*lag, mid*wp
            ann = arb(0)
            for i in range(T+1):
                if abs(arb(i)-arb(T)/2) <= (T*arb(T).log()).sqrt():
                    ann -= m*arb(comb(T,i))/2**T*dot(donor,rec)
                donor = C*donor
            debit = ann+ys-Z-Ev
            out["ledger"] = intervals(dict(annulus=ann,Y_s=ys,Z=Z,E_v=Ev,annular_debit=debit))
        out["pivot"] = pivot(p,K,f,xb,delta,v,j,e,neg,basis,overlap,T,G,theta,scale,debit)
    return out


def velocity_screen(p):
    """Recompute the two real-shift diagnostics in full counting coordinates."""
    import numpy as np
    from scipy.sparse.linalg import LinearOperator, cg

    path = ROOT / "research/paley-260-cold-binary-marking-replay.py"
    assert sha256(path.read_bytes()).hexdigest() == "fa3c5ffb988423903ab22fda7b82cade53cf125d248e7418244c8b38abef792c"
    orbit = run_path(str(path))["orbit"]
    n,T,_,_,K,_,_,_,xb,_ = orbit(p)
    f = np.abs(xb)
    f[0] = np.hypot(xb[0],2)
    delta = (K(f)-xb)/2
    negative = xb <= 0
    negative[0] = False
    positive = ~negative
    positive[0] = False
    G = np.log(T+2)
    t = 1/(4*(T*G)**2)

    def plus(v):
        return (v + K(v) - v.mean())/2

    def shifted(y):
        z = np.zeros(n)
        z[negative] = y
        return plus(z)[negative] + t*y

    xi = plus(positive*delta)/((f[0]-xb[0])/2)
    op = LinearOperator((negative.sum(),)*2, matvec=shifted, dtype=np.float64)

    def solve(rhs):
        y,info = cg(op,rhs,rtol=2e-12,atol=0)
        assert info == 0
        return rhs @ y, np.linalg.norm(rhs)*np.linalg.norm(rhs-shifted(y))/t

    dn, en = solve(delta[negative])
    q, eq = solve(xi[negative])
    db = (xi@xi-q)/t
    return dict(p=p,T=T,arithmetic="binary64",negative_relative=f"{dn/(np.sqrt(T)*G**2):.8f}",
                positive_relative=f"{db/(np.sqrt(T)*G**2):.8f}",
                negative_residual_effect=f"{en:.2e}",positive_residual_effect=f"{eq/t:.2e}")


if __name__ == "__main__":
    for prime in (53,97,181,389,997,2417):
        detailed = prime in (97,389)
        ctx.prec = 1024 if detailed else 384
        print(json.dumps(run(prime,1,200,detailed),sort_keys=True),flush=True)
    ctx.prec = 1024
    for prime in (53,181):
        print(json.dumps(run(prime,119,1000,True),sort_keys=True),flush=True)
    for prime in (53,181,997,5077,10009,40009,100049):
        print(json.dumps(velocity_screen(prime),sort_keys=True),flush=True)
