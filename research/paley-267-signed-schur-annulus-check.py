"""Outward replay of the exterior-tested Schur pivot and centered marked pivot."""
import json
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
HASHES = {
    "paley-265-smooth-mean-rank-correction-check.py": "99d5de78680fe09ff55b355283424272df7f403dc41a7e1740b57900111bec4e",
    "paley-265-smooth-mean-rank-correction-prime.jsonl": "6a615143daee6d4460ddc8f4f651d0da83a9880ad202bf1747cbb246fbed0746",
    "paley-266-gram-resonant-weights-check.py": "6df38456b0c9bb84ab8115e626124662c12c8263ea3fcc4ec326bdf9007da343",
    "paley-266-gram-resonant-weights-prime.jsonl": "ea38cc38de165a1d12d85ca2fb11836dd8f71c88890adddf9adee179346ca6fc",
}
for name, expected in HASHES.items():
    assert sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
prior = run_path(str(ROOT / "paley-266-gram-resonant-weights-check.py"))
col, cols, diag, dot, split, pos = (prior[k] for k in ("column", "columns", "diagonal", "dot", "split", "positive"))
cm = acb_mat
imag = acb(0, 1)


def equal(x, y):
    diff = x - y
    entries = diff.entries() if hasattr(diff, "entries") else [diff]
    assert all(t.contains(0) and abs(t) < arb("1e-40") for t in entries), entries


def norm(z):
    return sum(abs(t)**2 for t in z.entries()).sqrt()


def paired(u, mat, v):
    return (cm(u.transpose()) * mat * cm(v))[0, 0]


def ledger(name, p):
    row, = [r for r in map(json.loads, (ROOT / name).read_text().splitlines()) if r["p"] == p]
    return {k: arb(v) for k, v in row["intervals"].items()}


