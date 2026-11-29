"""R268 exact-input prime enclosures. Run from the repository root with -B."""
import json
import re
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
REPO = ROOT.parent


def check_inputs():
    mission = REPO / "coordination/missions/round-268"
    refs = "\n".join(path.read_text() for path in sorted(mission.glob("schur-positive-marked-band*.md")))
    expected = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", refs, re.M)
    record = re.search(r"^Coordinator record: (.+)\nRecord SHA-256: ([a-f0-9]{64})$", refs, re.M)
    expected.append(record.groups())
    assert record[2] == "dbe3491bef8cb6154c8217b1f414c5232fb08d73423f47e2ba21c096f87165f4"
    assert len(expected) == len(dict(expected)) == 16
    for name, digest in expected:
        assert sha256((REPO / name).read_bytes()).hexdigest() == digest, name


check_inputs()
old = run_path(str(ROOT / "paley-267-signed-schur-annulus-check.py"))
col, cols, diag, dot, split, pos = (old[k] for k in ("col", "cols", "diag", "dot", "split", "pos"))
equal, norm, cm, ii = (old[k] for k in ("equal", "norm", "cm", "imag"))


def compressed_band(A, source, lo, hi, t):
    """Negative-coordinate Gram, simple on the even coordinate block at these inputs."""
    gram = A * A.transpose()
    values, projectors = split(gram)
    assert all(lam > 0 and (lam < lo or lam > lo) and (lam < hi or lam > hi) for lam in values)
    inside = [pr for lam, pr in zip(values, projectors) if lo < lam < hi]
    projector = sum(inside, arb_mat(A.nrows(), A.nrows()))
    solution = (cm(gram) - ii*t*cm(diag([1]*A.nrows()))).solve(cm(A)*cm(source))
    return len(inside), norm(cm(projector)*solution)**2


