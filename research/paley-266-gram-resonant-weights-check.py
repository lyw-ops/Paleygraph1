"""Certified five-column Gram and inverse cuts for genuine prime hinge tests."""
import json
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parent
helpers = run_path(str(ROOT / "paley-265-smooth-mean-rank-correction-check.py"))
column, diagonal, dot, positive = (helpers[k] for k in ("column", "diagonal", "dot", "positive_part"))


def columns(*vectors):
    return arb_mat([[v[i, 0] for v in vectors] for i in range(vectors[0].nrows())])


def split(mat):
    """Eigenvalue enclosures and orthogonal projectors via Lagrange interpolation."""
    eigs = sorted((z.real for z in acb_mat(mat).eig(algorithm="rump")), key=float)
    eye = diagonal([1]*len(eigs))
    projectors = []
    for i, lam in enumerate(eigs):
        projector = eye
        for k, other in enumerate(eigs):
            if k != i:
                assert not (lam-other).contains(0)
                projector = projector*(mat-other*eye)/(lam-other)
        projectors.append(projector)
    return eigs, projectors


def run(p):
    n = (p-1)//2
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    gen = next(i for i in range(2, p) if len({pow(i, k, p) for k in range(p-1)}) == p-1)
    symbol = [pow((1-pow(gen, 2*k, p)) % p, n, p) for k in range(n)]
    symbol = [(-1 if z == p-1 else z) for z in symbol]
    assert symbol[0] == 0 and symbol[1:] == symbol[:0:-1]
    cos = [(arb(2*k)/n).cos_pi() for k in range(n)]
    ker = [sum(z*cos[i*k % n] for k, z in enumerate(symbol))/n for i in range(n)]
    K = arb_mat([[ker[(i-k) % n] for k in range(n)] for i in range(n)])
    T = next(t for t in range(1,n+1) if t**3 >= n)
    a, b = isqrt(T), 4*T
    m, d = b-a-1, b-a
    rho = 1/(T*arb(T+2).log())**2
    gamma = arb(T)**(arb(3)/2)*arb(T+2).log()**2
    cutoff = arb(T)**(arb(3)/4)*arb(T+2).log()
    eta = arb(119)/1000
    j = column([1/arb(n).sqrt()]*n)
    e = column([1]+[0]*(n-1))
    eye = diagonal([1]*n)
    P, Q = eye-j*j.transpose(), K+j*j.transpose()
    x, z, occ = column([0]*n), column([0]*n), column([0]*n)
    cold = []
    for t in range(b+1):
        cold.append(x)
        f = column([(x[0,0]**2+4).sqrt()] + list(map(abs, x.entries()[1:])))
        x = (x+K*f)/2
        if t < b:
            fw = column([(z[0,0]**2+4).sqrt()] + [(u**2+arb(4)/(n*T)).sqrt() for u in z.entries()[1:]])
            if t >= a+1:
                occ += (z+fw)/2
            z = (z+K*fw)/2
    raw = -cold[b]-column(map(abs, cold[a].entries()))-occ
    hinge = column([0]+[positive(u-eta*d/arb(n).sqrt()) for u in raw.entries()[1:]])
    H = dot(hinge,hinge).sqrt()
    assert H > 0
    v = hinge/H
    support = [i for i,u in enumerate(v.entries()) if u > 0]
    assert all(cold[t][i,0] < 0 for i in support for t in range(a+1,b))
    bulk = cold[b].entries()[1:]
    assert all(z > 0 or z < 0 or z.is_zero() for z in bulk)
    D = diagonal([1]+[1 if z > 0 else -1 for z in bulk])
    ell = 1-cold[b][0,0]/f[0,0]
    M = D-ell*e*e.transpose()
    mu = dot(j,f)/2
    h, cm = P*M*j, dot(j,M*j)
    hp = h-(1-cm)*j
    y, q, c = P*D*j, P*e, dot(j,D*j)
    L0 = Q-D
    V3 = columns(j,y,q)
    V = columns(j,y,q,L0*Q*y,L0*Q*q)
    W = arb_mat([[c-1,1,0],[1,0,0],[0,0,ell]])
    B0 = arb_mat([[1,0,0],[0,1,0],[0,0,1],[0,0,0],[0,0,0]])
    B1 = arb_mat([[1-c,0,0],[-1,0,0],[0,0,0],[0,1,0],[0,0,1]])
    cross = B0*W*B1.transpose()
    coeff = cross+cross.transpose()+B0*W*(V3.transpose()*Q*V3)*W*B0.transpose()
    r0v = (acb_mat(L0*Q*L0)-acb(0,rho)*acb_mat(eye)).solve(acb_mat(V))
    test = acb_mat(V.transpose())*r0v
    gram, projs = split(test.imag)
    assert all(g > 0 and (g > gamma or g < gamma) for g in gram)
    zero = arb_mat(5,5)
    small_eye = diagonal([1]*5)
    lo = sum((pr for g,pr in zip(gram,projs) if g < gamma),zero)
    ih = sum((pr/g.sqrt() for g,pr in zip(gram,projs)),zero)
    B = ih*(coeff.inv()+test.real)*ih
    vals, bp = split(B)
    assert all(abs(z) > cutoff or abs(z) < cutoff for z in vals)
    pl = sum((pr for z,pr in zip(vals,bp) if abs(z) < cutoff),zero)
    U = rho.sqrt()*r0v*acb_mat(ih)
    left = acb_mat(hp.transpose())*U
    right = U.transpose()*acb_mat(v)
    imag_id = acb(0,1)*acb_mat(small_eye)
    full = (acb_mat(B)+imag_id).inv()
    short_B = lo*B*lo
    compressed = acb_mat(lo)*(acb_mat(short_B)+imag_id).inv()*acb_mat(lo)
    short_vals, short_proj = split(short_B)
    assert all(abs(z) > cutoff or abs(z) < cutoff for z in short_vals)
    short_keep = sum((pr for z,pr in zip(short_vals,short_proj) if abs(z) < cutoff),zero)
    compressed_cut = compressed*acb_mat(short_keep)
    # Compress the perturbation coefficient first. This convention also works
    # with a singular compressed coefficient, by the product form of Woodbury.
    hh = sum((pr*g.sqrt() for g,pr in zip(gram,projs)),zero)
    g_low = acb_mat(lo*hh*coeff*hh*lo)
    theta_low = acb_mat(lo*ih*test.real*ih*lo)
    coeff_first = g_low*(acb_mat(small_eye)+(theta_low+imag_id)*g_low).inv()
    def score(matrix):
        return -m*mu*(left*matrix*right)[0,0].imag
    low_full = acb_mat(lo)*full*acb_mat(lo)
    low_cut = acb_mat(lo)*full*acb_mat(pl*lo)
    const = m*mu*(1-cm)*dot(j,v)
    binary_v = (acb_mat(L0*Q*L0)-acb(0,rho)*acb_mat(eye)).solve(acb_mat(v))
    base = m*mu*rho*(acb_mat(hp.transpose())*binary_v)[0,0].imag
    exact_mean = const+base+score(full)
    assert all(z.contains(0) and abs(z) < arb("1e-40")
               for z in (V*coeff*V.transpose()-((K-P*M*P)*Q*(K-P*M*P)-L0*Q*L0)).entries())
    saved = ROOT / "paley-265-smooth-mean-rank-correction-prime.jsonl"
    assert sha256(saved.read_bytes()).hexdigest() == "6a615143daee6d4460ddc8f4f651d0da83a9880ad202bf1747cbb246fbed0746"
    row = next(r for r in map(json.loads,saved.read_text().splitlines()) if r["p"] == p)
    ledger = {k:arb(v) for k,v in row["intervals"].items()}
    assert row["support"] == support and row["strict_visits"] == 0 and exact_mean.overlaps(ledger["exact_mean"])
    # Here J_T contains every i, so the recorded uncut annulus equals the central sum.
    assert (T*arb(T).log()).sqrt() > arb(T)/2
    other = (ledger["smooth_annulus"]+ledger["smooth_complementary_activity"]
             +ledger["outer_error"]+ledger["inner_error"]-ledger["Z"]-ledger["E_v"])
    assert (other+exact_mean).overlaps(H)
    # Isolate the prime quadratic marked coefficient on the original two cuts.
    assert (dot(q,Q*q)+arb(1)/n).contains(0)
    coeff_less = coeff+diagonal([0,0,ell**2/n,0,0])
    less = (acb_mat(ih*(coeff_less.inv()+test.real)*ih)+imag_id).inv()
    low_less = acb_mat(lo*pl)*less*acb_mat(pl*lo)
    out = dict(gram_cut=gamma, inverse_cut=cutoff, H=H, constant=const, baseline_hp=base,
               exact_mean=exact_mean, full=score(full), exterior=score(low_full),
               exterior_with_inverse_cut=score(low_cut), compressed=score(compressed),
               compressed_with_inverse_cut=score(compressed_cut),
               coefficient_first=score(coeff_first), compression_change=score(compressed)-score(low_full),
               fixed_cuts_quadratic_change=score(low_less)-score(low_cut))
    for key,matrix in (("exterior",low_full),("compressed",compressed),("coefficient_first",coeff_first),
                       ("exterior_with_inverse_cut",low_cut),("compressed_with_inverse_cut",compressed_cut)):
        out[key+"_excess"] = H+score(matrix)-score(full)
        assert out[key+"_excess"].overlaps(other+const+base+score(matrix))
    assert out["exterior_excess"] > 0 and out["compressed_excess"] < 0
    assert out["exterior_with_inverse_cut_excess"] > 0 and out["compressed_with_inverse_cut_excess"] < 0
    assert out["coefficient_first_excess"] > out["exterior_excess"]
    assert sum(g > gamma for g in gram) == 1 and sum(abs(z) < cutoff for z in vals) == 2
    assert all(z.rad() < arb("1e-35") for z in [*gram,*vals,*out.values()])
    return dict(p=p, generator=gen, T=T, eta="119/1000", support=support, strict_visits=0,
                gram=[z.str(14) for z in gram], B=[z.str(14) for z in vals],
                intervals={k:z.str(14) for k,z in out.items()})


if __name__ == "__main__":
    ctx.prec = 512
    for prime in (53,181):
        print(json.dumps(run(prime),sort_keys=True),flush=True)
