"""R274 finite binary64 diagnostics. Run from the repository root with -B."""
import hashlib
import json
import re
import sys
from math import isqrt, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft
from scipy.linalg import eigh
from scipy.sparse.linalg import LinearOperator, cg


ROOT = Path(__file__).resolve().parents[1]
STEM = "signed-real-mark-warm-ledger"


def check_inputs():
    folder = ROOT / "coordination/missions/round-274"
    mission, brief = [(folder/(STEM+ext)).read_bytes() for ext in (".md", ".brief.md")]
    assert hashlib.sha256(mission).hexdigest() == "112e870a056576dca56209b9c97b569fea817353fa24fc0e9ee9cb3f3884bbf4"
    assert hashlib.sha256(brief).hexdigest() == "c819fcf94081c8babccb46bbf8e61cad63d11ff87e2503a1c41a579dd123f2f1"
    mission, brief = mission.decode(), brief.decode()
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission + "\n" + brief, re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
    assert len(dict(refs)) == len(refs) == 14
    for name, expected in refs:
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def generator(p):
    factors = [k for k in range(2, p) if (p-1) % k == 0
               and all(k % d for d in range(2, isqrt(k)+1))]
    return next(g for g in range(2, p) if all(pow(g, (p-1)//k, p) != 1 for k in factors))


def check(p, numerator, denominator):
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p)+1))
    gen, n = generator(p), (p-1)//2
    T = next(k for k in range(1, n+1) if k**3 >= n)
    G, a, b = log(2+T), isqrt(T), 4*T
    l, theta = a+1, (numerator/denominator)*(b-a)/sqrt(n)
    symbol = np.array([pow(1-pow(gen, 2*k, p), n, p) for k in range(n//2+1)])
    symbol[symbol == p-1] = -1
    assert symbol[0] == 0 and np.all(abs(symbol[1:]) == 1)
    def K(y):
        return irfft(symbol*rfft(y), n=n)
    def Q(y):
        return (y-y.mean()+K(y))/2
    e = np.zeros(n)
    e[0] = 1
    x, z, occ, U = [np.zeros(n) for _ in range(4)]
    amplitude = np.full(n, 2/sqrt(n*T))
    amplitude[0] = 2
    maximum_cold = np.full(n, -np.inf)
    mean_charge = theta*sqrt(n)
    cold_history, warm_plus = [], []
    cold_occ = np.zeros(n)
    mean_difference_loss = 0.
    for k in range(b+1):
        f, fw = np.abs(x), np.hypot(z, amplitude)
        f[0] = np.hypot(x[0], 2)
        dx, dz = (K(f)-x)/2, (K(fw)-z)/2
        if k == a:
            xa, da, sigma = x.copy(), dx.copy(), abs(x[0])-f[0]
            U += 2*f
            mean_charge += f.sum()/sqrt(n)
        if k == l:
            start_gap = z-x
        if l <= k < b:
            np.maximum(maximum_cold, x, out=maximum_cold)
            occ += (z+fw)/2
            U += fw
            mean_charge += fw.sum()/(2*sqrt(n))
            cold_history.append(x)
            warm_plus.append(np.maximum(z,0))
            cold_occ += (x+f)/2
        if k < b:
            mean_difference_loss += ((fw-f).sum()/sqrt(n))**2/2
            x, z = x+dx, z+dz
    debit_vector = abs(xa)+occ+theta
    raw_gap = -x-debit_vector
    g = np.maximum(0, raw_gap)
    g[0] = 0
    H = np.linalg.norm(g)
    assert H > 0 and np.max(maximum_cold[g > 0]) < 0
    v = g/H
    uminus, uplus = (f-x)/2, (f+x)/2
    N = np.flatnonzero(x[1:] <= 0)+1
    aug = np.append(N, 0)
    ba = debit_vector[aug].copy()
    ba[-1] += uplus[0]
    correction = (z-x)-start_gap+da-sigma*e
    field = -Q(U)-mean_charge/sqrt(n)+correction
    assert np.max(abs(field[aug]-(uminus[aug]-ba))) < 2e-10
    debit = debit_vector @ v
    assert abs(H-(uminus @ v-debit)) < 1e-10
    facts = dict(p=p, generator=gen, eta=f"{numerator}/{denominator}", T=T,
                 hinge_sites=int((g > 0).sum()), largest_cold_on_hinge=maximum_cold[g > 0].max(),
                 terminal_energy=x@x, H=H, threshold=theta*v.sum(),
                 warm=occ@v, prefix=abs(xa)@v, debit=debit)
    sites = np.flatnonzero(g)
    cold_depth = -np.array([row[sites] for row in cold_history])
    warm_heights = np.array([row[sites] for row in warm_plus])
    assert (cold_depth > 0).all() and np.all(occ[sites] <= abs(x[sites])+1e-13)
    exact_occ = np.empty_like(warm_heights)
    # For negative warm heights only their positive part was stored. Rebuild
    # the actual occupation for the loss check in a second warm sweep.
    zw = np.zeros(n)
    for k in range(b):
        fw = np.hypot(zw,amplitude)
        if l <= k:
            exact_occ[k-l] = (zw[sites]+fw[sites])/2
        zw = (zw+K(fw))/2
    loss = 2*np.sum(cold_depth*exact_occ)
    assert loss+mean_difference_loss+np.linalg.norm(z-x)**2 <= 2*b/T+1e-10
    assert np.max(abs(exact_occ.sum(axis=0)-occ[sites])) < 2e-11
    L, J = int(sqrt(T)/G), max(1,int(sqrt(T)/G**3))
    stop = len(cold_depth)-L
    future = sum(cold_depth[j:j+stop] for j in range(J))/J
    select = (cold_depth[:stop] < G**2/sqrt(T)*abs(x[sites])) & (future < abs(x[sites])/G)
    localized = np.sum(warm_heights[:stop]*select,axis=0)@v[sites]
    projected_weight = np.sum(future*exact_occ[:stop])
    assert projected_weight <= (J-1)/2+4+1e-10
    facts["timing"] = dict(suffix=L, forward_length=J, localized=localized,
                  warm_minus_localized=occ@v-localized, cold_weighted_loss=loss,
                  mean_difference_loss=mean_difference_loss, forward_weight=projected_weight)
    kflat = sqrt(n)*np.max(abs(K(e)))
    bottom = 1/(T*G**2)
    top = max(bottom,2*kflat*(uminus@uminus)/(theta*sqrt(n)))
    deep = uminus*(uminus > top)
    inner = uminus*(uminus <= bottom)
    band = uminus-deep-inner
    threshold_correction = K(deep)
    assert np.max(abs(threshold_correction)) <= theta/2+1e-12
    exact_error = 2*(Q(dx)@v)+(uminus.sum()/n)*v.sum()
    band_score = -(K(band)@v)-debit-(threshold_correction@v)
    assert abs(H-(band_score-(K(inner)@v)+exact_error)) < 2e-10
    facts["physical_band"] = dict(flat_constant=kflat, lower_cut=bottom, upper_cut=top,
                  deep_count=int(np.sum(deep>0)), deep_sup_over_threshold=np.max(abs(threshold_correction))/theta,
                  signed_band=-(K(band)@v), tiny_donor=-(K(inner)@v),
                  flat_deep_threshold_correction=threshold_correction@v, endpoint_error=exact_error,
                  localized_score=band_score+occ@v-localized)
    facts["timing"]["warm_positive_total"] = np.sum(warm_heights,axis=0)@v[sites]
    facts["timing"]["warm_positive_site_times"] = int(np.sum(warm_heights>0))
    def compress(y, mask, gamma=0.):
        ext = np.zeros(n)
        ext[mask] = y
        return (Q(ext)+gamma*ext.mean())[mask]
    vn, q = v[N], Q(e)[N]
    for tag, lam in [("base", 1/T), ("decision", G**2/T)]:
        op = LinearOperator((len(N),len(N)), matvec=lambda y: compress(y,N)+lam*y, dtype=float)
        def solve(rhs):
            y, status = cg(op, rhs, rtol=2e-13, atol=0., maxiter=500)
            assert status == 0 and np.linalg.norm(op@y-rhs) < 5e-13
            return y
        y, yq = solve(vn), solve(q)
        raw, pivot = q@y, Q(e)[0]+lam-q@yq
        assert pivot >= lam*(1-1e-10)
        bulk = lam*(uminus[N]@y)
        mark = -uminus[0]*raw
        rem = Q(dx)[N]@y
        assert abs(H-(bulk+mark-debit+rem)) < 2e-10
        augop = LinearOperator((len(aug),len(aug)), matvec=lambda w: compress(w,aug)+lam*w, dtype=float)
        ay, status = cg(augop, v[aug], rtol=2e-13, atol=0., maxiter=500)
        mass = lam*(vn@y)
        beta = sqrt(lam/pivot)*raw
        assert status == 0 and abs(lam*(ay@v[aug])-mass-beta**2) < 2e-10
        facts[tag] = dict(shift=lam, mass=mass, pivot=pivot, normalized_mark=beta,
                          raw_mark=raw, signed_mark=mark, bulk=bulk, remainder=rem,
                          mark_minus_debit=mark-debit, joint=bulk+mark-debit)
    if p <= 2417:
        circ = Q(e)
        def matrix(mask, gamma):
            return circ[(mask[:,None]-mask[None,:]) % n]+gamma/n
        eig, basis = eigh(matrix(aug, 1/T))
        eps, high = T**(-2.5)/G**2, G**2/T
        assert np.min(abs(eig-eps)) > 1e-10 and np.min(abs(eig-high)) > 1e-10
        va = v[aug]
        dec = {}
        parts = []
        for label, keep in [("low", eig <= eps), ("middle", (eig > eps) & (eig < high)),
                            ("high", eig >= high)]:
            w = basis[:,keep]@(basis[:,keep].T@va)
            parts.append(w)
            dec[label] = dict(dimension=int(keep.sum()), receiver_norm=np.linalg.norm(w),
                              height=uminus[aug]@w, debit=ba@w, net=field[aug]@w)
        assert np.linalg.norm(sum(parts)-va) < 2e-11
        w = np.zeros(n)
        w[aug] = parts[0]
        assert abs(field@w) <= (np.linalg.norm(U)*sqrt(eps)+mean_charge*sqrt(eps*T)
                                +np.linalg.norm(correction))*np.linalg.norm(w)+2e-11
        dec["middle_high_debit"] = ba@(parts[1]+parts[2])
        dec["remaining"] = uminus[aug]@parts[1]-dec["middle_high_debit"]
        assert abs(H-(dec["remaining"]+dec["low"]["net"]+dec["high"]["height"])) < 2e-10
        widen = T**(-1.5)/G**2
        keep = eig <= widen
        wide_low = basis[:,keep]@(basis[:,keep].T@va)
        diff_occ = (occ-cold_occ)[aug]
        dec["wide_low_floor_difference"] = diff_occ@wide_low
        dec["wide_complement_floor_difference"] = diff_occ@(va-wide_low)
        assert abs(diff_occ@va-occ@v) < 2e-11
        facts["augmented_bands"] = dec
        eig, basis = eigh(matrix(N, 0.))
        lam = high
        weights = -uminus[0]*(basis.T@q)*(basis.T@vn)/(lam+eig)
        lower, upper = G**2*T**(-1.5), G**2/sqrt(T)
        facts["decision"]["draft_mark_bands"] = [weights[eig<=lower].sum(),
              weights[(eig>lower)&(eig<upper)].sum(), weights[eig>=upper].sum()]
        facts["decision"]["mark_through_G_over_T"] = weights[eig<=G/T].sum()
        assert abs(weights.sum()-facts["decision"]["signed_mark"]) < 2e-10
    return facts


def rounded(value):
    if isinstance(value, dict):
        return {k: rounded(v) for k, v in value.items()}
    if isinstance(value, list):
        return [rounded(v) for v in value]
    if isinstance(value, (float, np.floating)):
        return float(format(value if abs(value) > 1e-12 else 0., ".10g"))
    return value


def outward(p, num, den, frozen, frozen_rows):
    """Exact prime input in the orthonormal even basis, with Arb radii."""
    from flint import arb, ctx
    ctx.prec = 4096 if p == 389 else 2048
    col, eye, dot, rows, diag, norm = [frozen[k] for k in ("col","eye","dot","rows","diag","norm")]
    upper, same = frozen["upper"], frozen["same"]
    n = (p-1)//2
    T = next(i for i in range(1,n+1) if i**3 >= n)
    a, b, G = isqrt(T), 4*T, arb(2+T).log()
    size = [1]+[2]*(n//2-1)+[1]
    scale = [arb(m).sqrt() for m in size]
    dim = len(scale)
    from flint import arb_mat
    gen = generator(p)
    raw = [pow(1-pow(gen,2*k,p),n,p) for k in range(dim)]
    symbol = [-1 if s == p-1 else s for s in raw]
    cosine = [(arb(2*i)/n).cos_pi() for i in range(n)]
    basis = arb_mat([[scale[i]*scale[k]*cosine[i*k%n]/arb(n).sqrt()
                      for k in range(dim)] for i in range(dim)])
    K = basis*diag(symbol)*basis.transpose()
    e = col([1]+[0]*(dim-1))
    j = col(scale)/arb(n).sqrt()
    Q = (eye(dim)-j*j.transpose()+K)/2
    x = z = ow = oc = U = col([0]*dim)
    theta = arb(num)*(b-a)/(den*arb(n).sqrt())
    M = theta*arb(n).sqrt()
    states = []
    for k in range(b+1):
        f = col([(x[0,0]**2+4).sqrt()]+list(map(abs,x.entries()[1:])))
        fw = col([(z[i,0]**2+(4 if i == 0 else arb(4*size[i])/(n*T))).sqrt()
                  for i in range(dim)])
        dx = (K*f-x)/2
        if k == a:
            xa, da, sigma = x, dx, abs(x[0,0])-f[0,0]
            U += 2*f
            M += dot(j,f)
        if k == a+1:
            h_l = z-x
        if a < k < b:
            states.append(x)
            ow += (z+fw)/2
            oc += (x+f)/2
            U += fw
            M += dot(j,fw)/2
        if k < b:
            x = x+dx
            z = (z+K*fw)/2
    raw_debit = theta*col(scale)+ow+col(map(abs,xa.entries()))
    gaps = (-x-raw_debit).entries()
    assert all(t > 0 or t < 0 for t in gaps[1:]+x.entries()[1:])
    supp = [i for i in range(1,dim) if gaps[i] > 0]
    assert supp and all(state[i,0] < 0 for state in states for i in supp)
    v = col([gaps[i] if i in supp else 0 for i in range(dim)])
    H = norm(v)
    v = v/H
    N = [i for i in range(1,dim) if x[i,0] < 0]
    aug = N+[0]
    um, up = (f-x)/2, (f+x)/2
    ba = rows(raw_debit+up[0,0]*e,aug)
    ua, va, vn = rows(um,aug), rows(v,aug), rows(v,N)
    D = rows(-Q*U-M*j+z-x-h_l+da-sigma*e,aug)
    same(D,ua-ba)
    same(dot(D,va),H)
    same(dot(oc,v),arb(0))
    debit = dot(raw_debit,v)
    Iaug = eye(len(aug))
    def restrict(op, mask):
        return rows(rows(op,mask).transpose(),mask)
    Cg = restrict(Q+j*j.transpose()/T, aug)
    eps, lam = 1/(arb(T)**(arb(5)/2)*G**2), G**2/T
    low = Iaug-upper(Cg,eps.sqrt(),Iaug)
    high = upper(Cg,lam.sqrt(),Iaug)
    yl, yh = low*va, high*va
    ym = va-yl-yh
    wider = Iaug-upper(Cg,(eps*T).sqrt(),Iaug)
    dw = rows(ow-oc,aug)
    facts = dict(hinge=H, low_net=dot(D,yl), high_debit=dot(ba,yh),
                 high_height=dot(ua,yh), middle_height=dot(ua,ym),
                 middle_high_debit=dot(ba,ym+yh), warm=dot(ow,v),
                 wide_low_floor_difference=dot(dw,wider*va),
                 wide_complement_floor_difference=dot(dw,va-wider*va))
    same(H,facts["low_net"]+dot(ua,ym+yh)-facts["middle_high_debit"])
    same(facts["warm"],facts["wide_low_floor_difference"]+facts["wide_complement_floor_difference"])
    if p in (181,389):
        assert facts["high_debit"] < 0
    Cn = restrict(Q,N)
    Id = eye(len(N))
    q = rows(Q*e,N)
    for tag, shift in [("base",arb(1)/T),("decision",lam)]:
        shifted = Cn+shift*Id
        y, yq = shifted.solve(vn), shifted.solve(q)
        pivot = shift+dot(e,Q*e)-dot(q,yq)
        raw = dot(q,y)
        beta = (shift/pivot).sqrt()*raw
        excess = -um[0,0]*raw-debit
        mass = shift*dot(vn,y)
        augmass = shift*dot(va,(restrict(Q,aug)+shift*Iaug).solve(va))
        same(augmass,mass+beta**2)
        joint = shift*dot(rows(um,N),y)+excess
        same(H,joint+dot(rows(Q*dx,N),y))
        facts.update({tag+"_pivot":pivot,tag+"_normalized_mark":beta,tag+"_mass":mass,
                      tag+"_mark_minus_debit":excess,tag+"_joint":joint})
        if p in frozen_rows:
            saved = frozen_rows[p]["intervals"]
            assert beta.overlaps(arb(saved[("one" if tag=="base" else "log2")+"_normalized"]))
    for label,cut in [("draft_low",G**2/arb(T)**(arb(3)/2)),
                      ("draft_upper",G**2/arb(T).sqrt()),("improved_low",G/T)]:
        above = upper(Cn,cut.sqrt(),Id)
        part = (above if label=="draft_upper" else Id-above)*vn
        facts[label+"_signed_mark"] = -um[0,0]*dot(q,(Cn+lam*Id).solve(part))
    assert all(z.rad() < arb("1e-40") for z in facts.values())
    return dict(p=p,T=T,generator=gen,eta=f"{num}/{den}",precision_bits=ctx.prec,
                hinge_even=supp,intervals={key:z.str(16) for key,z in facts.items()})


def timing_witness(p):
    """Independent Acb DFT check of a warm-positive event on the actual hinge."""
    from flint import acb, arb, ctx
    ctx.prec = 2048
    n = (p-1)//2
    gen = generator(p)
    T = next(t for t in range(1,n+1) if t**3 >= n)
    a, b = isqrt(T), 4*T
    mult = [pow(1-pow(gen,2*k,p),n,p) for k in range(n)]
    mult = [-1 if s == p-1 else s for s in mult]
    def step(y, fy):
        freq = acb.dft(fy)
        back = acb.dft([s*u for s,u in zip(mult,freq)],inverse=True)
        assert all(u.imag.contains(0) for u in back)
        return [(yi+u.real)/2 for yi,u in zip(y,back)]
    x = [arb(0)]*n
    z, ow = x.copy(), x.copy()
    cold, warm = [], []
    floor4 = arb(4)/(n*T)
    for k in range(b):
        if k == a:
            xa = x
        f = [(4+x[0]**2).sqrt()]+[abs(u) for u in x[1:]]
        fw = [(4+z[0]**2).sqrt()]+[(u**2+floor4).sqrt() for u in z[1:]]
        if k > a:
            cold.append(x)
            warm.append(z)
            ow = [u+(v+w)/2 for u,v,w in zip(ow,z,fw)]
        x, z = step(x,f), step(z,fw)
    G = arb(T+2).log()
    L, J = int((arb(T).sqrt()/G).floor().unique_fmpz()), max(1,int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    theta = (b-a)/(200*arb(n).sqrt())
    gaps = [-u-abs(y)-o-theta for u,y,o in zip(x,xa,ow)]
    assert all(u>0 or u<0 for u in gaps[1:])
    sites = [i for i in range(1,n) if gaps[i]>0]
    H = sum(gaps[i]**2 for i in sites).sqrt()
    V, events, positive = arb(0), [], []
    for k,(xc,zw) in enumerate(zip(cold,warm)):
        for i in sites:
            assert xc[i] < 0 and (zw[i]>0 or zw[i]<0)
            if zw[i]>0:
                positive.append((k+a+1,i))
                if k+a+1 >= b-L:
                    continue
                near = G**2/arb(T).sqrt()*abs(x[i])+xc[i]
                persist = abs(x[i])/G+sum(cold[k+j][i] for j in range(J))/J
                assert (near>0 or near<0) and (persist>0 or persist<0)
                if near>0 and persist>0:
                    events.append((k+a+1,i))
                    V += gaps[i]/H*zw[i]
    assert V>0 and V.rad()<arb("1e-40")
    return dict(p=p,generator=gen,T=T,eta="1/200",precision_bits=ctx.prec,
                hinge_sites=sites,positive_warm_events=positive,retained_events=events,
                V=V.str(16),hinge=H.str(16))


if __name__ == "__main__":
    check_inputs()
    small = [(53,119,1000),(181,119,1000),(97,1,200),(389,1,200)]
    if sys.argv[1:] == ["--outward"]:
        prior = run_path(str(ROOT/"research/paley-273-augmented-negative-receiver-check.py"))
        frozen_rows = {r["p"]:r for r in map(json.loads,
                (ROOT/"research/paley-273-augmented-negative-receiver-prime.jsonl").read_text().splitlines())}
        for args in small:
            print(json.dumps(outward(*args,prior,frozen_rows),sort_keys=True),flush=True)
        print(json.dumps(timing_witness(2069),sort_keys=True),flush=True)
    elif len(sys.argv) == 1:
        for args in small+[(2069,1,200),(2417,1,200),(12553,1,200),(40009,1,200),(100049,1,200)]:
            print(json.dumps(rounded(check(*args)),sort_keys=True),flush=True)
    else:
        raise SystemExit("usage: check.py [--outward]")
