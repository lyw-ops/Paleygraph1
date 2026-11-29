"""Outward replay on the even inversion space of the two exact prime orbits."""
import json
import re
from hashlib import sha256
from math import comb, isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent
MISSIONS = REPO / "coordination/missions/round-269"
mission_hashes = {
    "schur-two-velocity-tests.md": "229977d45c494e227ecf5914f31f940d187655e0bdc3f88dad82825a11df5860",
    "schur-two-velocity-tests.brief.md": "7ca999518ef9ac55460246df9aee7d86ca1cefc6bf056b60d177bb4bd529781e",
}
for name, digest in mission_hashes.items():
    assert sha256((MISSIONS / name).read_bytes()).hexdigest() == digest
refs = "\n".join((MISSIONS / name).read_text() for name in mission_hashes)
expected = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", refs, re.M)
expected.append(re.search(r"^Coordinator record: (.+)\nRecord SHA-256: ([a-f0-9]{64})$", refs, re.M).groups())
assert len(expected) == len(dict(expected)) == 17
for name, digest in expected:
    assert sha256((REPO / name).read_bytes()).hexdigest() == digest, name

old = run_path(str(ROOT / "paley-267-signed-schur-annulus-check.py"))
col, cols, diag, dot, split, pos, equal, norm = (
    old[k] for k in ("col", "cols", "diag", "dot", "split", "pos", "equal", "norm"))
ii = acb(0, 1)
cm = acb_mat


def identity(d):
    return diag([1]*d)


def rows(matrix, indices):
    return arb_mat([[matrix[i, k] for k in range(matrix.ncols())] for i in indices])


def read_row(round_id, p):
    path, = ROOT.glob(f"paley-{round_id}-*prime.jsonl")
    row, = [r for r in map(json.loads, path.read_text().splitlines()) if r["p"] == p]
    return row


