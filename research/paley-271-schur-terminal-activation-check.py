"""R271 finite checks. Run at repository root with Python -B."""
from hashlib import sha256
import json
from math import comb, isqrt
from pathlib import Path
import re
from runpy import run_path

import numpy as np
from scipy.linalg import qr
from flint import acb, acb_mat, arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parents[1]
MISSION = ROOT / "coordination/missions/round-271/schur-terminal-activation.md"
BRIEF = MISSION.with_suffix(".brief.md")
for path, digest in [
    (MISSION, "7d9ffe2433d43696c84a31d32f261bb05d64cd3548956e576aeeecdb74da955e"),
    (BRIEF, "cda5581444c4a9e4c624e238fee0bee35196bd4faa33a283698f6b5de3df696e"),
]:
    assert sha256(path.read_bytes()).hexdigest() == digest
text = MISSION.read_text() + "\n" + BRIEF.read_text()
refs = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", text, re.M)
refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", text).groups())
assert len(dict(refs)) == len(refs) == 15
for filename, digest in refs:
    assert sha256((ROOT / filename).read_bytes()).hexdigest() == digest, filename

helpers = run_path(str(ROOT / "research/paley-270-schur-centered-constant-atoms-check.py"))
col, diag, dot, eye, rows, equal, norm, pair, split, intervals, generator = (
    helpers[k] for k in ("col", "diag", "dot", "eye", "rows", "equal", "norm",
                         "pair", "split", "intervals", "generator")
)
ii = acb(0, 1)