def prime(p):
    n = (p-1)//2
    assert all(p % i for i in range(2, isqrt(p)+1)) and p % 4 == 1
    assert len({pow(2, k, p) for k in range(p-1)}) == p-1
    T = next(k for k in range(1, n+1) if k**3 >= n)
    a, b = isqrt(T), 4*T
    m = b-a-1
    rho = 1/(T*arb(T+2).log())**2
    gamma = T*arb(T).sqrt()*arb(T+2).log()**2
    symbol = [pow(1-pow(2, 2*k, p), n, p) for k in range(n)]
    symbol = [(-1 if s == p-1 else s) for s in symbol]
    cos = [(arb(2*k)/n).cos_pi() for k in range(n)]
    ker = [sum(s*cos[k*i % n] for k, s in enumerate(symbol))/n for i in range(n)]
    K = arb_mat([[ker[(i-k) % n] for k in range(n)] for i in range(n)])
    eye = diag([1]*n)
    d0 = 1/arb(n).sqrt()
    j, e = col([d0]*n), col([1]+[0]*(n-1))
    P, Q = eye-j*j.transpose(), K+j*j.transpose()
    x = z = occ = col([0]*n)
    cold = []
    for time in range(b+1):
        cold.append(x)
        f = col([(4+x[0, 0]**2).sqrt()]+list(map(abs, x.entries()[1:])))
        x = (x+K*f)/2
        if time < b:
            fw = col([(4+z[0, 0]**2).sqrt()]+[(arb(4)/(n*T)+u**2).sqrt() for u in z.entries()[1:]])
            if time > a:
                occ += (z+fw)/2
            z = (z+K*fw)/2
    raw = -cold[b]-col(map(abs, cold[a].entries()))-occ
    hinge = col([0]+[pos(u-arb(119)/1000*(b-a)*d0) for u in raw.entries()[1:]])
    H = dot(hinge, hinge).sqrt()
    assert H > 0
    v = hinge/H
    support = [i for i, val in enumerate(v.entries()) if val > 0]
    assert all(cold[t][i, 0] < 0 for i in support for t in range(a+1, b+1))
    signs = cold[b].entries()[1:]
    assert all(t > 0 or t < 0 or t.is_zero() for t in signs)
    D = diag([1]+[1 if t > 0 else -1 for t in signs])
    ell = 1-cold[b][0, 0]/f[0, 0]
    M = D-ell*e*e.transpose()
    mu = dot(j, f)/2
    h, y, q = P*M*j, P*D*j, P*e
    hp = h-(1-dot(j, M*j))*j
    L0, Lc, L = Q-D, K-P*D*P, K-P*M*P
    def res(mat):
        return (cm(mat*Q*mat)-imag*rho*cm(eye)).inv()
    R0, Rc, R = (res(mat) for mat in (L0, Lc, L))
    # Full zero extensions of centered pencils. Feed centered tests to Rc and R.
    V3 = cols(j, y, q)
    V = cols(j, y, q, L0*Q*y, L0*Q*q)
    c = dot(j, D*j)
    W = arb_mat([[c-1,1,0],[1,0,0],[0,0,ell]])
    b0 = arb_mat([[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]])
    b1 = arb_mat([[1-c,0,0],[-1,0,0],[0,0,0],[0,1,0],[0,0,1]])
    cross = b0*W*b1.transpose()
    coeff = cross+cross.transpose()+b0*W*(V3.transpose()*Q*V3)*W*b0.transpose()
    test = cm(V.transpose())*R0*cm(V)
    vals, projections = split(test.imag)
    assert all(t > 0 for t in vals) and vals[-2] < gamma < vals[-1]
    ih = sum((proj/t.sqrt() for proj, t in zip(projections, vals)), arb_mat(5, 5))
    B = ih*(coeff.inv()+test.real)*ih
    U = rho.sqrt()*R0*cm(V*ih)
    i5 = diag([1]*5)
    high = projections[-1]
    lo = i5-high
    pivot = next(i for i in range(5) if high[i, i] > arb(1)/10)
    u = col([high[k, pivot]/high[pivot, pivot].sqrt() for k in range(5)])
    equal(u*u.transpose(), high)
    wc = lo*B*u
    inverse_e = cm(lo)*(cm(lo*B*lo)+imag*cm(i5)).inv()*cm(lo)
    schur_d = dot(u, B*u)+imag-paired(wc, inverse_e, wc)
    hd = schur_d.imag
    assert hd >= 1
    kappa = schur_d.real/hd
    transfer = cm(wc.transpose())*inverse_e/hd.sqrt()
    equal(norm(transfer)**2, 1-1/hd)
    xe = cm(lo)*U.transpose()*cm(hp)
    ze = cm(lo)*U.transpose()*cm(v)
    lx, rz = (transfer*xe)[0,0], (transfer*ze)[0,0]
    correction = -m*mu*(lx*rz/(kappa+imag)).imag
    inv = (cm(B)+imag*cm(i5)).inv()
    short = -m*mu*(xe.transpose()*inverse_e*ze)[0,0].imag
    full_exterior = -m*mu*(xe.transpose()*inv*ze)[0,0].imag
    equal(full_exterior-short, correction)

    # Centered binary pivot and cancellation of both inverse-square-root-n terms.
    mark = Lc*Q*q
    k0 = dot(q, Q*q)
    equal(k0, -arb(1)/n)
    jB, jN = (j+D*j)/2, (j-D*j)/2
    rb, rn = paired(jB, R0, jB), paired(jN, R0, jN)
    alpha = 1-4*rn
    Dstar = rb*(1-4*rn)+rn
    equal(4*Dstar, 1-abs(alpha)**2+imag*4/rho*abs(alpha)**2)
    xi = paired(jB, R0, e)
    omega = (xi*rho/imag).conjugate()
    Bform = cm([[-alpha/Dstar, -1/Dstar], [-1/Dstar, (4*rb-1)/Dstar]])
    t1 = cm([[omega.conjugate()/2],[-omega/2]])
    t2 = cm([[-arb(1)/2],[arb(1)/2]])
    yrow = cm([[2*rn/Dstar, -2*rb/Dstar]])
    equal(yrow+t2.transpose()*Bform, cm(1,2))
    equal(paired(y, Rc, y)-(t2.transpose()*Bform*t2)[0,0], -1)
    re = paired(e, R0, e)
    r, w, ra = paired(q, Rc, q), paired(q, Rc, mark), paired(mark, Rc, mark)
    equal(r, re-alpha*xi**2/Dstar)
    equal(w, -(1+imag*rho*r)/2+xi*omega/(2*Dstar))
    equal(ra-k0, -imag*rho*re.conjugate()-rho**2*re.real/2+(t1.transpose()*Bform*t1)[0,0])
    boundary_error = abs(omega)**2/(2*Dstar)+imag*alpha.conjugate()*omega**2/(2*rho*abs(Dstar)**2)
    equal(ra-k0+imag*rho*r.conjugate()+rho**2*r.real/2, boundary_error)
    equal(ra.imag/rho, norm(Rc*cm(mark))**2)
    A = 1+ell*w
    pivot2 = cm([[A, ell*r],[ell*(ra-k0), A]])
    receiver = P*v
    rhs = cm([[paired(q, Rc, receiver)], [paired(mark, Rc, receiver)]])
    sol = pivot2.solve(rhs)
    equal(sol[0,0], paired(q, R, receiver))
    equal(sol[1,0], paired(L*Q*q, R, receiver))
    beta = paired(jN, R0, v)
    equal(rhs[0,0], -xi*beta/Dstar)
    Dc = Dstar/rb
    yq, ya = paired(y, Rc, q), paired(y, Rc, mark)
    equal(yq, 2*rn*xi/Dstar)
    equal(ya, -d0+(omega+(rn/rb)*omega.conjugate())/Dc)
    ytrue = -2*beta/Dc-ell*(ya*sol[0,0]+yq*sol[1,0])
    scalar_mean = m*mu*rho*(ytrue-ell*d0*sol[0,0]).imag
    equal(scalar_mean, m*mu*rho*paired(h, R, receiver).imag)
    const = m*mu*(1-dot(j, M*j))*dot(j, v)
    baseline = m*mu*rho*paired(hp, R0, v).imag
    equal(scalar_mean, const+baseline-m*mu*(cm(hp.transpose())*U*inv*U.transpose()*cm(v))[0,0].imag)
    old = ledger("paley-266-gram-resonant-weights-prime.jsonl", p)
    prior_ledger = ledger("paley-265-smooth-mean-rank-correction-prime.jsonl", p)
    assert correction.overlaps(-old["compression_change"]) and scalar_mean.overlaps(old["exact_mean"])
    assert (T*arb(T).log()).sqrt() > arb(T)/2
    finite_slack = (prior_ledger["Z"]+prior_ledger["E_v"]-prior_ledger["smooth_annulus"]
                    -const-baseline-short-prior_ledger["smooth_complementary_activity"]
                    -prior_ledger["outer_error"]-prior_ledger["inner_error"])
    assert (correction-finite_slack).overlaps(old["exterior_excess"])
    terms = dict(schur_kappa=kappa, schur_imaginary_metric=hd,
                 normalized_left_abs=abs(lx), normalized_right_abs=abs(rz),
                 product_real=(lx*rz).real, product_imag=(lx*rz).imag,
                 signed_schur=correction, marked_mean=scalar_mean,
                 constant_mass=abs(alpha), overlap_abs=abs(omega),
                 r_real=r.real, r_imag=r.imag, det_abs=abs(pivot2.det()),
                 cancellation_error_over_rho=abs(ra-k0+imag*rho*r.conjugate())/rho,
                 row_norm_squared=ra.imag/rho)
    assert all(t.rad() < arb("1e-40") for t in terms.values())
    return dict(p=p, T=T, eta="119/1000", support=support, dimension_D=1,
                finite_slack_with_remainders=finite_slack.str(12),
                intervals={k:t.str(14) for k,t in terms.items()})


if __name__ == "__main__":
    ctx.prec = 640
    for p in (53, 181):
        print(json.dumps(prime(p), sort_keys=True), flush=True)