def run(p):
    n = (p-1)//2
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    assert len({pow(2, i, p) for i in range(p-1)}) == p-1
    T = next(k for k in range(1, n+1) if k**3 >= n)
    a, b, G = isqrt(T), 4*T, arb(T+2).log()
    m, theta = b-a-1, arb(119)*(b-a)/(1000*arb(n).sqrt())
    rho = 1/(T*G)**2
    t, tau = rho/4, G/arb(T).sqrt()
    # Coordinates in the normalized indicator basis of inversion pairs.
    dim = n//2+1
    size = [1 if k in (0,n//2) else 2 for k in range(dim)]
    scale = [arb(v).sqrt() for v in size]
    symbol = [pow(1-pow(2,2*k,p), n,p) for k in range(dim)]
    symbol = [-1 if v == p-1 else v for v in symbol]
    cos = [(arb(2*i)/n).cos_pi() for i in range(n)]
    B = arb_mat([[scale[i]*scale[k]*cos[i*k % n]/arb(n).sqrt()
                  for k in range(dim)] for i in range(dim)])
    Bc = rows(B.transpose(), [k for k in range(dim) if symbol[k] == 1]).transpose()
    K = B*diag(symbol)*B.transpose()
    j, e = col([v/arb(n).sqrt() for v in scale]), col([1]+[0]*(dim-1))
    eye, P = identity(dim), identity(dim)-j*j.transpose()
    Q, Pi = K+j*j.transpose(), Bc*Bc.transpose()
    equal(Pi, (K+P)/2)
    x = warm = occ = col([0]*dim)
    cold = []
    for k in range(b+1):
        cold.append(x)
        f = col([(4+x[0,0]**2).sqrt()]+list(map(abs,x.entries()[1:])))
        x = (x+K*f)/2
        if k < b:
            fw = col([(4+warm[0,0]**2).sqrt()] +
                     [(arb(4*size[i])/(n*T)+warm[i,0]**2).sqrt() for i in range(1,dim)])
            if k > a:
                occ += (warm+fw)/2
            warm = (warm+K*fw)/2
    xb, delta = cold[b], x-cold[b]
    raw = -xb-col(map(abs,cold[a].entries()))-occ-theta*col(scale)
    g = col([0]+[pos(v) for v in raw.entries()[1:]])
    H = norm(g)
    assert H > 0
    v = g/H
    supp = [i for i in range(dim) if g[i,0] > 0]
    assert all(cold[k][i,0] < 0 for i in supp for k in range(a+1,b+1))
    assert all(h > 0 or h < 0 or h.is_zero() for h in xb.entries()[1:])
    N = [i for i in range(1,dim) if not xb[i,0] > 0]
    D = diag([-1 if i in N else 1 for i in range(dim)])
    ell = 1-xb[0,0]/f[0,0]
    M = D-ell*e*e.transpose()
    mu, cminus = dot(j,f)/2, (f[0,0]-xb[0,0])/2
    w, q, y, h = P*v, P*e, P*D*j, P*M*j
    L0, Lc, L = Q-D, K-P*D*P, K-P*M*P

    def resolvent(base):
        return (cm(base*Q*base)-ii*rho*cm(eye)).inv()
    R0, Rc, R = map(resolvent, (L0,Lc,L))
    F = rows(Bc,N)
    Cn = F*F.transpose()
    jn, vn, dn = (rows(vec,N) for vec in (j,v,delta))
    un = F*Bc.transpose()*e
    neg_eye = identity(len(N))
    Rn = (cm(Cn)-ii*t*cm(neg_eye)).inv()
    Gpos = (Cn+t*neg_eye).inv()
    Fpos = F.transpose()*F
    root = Bc.transpose()*e
    rhat = (cm(root.transpose())*(cm(Fpos)-ii*t*cm(identity(F.ncols()))).solve(cm(root)))[0,0]
    cN = Cn+jn*jn.transpose()
    equal(mu*jn, dn-F*(Bc.transpose()*f))

    def pair(left, mat, right):
        return (cm(left.transpose())*mat*cm(right))[0,0]
    jneg, jpos = (eye-D)*j/2, (eye+D)*j/2
    rN, rB = pair(jneg,R0,jneg), pair(jpos,R0,jpos)
    alpha, omega = 1-4*rN, (rho*pair(jpos,R0,e)/ii).conjugate()
    # xi_B(e)=i conjugate(omega)/rho.
    equal(alpha, 1/(1+pair(jn,Rn,jn)))
    equal(omega/alpha, 1/arb(n).sqrt()-pair(jn,Rn,un))
    s, W = abs(alpha), abs(omega/alpha)
    xhat = rho.sqrt()*abs(rhat)/4
    chi = W*xhat/((1+W**2)**2+xhat**2)
    beta, ds = pair(jneg,R0,v), rB*alpha+rN
    am = Lc*Q*q
    g2 = pair(am,Rc,w)
    marked_pair = pair(un,Rn,vn)
    equal(g2, marked_pair/2+(omega/alpha-omega.conjugate())*beta/(2*ds))
    r, wa, ra = pair(q,Rc,q), pair(q,Rc,am), pair(am,Rc,am)
    k0, Am = dot(q,Q*q), 1+ell*wa
    det = Am**2-ell**2*r*(ra-k0)
    Du, Dz = (rB*omega+rN*omega.conjugate())/ds, 2*rN*pair(jpos,R0,e)/ds
    g1 = -pair(jpos,R0,e)*beta/ds
    equal(g1, pair(q,Rc,w))
    fullrow = -2*rB*beta/ds-ell*((Du*Am-Dz*ell*(ra-k0))*g1+
                                  (Dz*Am-Du*ell*r)*g2)/det
    equal(fullrow, pair(h,R,w))
    physical_mean = m*mu*rho*fullrow.imag
    coeff = m*mu*rho*ell**2*Du*r/(2*det)
    xi = Bc.transpose()*((eye+D)/2-e*e.transpose())*delta/cminus
    src = F*xi
    lo, hi = 1/(arb(T)**(arb(5)/2)*G**2), 1/(T*G)
    low_real = max(lo,t/arb(T)**(arb(1)/6))
    high_imag = min(hi,(t**2/(T*G))**(arb(1)/3))
    eigen, projectors = split(Cn)
    assert all(z > 0 for z in eigen)
    assert all(z < cut or z > cut for z in eigen for cut in (lo,hi,low_real,high_imag))
    negative_test = dot(dn,Gpos*dn)
    low_negative = sum(norm(pr*dn)**2/(lam+t) for lam,pr in zip(eigen,projectors) if lam < hi)
    assert 0 < low_negative < negative_test
    kept = [i for i,z in enumerate(eigen) if lo < z < hi]

    def paired_velocity(i):
        return dot(vn,projectors[i]*src)/(eigen[i]-ii*t)
    zband = sum((paired_velocity(i) for i in kept),acb(0))
    zcut = acb(sum(paired_velocity(i).real for i in kept if eigen[i] > low_real),
               sum(paired_velocity(i).imag for i in kept if eigen[i] < high_imag))
    velnorm = sum(norm(projectors[i]*src)**2/(eigen[i]**2+t**2) for i in kept)
    weighted = (mu*chi)**2*velnorm
    scalar = (mu*chi*abs(zband))**2
    assert 0 < scalar < weighted
    # Smooth signed ledger and the exterior restriction of the full normalized inverse.
    Lambda = L*Q*L

    def smooth(radius):
        return (Lambda*Lambda+radius**2*eye).solve(radius**2*eye)
    Lt, Lr = smooth(tau), smooth(rho)
    C = K*P*M*P
    lag = cold[3*T+1]-cold[3*T]
    donor, receiver = K*Lt*K*lag, Lt*(eye-Lr)*w
    ann = arb(0)
    assert (T*arb(T).log()).sqrt() > arb(T)/2
    for i in range(T+1):
        if abs(arb(i)-arb(T)/2) <= (T*arb(T).log()).sqrt():
            ann -= arb(m*comb(T,i))/2**T*dot(donor,receiver)
        donor = C*donor
    Ys = -m*dot(delta-((eye+C)/2)**T*lag,(eye-Lr)*w)
    Z = theta*dot(col(scale),v)+dot(occ+cold[a+1]+col(map(abs,cold[a].entries())),v)
    Ev = dot(xb-cold[a+1]-m*delta,v)
    equal(H, -m*dot(delta,w)-Z-Ev)
    c = dot(j,D*j)
    V3, V = cols(j,y,q), cols(j,y,q,L0*Q*y,L0*Q*q)
    small = arb_mat([[c-1,1,0],[1,0,0],[0,0,ell]])
    b0 = arb_mat([[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]])
    b1 = arb_mat([[1-c,0,0],[-1,0,0],[0,0,0],[0,1,0],[0,0,1]])
    cross = b0*small*b1.transpose()
    coeff0 = cross+cross.transpose()+b0*small*(V3.transpose()*Q*V3)*small*b0.transpose()
    rv = R0*cm(V)
    test = cm(V.transpose())*rv
    vals, projs = split(test.imag)
    gamma, bstar = T*arb(T).sqrt()*G**2, arb(T)**(arb(3)/4)*G
    assert vals[0] > 0 and vals[-2] < gamma < vals[-1]
    ih = sum((pr/x.sqrt() for x,pr in zip(vals,projs)),arb_mat(5,5))
    Bsmall = ih*(coeff0.inv()+test.real)*ih
    U = rho.sqrt()*rv*cm(ih)
    high, low = projs[-1], identity(5)-projs[-1]
    index = next(i for i in range(5) if high[i,i] > arb(1)/10)
    dd = col([high[i,index]/high[index,index].sqrt() for i in range(5)])
    block = cm(low)*(cm(low*Bsmall*low)+ii*cm(identity(5))).inv()*cm(low)
    cc = low*Bsmall*dd
    deff = dot(dd,Bsmall*dd)+ii-pair(cc,block,cc)
    kappa = deff.real/deff.imag
    assert abs(kappa) < 1/bstar and abs(kappa) < bstar.sqrt()
    transfer = cm(cc.transpose())*block*U.transpose()/deff.imag.sqrt()
    assert all(-xb[i,0] < G*theta*scale[i] or -xb[i,0] > G*theta*scale[i] for i in N)
    shallow = col([jn[k,0] if -xb[i,0] < G*theta*scale[i] else 0 for k,i in enumerate(N)])
    eps = 1/(T*arb(T).sqrt()*G**2)
    nv, npj = split(cN)
    assert all(x < eps or x > eps for x in nv)
    shortened = -2*sum((pr for x,pr in zip(nv,npj) if x > eps),arb_mat(len(N),len(N)))*shallow
    embed = rows(eye,N).transpose()
    short_real = m*mu*((transfer*cm(embed*shortened))[0,0]*(transfer*cm(v))[0,0]).real/(1+kappa**2)
    reciprocal = sum((pr/(4*x) for x,pr in zip(nv,npj) if x > eps),arb_mat(len(N),len(N)))
    static = reciprocal*shortened
    aa, bb = dot(jn,static), dot(un,static)
    real_columns = col([aa,-(1+c)*aa,-aa/arb(n).sqrt(),2*(1-c)*aa-dot(jn,shortened),2*bb])
    equal(real_columns,V.transpose()*embed*static)
    lifted = U.transpose()*cm(embed*shortened)
    static_lift = rho.sqrt()*cm(ih*real_columns)
    equal(lifted-static_lift,ii*rho*U.transpose()*cm(embed*static))
    static_left = (cm(cc.transpose())*block*static_lift)[0,0]/deff.imag.sqrt()
    static_score = m*mu*(static_left*(transfer*cm(v))[0,0]).real/(1+kappa**2)
    static_cost = m*mu*rho*norm(static)
    assert 0 < abs(short_real-static_score) < static_cost
    full_inv = (cm(Bsmall)+ii*cm(identity(5))).inv()
    cM = dot(j,M*j)
    hp = h-(1-cM)*j
    constant = m*mu*(1-cM)*dot(j,v)
    baseline = m*mu*rho*pair(hp,R0,v).imag
    compressed = -m*mu*(cm(hp.transpose())*U*block*U.transpose()*cm(v))[0,0].imag
    equal(physical_mean,constant+baseline-
          m*mu*(cm(hp.transpose())*U*full_inv*U.transpose()*cm(v))[0,0].imag)
    ledger = read_row(265,p)["intervals"]
    for key,value in (("smooth_annulus",ann),("Z",Z),("E_v",Ev),("smooth_complementary_activity",Ys),
                      ("exact_mean",physical_mean)):
        assert arb(ledger[key]).overlaps(value),key
    for key,value in (("constant",constant),("baseline_hp",baseline),("compressed",compressed)):
        assert arb(read_row(266,p)["intervals"][key]).overlaps(value),key
    signed = short_real+constant+baseline+compressed+ann+Ys-Z-Ev
    finite = signed+arb(ledger["inner_error"])+arb(ledger["outer_error"])
    inherited_268 = read_row(268,p)
    assert inherited_268["support"] == sorted({site for i in supp for site in (i,(-i)%n)})
    original_real = m*mu*((transfer*cm(hp))[0,0]*(transfer*cm(v))[0,0]).real/(1+kappa**2)
    assert original_real.overlaps(arb(inherited_268["intervals"]["real_schur"]))
    assert (short_real-finite).overlaps(arb(read_row(267,p)["finite_slack_with_remainders"]))
    intervals = dict(energy=norm(xb)**2,H=H,mu=mu,constant_mass=s,negative_test=negative_test,low_negative_test=low_negative,
                     constant_test=dot(jn,Gpos*jn),positive_norm_test=weighted,positive_receiver_test=scalar,
                     band_pair_real=zband.real,band_pair_imag=zband.imag,cut_pair_real=zcut.real,
                     cut_pair_imag=zcut.imag,marked_pair_real=marked_pair.real,marked_pair_imag=marked_pair.imag,
                     full_rhs_real=g2.real,full_rhs_imag=g2.imag,coefficient_real=coeff.real,
                     coefficient_imag=coeff.imag,mean=physical_mean,retained_velocity_mean=(coeff*zcut).imag,
                     short_real=short_real,static_real=static_score,static_change=static_score-short_real,
                     static_cost_bound=static_cost,static_signed=signed+static_score-short_real,annulus=ann,Y_s=Ys,Z=Z,E_v=Ev,short_signed=signed)
    assert abs((coeff*zcut).imag) > 0 and zband.imag > 0 and zcut.imag.is_zero()
    assert all(x.rad() < arb("1e-40") for x in intervals.values())
    return dict(p=p,T=T,precision=ctx.prec,eta="119/1000",even_negative_dimension=len(N),
                even_mid_rank=len(kept),even_low_uncentered_rank=sum(x < eps for x in nv),
                real_rank=sum(eigen[i] > low_real for i in kept),
                imaginary_rank=sum(eigen[i] < high_imag for i in kept),strict_positive_hinge_visits=0,
                ordinary_support=sorted({j for i in supp for j in (i,(-i)%n)}),
                finite_short_with_inherited_remainders=finite.str(14),
                intervals={k:x.str(16) for k,x in intervals.items()})

if __name__ == "__main__":
    ctx.prec = 1024
    for prime in (53,181):
        print(json.dumps(run(prime),sort_keys=True),flush=True)
