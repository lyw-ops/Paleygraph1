"""Outward checks of the R276 donor restriction on the fixed-M R275 score."""
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import re
from runpy import run_path

from flint import acb, arb, ctx


ROOT = Path(__file__).resolve().parents[1]
STEM = "signed-depth-band-comparison"
ZERO = arb(0)


def bind_inputs():
    folder = ROOT / "coordination/missions/round-276"
    docs = []
    for suffix, digest in [
        (".md", "037be0f25b767a6561ad06605ebdd6da9cfa03481652291ee92e8f2b88162275"),
        (".brief.md", "878bff865cebf49711477da7056eeb88e9d80826998bcd5924181b849fe27cc9"),
    ]:
        data = (folder / (STEM + suffix)).read_bytes()
        assert sha256(data).hexdigest() == digest
        docs.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(docs), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", docs[0]).groups())
    assert len(dict(refs)) == len(refs) == 16
    for name, digest in refs:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name


def norm(row):
    return dot(row, row).sqrt()


def col_mean(rows):
    return [sum(col, ZERO) / len(rows) for col in zip(*rows, strict=True)]


def orbit(K, n, T, b, warm):
    x = [ZERO] * n
    states, positive, negative = [], [], []
    bulk = arb(4)/(n*T) if warm else ZERO
    for t in range(b+1):
        f = [(x[0]**2+4).sqrt()] + [
            (y**2+bulk).sqrt() if warm else abs(y) for y in x[1:]
        ]
        states.append(x)
        positive.append([(z+y)/2 for y,z in zip(x,f)] if warm else
                        [(x[0]+f[0])/2] + [y.max(ZERO) for y in x[1:]])
        if not warm:
            negative.append([(f[0]-x[0])/2] + [(-y).max(ZERO) for y in x[1:]])
        if t < b:
            x = [(y+z)/2 for y,z in zip(x,K(f))]
    return states, positive, negative


def dec(x):
    assert x.rad() < arb("1e-50")
    return x.str(16)