def finite(p, numerator, denominator):
    ctx.prec = 2048 if p == 181 else 1024
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    n = (p-1)//2
    T = next(k for k in range(1, n+1) if k**3 >= n)
    a, b, gen, G = isqrt(T), 4*T, generator(p), arb(T+2).log()
    assert len({pow(gen, k, p) for k in range(p-1)}) == p-1
    m, rho = b-a-1, 1/(T*G)**2
    t = rho/4
    size = [1]+[2]*(n//2-1)+[1]
    dim = len(size)
    scale = [arb(i).sqrt() for i in size]
    raw = [pow(1-pow(gen, 2*k, p), n, p) for k in range(dim)]
    symbol = [-1 if x == p-1 else x for x in raw]
    cos = [(arb(2*k)/n).cos_pi() for k in range(n)]
    basis = arb_mat([[scale[i]*scale[k]*cos[i*k % n]/arb(n).sqrt()
                      for k in range(dim)] for i in range(dim)])
    K = basis*diag(symbol)*basis.transpose()
    j, e = col([s/arb(n).sqrt() for s in scale]), col([1]+[0]*(dim-1))
    identity = eye(dim)
    P, Q = identity-j*j.transpose(), K+j*j.transpose()
    Pi = (P+K)/2
    x = z = occ = col([0]*dim)
    states, fs = [], []
    for k in range(b+1):
        states.append(x)
        f = col([(4+x[0,0]**2).sqrt()] + list(map(abs, x.entries()[1:])))
        fs.append(f)
        x = (x+K*f)/2
        if k < b:
            fw = col([(z[i,0]**2 + (4 if i == 0 else arb(4*size[i])/(n*T))).sqrt()
                      for i in range(dim)])
            if k > a:
                occ += (z+fw)/2
            z = (z+K*fw)/2
    xb, delta = states[b], x-states[b]
    theta = arb(numerator)*(b-a)/(denominator*arb(n).sqrt())
    gap = -xb-col(map(abs, states[a].entries()))-occ-theta*col(scale)
    assert all(z > 0 or z < 0 for z in gap.entries()[1:]+xb.entries()[1:])
    g = col([0]+[z if z > 0 else 0 for z in gap.entries()[1:]])
    v = g/norm(g)
    N = [i for i in range(1, dim) if xb[i,0] < 0]
    supp = [i for i in range(1, dim) if g[i,0] > 0]
    assert set(supp) <= set(N)
    for i in N:
        assert all(states[k][i,0] < 0 or states[k][i,0] > 0 for k in range(a+1,b))
    visited = [i for i in N if any(states[k][i,0] > 0 for k in range(a+1,b))]
    assert set(visited).isdisjoint(supp)
    jn, dn, vn = (rows(y,N) for y in (j, delta, v))
    restrict = rows(Pi,N)
    Cn = rows(restrict.transpose(),N)
    nid = eye(len(N))
    Rn = (acb_mat(Cn)-ii*t*acb_mat(nid)).inv()
    fbar = sum(fs[a+1:b], arb_mat(dim,1))/m
    Fbar = col([sum((states[k][i,0] for k in range(a+1,b) if states[k][i,0] > 0),
                    arb(0))/m for i in N])
    equal(Fbar,rows(sum((states[k]+fs[k] for k in range(a+1,b)), arb_mat(dim,1)),N)/(2*m))
    mubar, mu = dot(j,fbar)/2, dot(j,f)/2
    displacement = rows(xb-states[a+1],N)/m
    equal(Fbar+displacement-restrict*fbar, mubar*jn)
    equal(dot(vn,Fbar), 0)
    equal(dn-mu*jn, restrict*f)
    equal(rows(xb+f,N), arb_mat(len(N),1))
    alpha = 1/(1+pair(jn,Rn,jn))
    s = abs(alpha)
    # t/(lambda+t) gives a comparable historical norm square without eigenspaces.
    hist = t*dot(Fbar,(Cn+t*nid).solve(Fbar))
    values = dict(H=norm(g), sTG=s*T*G, average_mean=mubar,
                  activation_norm=norm(Fbar), historical_real_shift=hist)

    D = diag([-1 if i in N else 1 for i in range(dim)])
    ell = 1-xb[0,0]/f[0,0]
    M = D-ell*e*e.transpose()
    q, un = P*e, restrict*e
    L0, Lc, L = Q-D, K-P*D*P, K-P*M*P
    def shifted(L):
        return (acb_mat(L*Q*L)-ii*rho*acb_mat(identity)).inv()
    R0, Rc = shifted(L0), shifted(Lc)
    am = Lc*Q*q
    r, ra = pair(q,Rc,q), pair(am,Rc,am)
    mixed, k0 = 1+ell*pair(q,Rc,am), dot(q,Q*q)
    det = mixed**2-ell**2*r*(ra-k0)
    jminus, jplus = (identity-D)*j/2, (identity+D)*j/2
    rN, rB = pair(jminus,R0,jminus), pair(jplus,R0,jplus)
    ds = alpha*rB+rN
    omega = alpha*(dot(j,e)-pair(jn,Rn,un))
    xiB = ii*omega.conjugate()/rho
    Du, Dz = (rB*omega+rN*omega.conjugate())/ds, 2*rN*xiB/ds
    zu, zz = Du*mixed-Dz*ell*(ra-k0), Dz*mixed-Du*ell*r
    d1, d2 = -xiB/ds, (omega/alpha-omega.conjugate())/(2*ds)
    const = m*mu*rho*alpha*(-2*rB/ds-ell*(zu*d1+zz*d2)/det)/4
    marked = -m*mu*rho*ell*zz/(2*det)
    jp, up, dp = (pair(y,Rn,vn) for y in (jn,un,dn))
    equal(const*jp+marked*up, m*mu*rho*pair(P*M*j,shifted(L),P*v))
    J = const/mu
    equal(J*dp-const*jp,J*pair(restrict*f,Rn,vn))
    assert abs(J*dp-const*jp) < abs(J)*norm(f)/(2*t).sqrt()
    W, X = abs(omega)/s, rho.sqrt()*abs(r)
    Acirc = 1-ell/2+ell*(rho*r.imag+W**2)/2
    gamma, B0 = ell*W**2/(2*Acirc), ell*X/Acirc
    circ = -m*mu*rho*(1-gamma/(1+ii*B0**2))/2
    assert circ.real < 0 and circ.imag < 0
    values.update(constant=(const*jp).imag,velocity=(J*dp).imag,
                  multiplier_test_error=abs((circ-const)*jp),
                  G_real=const.real,G_imag=const.imag,K_real=marked.real,K_imag=marked.imag)
    ann, activity, Z, Ev, geometry = annulus(K,P,M,j,xb,states,delta,v,theta,
                                               scale,occ,T,a,b,rho,G,p)
    mean = (const*jp+marked*up).imag
    values.update(annulus=ann,Y_s=activity,Z=Z,E_v=Ev,physical_joint=mean+ann+activity-Z-Ev)
    if p in (97,389):
        plus = [k for k,x in enumerate(symbol) if x == 1]
        B = arb_mat([[basis[i,k] for k in plus] for i in N])
        equal(B*B.transpose(),Cn)
        bt = B.transpose()
        zero_dn = dn-B*(bt*B).solve(bt*dn)
        zero_jn = jn-B*(bt*B).solve(bt*jn)
        equal(zero_dn,mu*zero_jn)
        atom = J.real*dot(zero_dn,vn)/t
        assert (atom > 0) if p == 97 else (atom < 0)
        values.update(zero_velocity=atom)
    if p != 389:
        # Work on the positive right spectrum in the deficient case and add
        # the exact complementary projector. All positive eigenvalues are separated.
        if p == 97:
            ev, right = split(B.transpose()*B)
            projectors = [B*pr*B.transpose()/lam for lam,pr in zip(ev,right)]
            zero = nid-sum(projectors,arb_mat(len(N),len(N)))
            ev, projectors = [arb(0)]+ev, [zero]+projectors
            equal(Cn*zero,arb_mat(len(N),len(N)))
        else:
            ev, projectors = split(Cn)
            assert all(lam > 0 for lam in ev)
        lr = min(t,s.sqrt()/(arb(T)**(arb(7)/4)*G**2))
        ur, ui = 1/(arb(T)**(arb(3)/2)*G), 1/(arb(T)**(arb(7)/4)*G**(arb(3)/2))
        lo, hi = 1/(arb(T)**(arb(5)/2)*G**2), 1/(T*G)
        mr, mi = max(lo,t/arb(T)**(arb(1)/6)), min(hi,(t**2/(T*G))**(arb(1)/3))
        assert all(lam < cut or lam > cut for lam in ev for cut in (lr,ur,ui,lo,hi,mr,mi))
        cminus = (f[0,0]-xb[0,0])/2
        src = restrict*((identity+D)/2-e*e.transpose())*delta/cminus
        def modes(y):
            return [dot(y,pr*vn)/(lam-ii*t) for lam,pr in zip(ev,projectors)]
        dm, bm = modes(dn), modes(src)
        equal(sum(dm),dp)
        dr = sum(w.real for lam,w in zip(ev,dm) if lr < lam < ur)
        di = sum(w.imag for lam,w in zip(ev,dm) if lam < ui)
        bc = acb(sum(w.real for lam,w in zip(ev,bm) if mr < lam < hi),
                 sum(w.imag for lam,w in zip(ev,bm) if lo < lam < mi))
        cut = J.imag*dr+J.real*di
        true_hist = sum(t*dot(Fbar,pr*Fbar)/(lam**2+t**2).sqrt()
                        for lam,pr in zip(ev,projectors))
        atom_cut = sum((J.real*w.imag for lam,w in zip(ev,dm) if lam.is_zero()),arb(0))
        if p == 97:
            equal(atom_cut,atom)
        values.update(cut_velocity=cut,cut_marked=(marked*bc).imag,
                      historical_B_squared=true_hist,
                      cut_joint=cut+(marked*bc).imag+ann+activity-Z-Ev,
                      zero_velocity=atom_cut)
    return dict(p=p,T=T,eta=f"{numerator}/{denominator}",generator=gen,precision_bits=ctx.prec,
                historical_positive_even=visited,hinge_even=supp,
                intervals=intervals(values),annulus_cut=geometry)


def annulus(K,P,M,j,xb,states,delta,v,theta,scale,occ,T,a,b,rho,G,p):
    dim, m = len(scale), b-a-1
    identity = eye(dim)
    C, L = K*P*M*P, K-P*M*P
    pencil = L*(K+j*j.transpose())*L
    def smooth(r):
        return (pencil**2+r**2*identity).solve(r**2*identity)
    mid = smooth(G/arb(T).sqrt())
    wp = (identity-smooth(rho))*P*v
    u = states[3*T+1]-states[3*T]
    donor, receiver = K*mid*K*u, mid*wp
    Y = -m*dot(delta-((identity+C)/2)**T*u,wp)
    Z = dot(theta*col(scale)+occ+states[a+1]+col(map(abs,states[a].entries())),v)
    Ev = dot(xb-states[a+1]-m*delta,v)
    powers = [i for i in range(T+1) if abs(arb(i)-arb(T)/2) <= (T*arb(T).log()).sqrt()]
    central = sum((arb(comb(T,i))/2**T * C**i for i in powers), arb_mat(dim,dim))
    ann = -m*dot(central*donor,receiver)
    geometry = None
    if p in (53,97,181):
        D2 = (P-C)**2
        sigma = G.sqrt()/arb(T)**(arb(3)/4)
        def retained(D):
            S = D*D.transpose()
            # Scalar Newton sign iteration preserves the sign of each
            # eigenvalue. A posteriori residual bounds its error in norm.
            X = S-sigma**2*identity
            for _ in range(32):
                X = (X+X.inv())/2
                error = sum(abs(z).upper()**2 for z in (X**2-identity).entries()).sqrt()
                if error < arb("1e-175"):
                    break
            assert error < arb("1e-175")
            high = (identity+X)/2
            for i in range(dim):
                for k in range(dim):
                    high[i,k] += arb(0,error)
            count = sum(high[i,i] for i in range(dim)).unique_fmpz()
            assert count is not None
            ZS = ((S+identity-high)**2).solve(high)
            F = S**2-D**2*(D.transpose()**2)
            candidates = ZS*F
            # Pivot choice is only a hint. Inverting the interval Gram
            # certifies eight independent columns, saturating the rank bound.
            _,_,order = qr(np.array(candidates.tolist(),dtype=float),pivoting=True)
            chosen = arb_mat([[candidates[i,int(k)] for k in order[:8]] for i in range(dim)])
            ct = chosen.transpose()
            proj = identity-high+chosen*(ct*chosen).solve(ct)
            equal(proj*proj,proj)
            equal(proj*candidates,candidates)
            return proj,identity-high,int(count)
        pi,low_i,ni = retained(D2)
        po,low_o,no = retained(D2.transpose())
        value = -m*dot(central*pi*donor,po*receiver)
        assert ni == no
        only_low = -m*dot(central*low_i*donor,low_o*receiver)
        assert abs(value-only_low) > 0
        scores = dict(narrowed_annulus=value,change=value-ann,low_only=only_low)
        if p in (53,181):
            saved = (ROOT/"research/paley-270-schur-centered-constant-atoms-prime.jsonl").read_text()
            old, = [r for r in map(json.loads,saved.splitlines())
                    if r["p"] == p and r.get("eta") == "119/1000"]
            baseline = arb(old["pivot"]["inherited_joint"])
            scores["original_schur_joint"] = baseline
            scores["narrowed_schur_joint"] = baseline+value-ann
        geometry = dict(upper_dimension=ni,input_retained=8,output_retained=8,
                        intervals={k:y.str(15) for k,y in scores.items()})
        assert abs(value-ann) > 0 and value.rad() < arb("1e-40")
    return ann,Y,Z,Ev,geometry


if __name__ == "__main__":
    for sample in [(53,119,1000),(97,1,200),(181,119,1000),(389,1,200)]:
        print(json.dumps(finite(*sample),sort_keys=True),flush=True)