def run(p):
    n = (p-1)//2
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p)+1))
    assert len({pow(2, k, p) for k in range(p-1)}) == p-1
    T = next(k for k in range(1, n+1) if k**3 >= n)
    a, b, G = isqrt(T), 4*T, arb(T+2).log()
    m, theta = b-a-1, arb(119)*(b-a)/(1000*arb(n).sqrt())
    rho = 1/(T*G)**2
    t = rho/4
    symbol = [pow(1-pow(2, 2*k, p), n, p) for k in range(n)]
    symbol = [-1 if val == p-1 else val for val in symbol]
    cos = [(arb(2*k)/n).cos_pi() for k in range(n)]
    kernel = [sum(v*cos[i*k % n] for k, v in enumerate(symbol))/n for i in range(n)]
    K = arb_mat([[kernel[(i-k) % n] for k in range(n)] for i in range(n)])
    eye, j, e = diag([1]*n), col([1/arb(n).sqrt()]*n), col([1]+[0]*(n-1))
    P, Q = eye-j*j.transpose(), K+j*j.transpose()
    x = warm = occ = col([0]*n)
    cold = []
    for time in range(b+1):
        cold.append(x)
        f = col([(4+x[0,0]**2).sqrt()] + list(map(abs, x.entries()[1:])))
        x = (x+K*f)/2
        if time < b:
            fw = col([(4+warm[0,0]**2).sqrt()] +
                     [(arb(4)/(n*T)+v**2).sqrt() for v in warm.entries()[1:]])
            if time > a:
                occ += (warm+fw)/2
            warm = (warm+K*fw)/2
    xb, delta = cold[b], x-cold[b]
    raw = -xb-col(map(abs, cold[a].entries()))-occ
    g = col([0]+[pos(v-theta) for v in raw.entries()[1:]])
    H = dot(g, g).sqrt()
    assert H > 0
    v = g/H
    support = [i for i, h in enumerate(g.entries()) if h > 0]
    assert all(cold[k][i,0] < 0 for k in range(a+1,b+1) for i in support)
    assert all(h < 0 or h > 0 or h.is_zero() for h in xb.entries()[1:])
    N = [i for i in range(1,n) if not xb[i,0] > 0]
    assert N == sorted((-i) % n for i in N)
    assert all(-xb[i,0] < G*theta or -xb[i,0] > G*theta for i in N)
    deep = [i for i in N if -xb[i,0] > G*theta]
    D = diag([-1 if i in N else 1 for i in range(n)])
    mu, cminus = dot(j,f)/2, (f[0,0]-xb[0,0])/2
    trial = col([xb[i,0]/cminus if i in N else 0 for i in range(n)])
    # All vectors tested are even. B is the orthonormal real even plus basis.
    frequencies = [k for k in range(n//2+1) if k == 0 or symbol[k] == 1]
    B = arb_mat([[cos[i*k % n]*(arb(1 if k in (0,n//2) else 2)/n).sqrt()
                  for k in frequencies] for i in range(n)])
    Bc = arb_mat([[B[i,k] for k in range(1,B.ncols())] for i in range(n)])
    def mask_rows(basis):
        return arb_mat([[basis[i,k]*(arb(1 if 2*i==n else 2)).sqrt()
                         for k in range(basis.ncols())] for i in N if i<=n//2])
    A, Ac = mask_rows(B), mask_rows(Bc)
    w0, u = B.transpose()*e, Bc.transpose()*e
    jc = col([1]+[0]*(B.ncols()-1))
    def smooth_rect(A):
        return (-ii*t)*(cm(A.transpose()*A)-ii*t*cm(diag([1]*A.ncols()))).inv()
    V, Vc = smooth_rect(A), smooth_rect(Ac)
    alpha, omega = V[0,0], (V*cm(w0))[0,0]
    mass = abs(alpha)
    z = cm(w0)-(omega/alpha)*cm(jc)
    kappa = (cm(w0.transpose())*V*cm(w0))[0,0]
    resid = kappa-omega**2/alpha
    equal(resid, (z.conjugate().transpose()*V*z)[0,0])
    equal(resid, (cm(u.transpose())*Vc*cm(u))[0,0])
    for basis_rows, source in ((A, z), (Ac, cm(u))):
        gram = basis_rows*basis_rows.transpose()
        inverse_test = (cm(gram)-ii*t*cm(diag([1]*gram.nrows()))).solve(cm(basis_rows)*source)
        equal(norm(inverse_test)**2, -resid.imag/t)
    q = P*e
    Lc = K-P*D*P
    r = (cm(q.transpose())*(cm(Lc*Q*Lc)-ii*rho*cm(eye)).solve(cm(q)))[0,0]
    equal(rho*r, (ii*kappa.conjugate()-t)/(1+ii*t)
          +alpha*omega.conjugate()**2/(t*(1-mass**2)+ii*mass**2))
    zeta = Bc.transpose()*delta/cminus
    equal(u, Bc.transpose()*trial+zeta)
    equal(mu/cminus, dot(j,e-trial))
    lo0 = mass/(arb(T)**(arb(5)/2)*G**2)
    hi0 = 1/(arb(T).sqrt()*mass**2*G)
    rank0, middle = compressed_band(A, z, lo0, hi0, t)
    lo, hi = lo0/mass, 1/(T*G)
    rank, velocity = compressed_band(Ac, zeta, lo, hi, t)
    _, rootband = compressed_band(Ac, u, lo, hi, t)
    # Actual retained real Schur numerator and its deep-site part on the fixed inverse.
    L0 = Q-D
    y, c = P*D*j, dot(j,D*j)
    ell = 1-xb[0,0]/f[0,0]
    V3 = cols(j,y,q)
    physical = cols(j,y,q,L0*Q*y,L0*Q*q)
    W = arb_mat([[c-1,1,0],[1,0,0],[0,0,ell]])
    b0 = arb_mat([[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]])
    b1 = arb_mat([[1-c,0,0],[-1,0,0],[0,0,0],[0,1,0],[0,0,1]])
    cross = b0*W*b1.transpose()
    coeff = cross+cross.transpose()+b0*W*(V3.transpose()*Q*V3)*W*b0.transpose()
    rcols = (cm(L0*Q*L0)-ii*rho*cm(eye)).solve(cm(physical))
    test = cm(physical.transpose())*rcols
    vals, projs = split(test.imag)
    assert vals[0]>0 and vals[-2]<T*arb(T).sqrt()*G**2<vals[-1]
    ih = sum((pr/vv.sqrt() for vv,pr in zip(vals,projs)), arb_mat(5,5))
    Bsmall = ih*(coeff.inv()+test.real)*ih
    U = rho.sqrt()*rcols*cm(ih)
    high = projs[-1]
    index = next(i for i in range(5) if high[i,i] > arb(1)/10)
    dvec = col([high[k,index]/high[index,index].sqrt() for k in range(5)])
    low = diag([1]*5)-high
    block = cm(low)*(cm(low*Bsmall*low)+ii*cm(diag([1]*5))).inv()*cm(low)
    crossvec = low*Bsmall*dvec
    deff = dot(dvec,Bsmall*dvec)+ii-(cm(crossvec.transpose())*block*cm(crossvec))[0,0]
    kschur = deff.real/deff.imag
    transfer = cm(crossvec.transpose())*block*cm(low)*U.transpose()/deff.imag.sqrt()
    right = (transfer*cm(v))[0,0]
    hp = col([-2*j[i,0] if i in N else -ell*j[0,0] if i==0 else 0 for i in range(n)])
    leftdeep = col([-2*j[i,0] if i in deep else 0 for i in range(n)])
    prod = (transfer*cm(hp))[0,0]*right
    cutoff = arb(T)**(arb(3)/4)*G
    assert abs(kschur) < 1/cutoff and abs(kschur) < cutoff.sqrt()
    real = m*mu*prod.real/(1+kschur**2)
    phase = -m*mu*kschur*prod.imag/(1+kschur**2)
    deep_score = m*mu*((transfer*cm(leftdeep))[0,0]*right).real/(1+kschur**2)
    prior, = [row for row in map(json.loads,(ROOT/"paley-267-signed-schur-annulus-prime.jsonl").read_text().splitlines()) if row["p"]==p]
    assert prior["support"] == support
    def overlaps(key, val):
        assert arb(prior["intervals"][key]).overlaps(val), key
    overlaps("signed_schur", real+phase)
    overlaps("constant_mass", mass)
    overlaps("r_real", r.real)
    overlaps("r_imag", r.imag)
    slack = arb(prior["finite_slack_with_remainders"])
    orbit = old["ledger"]("paley-265-smooth-mean-rank-correction-prime.jsonl", p)
    schur = old["ledger"]("paley-266-gram-resonant-weights-prime.jsonl", p)
    assert (T*arb(T).log()).sqrt() > arb(T)/2
    drift = sum(dot(cold[k+1]-cold[k]-delta, v) for k in range(a+1,b))
    debit = theta*sum(v.entries())+dot(occ+cold[a+1]+col(map(abs,cold[a].entries())), v)
    assert orbit["Z"].overlaps(debit) and orbit["E_v"].overlaps(drift)
    reconstructed = (debit+drift-orbit["smooth_annulus"]-schur["constant"]-schur["baseline_hp"]
                     -schur["compressed"]-orbit["smooth_complementary_activity"]
                     -orbit["outer_error"]-orbit["inner_error"])
    assert slack.overlaps(reconstructed)
    assert slack > 0 and real > slack and real+phase > slack
    assert real-deep_score < slack and real+phase-deep_score < slack
    result = dict(mass=mass, orbit_coefficient=mu/cminus, coefficient_distance=abs(omega/alpha-mu/cminus),
                  original_lo=lo0, original_hi=hi0, positive_mid=middle, centered_lo=lo, centered_hi=hi,
                  centered_root_mid=rootband, centered_velocity_mid=velocity, X=rho.sqrt()*abs(r),
                  real_schur=real, phase_schur=phase, deep_real=deep_score, residual_real=real-deep_score)
    assert all(vv.rad() < arb("1e-40") for vv in result.values())
    return dict(p=p,T=T,eta="119/1000",precision=ctx.prec,support=support,deep_sites=deep,
                rank_even_original=rank0,rank_even_centered=rank,
                finite_slack=prior["finite_slack_with_remainders"],
                intervals={k:vv.str(16) for k,vv in result.items()})


if __name__ == "__main__":
    ctx.prec = 1024
    for prime in (53,181):
        print(json.dumps(run(prime), sort_keys=True), flush=True)