def check(row):
    ctx.prec = 1024
    p, T = row["p"], row["T"]
    eta = arb(row["eta"].split("/")[0]) / int(row["eta"].split("/")[1])
    n, a, b = (p-1)//2, isqrt(T), 4*T
    assert p % 4 == 1 and all(p % k for k in range(2,isqrt(p)+1))
    assert (T-1)**3 < n <= T**3
    gen = generator(p)
    assert len({pow(gen,k,p) for k in range(p-1)}) == p-1
    raw = [pow(1-pow(gen,2*k,p),n,p) for k in range(n)]
    symbol = [-1 if e == p-1 else e for e in raw]
    assert symbol[0] == 0 and all(abs(e) == 1 for e in symbol[1:])

    def K(f):
        values = acb.dft([s*y for s,y in zip(symbol,acb.dft(f))], inverse=True)
        assert all(y.imag.contains(0) for y in values)
        return [y.real for y in values]

    x,C,A = orbit(K,n,T,b,False)
    z,c,_ = orbit(K,n,T,b,True)
    G = arb(T+2).log()
    rootn = arb(n).sqrt()
    theta = eta*(b-a)/rootn
    omega = [y*(b-a-1) for y in col_mean(c[a+1:b])]
    gaps = [-x[b][i]-abs(x[a][i])-omega[i]-theta for i in range(n)]
    sites = [i for i in range(1,n) if greater(gaps[i],ZERO)]
    assert all(x[t][i] < 0 for i in sites for t in range(a+1,b))
    H = norm([gaps[i] for i in sites])
    v = [ZERO]*n
    for i in sites:
        v[i] = gaps[i]/H
    lag = int((arb(T).sqrt()/G).floor().unique_fmpz())
    J = max(1,int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    timed = [ZERO]*n
    for i in sites:
        r = -x[b][i]
        for t in range(a+1,b-lag):
            if greater(z[t][i],ZERO) and greater(G**2*r/arb(T).sqrt(),abs(x[t][i])):
                if greater(r/G,sum(abs(x[k][i]) for k in range(t,t+J))/J):
                    timed[i] += z[t][i]*v[i]
    V = sum(timed,ZERO)

    flat = ZERO
    for y in K([arb(1)]+[ZERO]*(n-1)):
        flat = flat.max(rootn*abs(y))
    t0 = 1/(T*G**2)
    t1 = t0.max(2*flat*dot(A[b],A[b])/(eta*(b-a)))
    middle, deep = [], []
    for y in A[b]:
        high = greater(y,t1)
        middle.append(y if not high and greater(y,t0) else ZERO)
        deep.append(y if high else ZERO)
    excess = [(y-u).max(ZERO) for y,u in zip(A[a],middle)]
    s = water_level(excess,eta*(b-a)/(4*flat))
    B = [(y-s).max(ZERO) for y in excess]
    gain = [(u-y).max(ZERO) for u,y in zip(middle,A[a])]
    loss = [y.min(s) for y in excess]
    F = [u-y for u,y in zip(gain,loss)]
    # Zero belongs to no retained band; take zero slope there.
    slope = [(y/(u-w) if greater(abs(y),ZERO) else ZERO)
             for y,u,w in zip(F,middle,A[a])]
    debit = dot([theta+y-z0 for y,z0 in zip(K(deep),K(B))],v)
    if "values" in row:
        assert len(sites) == row["hinge_sites"]
        for value, key in [(H,"H"),(V,"V"),(s,"s"),(debit,"net_threshold")]:
            assert value.overlaps(arb(row["values"][key]))

    def mean_positive(start, stop):
        return [u+y for u,y in zip(col_mean(C[start:stop]),col_mean(c[start:stop]))]

    whole = mean_positive(a+1,b)
    alpha = arb(1).min(arb(T).sqrt().sqrt()/(1+norm(whole)))
    U = [y+z0+alpha*w for y,z0,w in zip(mean_positive(0,a),mean_positive(b-a,b),whole)]

    # Verify the opposite projection by independently telescoping both orbits.
    def minus(f):
        mean = sum(f)/n
        return [(u-mean-y)/2 for u,y in zip(f,K(f))]

    change = [ZERO]*n
    for start, stop, weight in [(0,a,1),(b-a,b,1),(a+1,b,alpha)]:
        for states in (x,z):
            change = [u+weight*(y-w)/(stop-start)
                      for u,y,w in zip(change,states[stop],states[start])]
    for u,y in zip(minus(U),minus(change)):
        close(u,-y)

    # Check the cold occupation formula through its two endpoint corrections.
    cold_total = [y*(b-a-1) for y in col_mean(C[a+1:b])]
    projected = minus(cold_total)
    shallow = [y-u-e for y,u,e in zip(A[b],middle,deep)]
    latent = [y-u-e for y,u,e in zip(projected,shallow,deep)]
    proxy_gain = [y.max(ZERO) for y in latent]
    proxy_loss = [(-y).max(ZERO).min(s) for y in latent]
    def speed(t):
        return [(u-y)/2 for u,y in zip(K([u+w for u,w in zip(A[t],C[t])]),x[t])]
    da, db = speed(a), speed(b)
    diff = [u-y for u,y in zip(db,da)]
    kdiff = K(diff)
    mean_diff = sum(diff)/n
    endpoint = [(u-mean_diff+w)/2-z0 for u,w,z0 in zip(diff,kdiff,minus(db))]
    mean_height = sum(u-y for u,y in zip(A[b],A[a]))/n
    for i in range(n):
        close(A[b][i]-A[a][i],projected[i]+endpoint[i]+mean_height)

    blocks = {}
    for i in sites:
        k = 0
        while greater(-x[b][i],(2**(k+1))*theta) or -x[b][i] == (2**(k+1))*theta:
            k += 1
        assert 2**k*theta <= -x[b][i] < 2**(k+1)*theta
        blocks.setdefault(k,[]).append(i)
    experiments = []
    for M, L, label in [(1,arb(1),"unit"),(2,G**3,"log_cubed")]:
        q = max(1,int((a*L**(-arb(2)/3)).floor().unique_fmpz()))
        avg = col_mean(A[a-q:a])
        removed = [greater(a*u,L*abs(y)) for u,y in zip(U,F)]
        removed_gain = [g if flag else ZERO for g,flag in zip(gain,removed)]
        removed_loss = [f if flag else ZERO for f,flag in zip(loss,removed)]
        assert dot(removed_gain,removed_gain) <= a*dot(A[b],U)/L
        assert dot(removed_loss,removed_loss) <= (
            4*sum((u-y)**2 for u,y in zip(A[a],avg))+2*a*dot(avg,U)/L)
        signed = [ZERO]*4  # kept gain, kept excess, removed gain, removed excess
        high = tiny = full = transported = ZERO
        bound = ZERO
        dual = [ZERO]*n
        deep_threshold = ZERO
        h0 = arb(1)/(M**3*T)
        for power, inds in blocks.items():
            h = h0.max(M**2/(T*arb(T).sqrt()*(2**power*theta)**2))
            weights = [ZERO]*n
            for i in inds:
                weights[i] = v[i]
            field = K(weights)
            kept = []
            error_on_mask = []
            unused_deep = deep.copy()
            for i,y in enumerate(F):
                if not greater(abs(y),h0):
                    tiny -= y*field[i]
                    kept.append(ZERO)
                elif greater(abs(y),h):
                    high -= y*field[i]
                    kept.append(ZERO)
                else:
                    pos = 2 if removed[i] else 0
                    signed[pos] -= gain[i]*field[i]
                    signed[pos+1] += loss[i]*field[i]
                    if not removed[i]:
                        transported -= (proxy_gain[i]-proxy_loss[i])*field[i]
                        dual[i] += slope[i]*field[i]
                        unused_deep[i] = (1-slope[i])*deep[i]
                        error_on_mask.append(endpoint[i]+mean_height)
                    kept.append(y)
            full -= dot(K(kept),weights)
            bound += norm(error_on_mask)*norm(weights)
            threshold_field = [theta+y-u for y,u in zip(K(unused_deep),K(B))]
            assert all(y > theta/4 for y in threshold_field)
            deep_threshold += dot(threshold_field,weights)
        close(full,sum(signed))
        close(-dot(K(F),v),full+tiny+high)
        assert abs(transported-signed[0]-signed[1]) <= bound
        dual_minus = minus(dual)
        adverse = [(-f).max(ZERO)*o for f,o in zip(dual_minus,omega)]
        favorable = dot([f.max(ZERO) for f in dual_minus],omega)
        used = sum((u.min(w) for u,w in zip(adverse,timed)),ZERO)
        close(deep_threshold,debit-dot(deep,dual))
        if p == 2069 and M == 2:
            assert sum(w > 0 for w in timed) == 2
            assert all(u > w for u,w in zip(adverse,timed) if w > 0)
        warm_score = (sum((u-w).max(ZERO) for u,w in zip(adverse,timed))-favorable
                      -(V-used)+dot([u+w for u,w in zip(shallow,deep)],dual)-debit)
        close(warm_score,-dot(omega,dual_minus)-V
              +dot([u+w for u,w in zip(shallow,deep)],dual)-debit)
        cross = [(z[b][i]-x[b][i])-(z[a+1][i]-x[a+1][i]) for i in range(n)]
        correction = dot(cross,dual_minus)+dot([u+mean_height for u in endpoint],dual)
        close(signed[0]+signed[1]-debit-V,warm_score-correction)
        if p == 13 and M == 1:
            assert abs(high) > arb("0.01")
        experiments.append(dict(M=M,L=label,kept_gain=dec(signed[0]),kept_excess=dec(signed[1]),
                                removed_gain=dec(signed[2]),removed_excess=dec(signed[3]),
                                large_change=dec(high),D=dec(full-debit-V),
                                D_occ=dec(signed[0]+signed[1]-debit-V),
                                D_transport=dec(transported-debit-V),warm_score=dec(warm_score),
                                warm_debit_used=dec(used),deep_threshold=dec(deep_threshold)))
    return dict(p=p,eta=row["eta"],T=T,hinge_sites=len(sites),V=dec(V),theta_net=dec(debit),
                alpha=dec(alpha),experiments=experiments)


if __name__ == "__main__":
    bind_inputs()
    research = ROOT / "research"
    previous = run_path(str(research / "paley-275-signed-middle-height-pairing-check.py"))
    dot, close, greater, water_level = (previous[k] for k in ("dot","close","greater","water_level"))
    generator = run_path(str(research / "paley-274-signed-real-mark-warm-ledger-check.py"))["generator"]
    for line in (research / "paley-275-signed-middle-height-pairing-interval.jsonl").read_text().splitlines():
        print(json.dumps(check(json.loads(line)),sort_keys=True),flush=True)
    print(json.dumps(check(dict(p=13,T=2,eta="3/1000")),sort_keys=True))
