"""R273 exact-input outward replay. Run from the repository root with -B."""
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import re
from runpy import run_path

from flint import arb, arb_mat

ROOT = Path(__file__).resolve().parents[1]
stem = "augmented-negative-receiver"
mission = ""
for suffix, digest in [
    (".md", "8469872f0a12b38c7add9da1d4c9c5ba72809280dae9f33ccc3984d4b0e0fb53"),
    (".brief.md", "f04ed32879b9ccdfdf9269ae91fbfe256a9b8d98e826d9b40839d86170a83088"),
]:
    data = (ROOT / "coordination/missions/round-273" / (stem + suffix)).read_bytes()
    assert sha256(data).hexdigest() == digest
    mission += data.decode() + "\n"
refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission, re.M)
refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
assert len(dict(refs)) == len(refs) == 18
for name, digest in refs:
    assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
# Bind the inherited callback and controls before executing them.
for name, digest in json.loads((ROOT / "research/round-271-acceptance.json").read_bytes())["proof_and_code_sha256"].items():
    assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
r272 = run_path(str(ROOT / "research/paley-272-signed-annulus-defect-pairing-check.py"))
prior = r272["prior"]
finite, eye, col, diag, dot, rows, norm = [prior[k] for k in ("finite", "eye", "col", "diag", "dot", "rows", "norm")]
cols, upper = r272["cols"], r272["upper"]
frozen = {row["p"]: row for row in map(json.loads, (ROOT / "research/paley-272-signed-annulus-defect-pairing-prime.jsonl").read_text().splitlines())}
tol = arb("1e-40")


def same(x, y):
    diff = x - y
    entries = diff.entries() if isinstance(diff, arb_mat) else [diff]
    assert all(z.contains(0) and abs(z) < tol for z in entries)


def audit(K, P, M, j, xb, states, delta, v, theta, scale, occ, T, a, b, rho, G, p):
    dim, m = len(scale), b-a-1
    Id = eye(dim)
    e = col([1] + [0]*(dim-1))
    N = [i for i in range(1,dim) if xb[i,0] < 0]
    mask = diag([int(i in N) for i in range(dim)])
    aug = N + [0]
    ec, h = P*e, P*M*j
    Qc, Qn = (P+K)/2, (P-K)/2
    C = K*P*M*P
    R = P-C
    D = R**2
    Si, So = D*D.transpose(), D.transpose()*D
    low = P-upper(So, G/T, Id)
    w = P*v
    root = low*ec
    root_projection = root*(dot(root,w)/dot(root,root))
    facts = dict(low=norm(low*w), root_projection=norm(root_projection))
    for label, y in [("ordinary",low*w-root_projection), ("augmented",low*w)]:
        mark = (1-M[0,0])*y[0,0]/2
        if label == "ordinary":
            same(mark,arb(0))
            mark = arb(0)
        else:
            facts["witness_mark"] = mark
        const = dot(h,y)
        witness = mask*(Qn*y-const*j/2)+mark*e
        same(dot(v,y),dot(y,y))
        same(Qc*witness,Qc*(Id-mask)*K*R*y/2)
        same(dot(v,witness),dot(y,y)-dot(v,K*R*y)/2)
    qmask = rows(Qc,N)
    Cn = rows(qmask.transpose(),N)
    Ca = rows(rows(Qc,aug).transpose(),aug)
    q = qmask*e
    I_N, I_aug = eye(len(N)), eye(len(aug))
    vn, va = rows(v,N), rows(v,aug)
    f = col([(4+xb[0,0]**2).sqrt(), *map(abs, xb.entries()[1:])])
    neg = (f-xb)/2
    na, nn = rows(neg,aug), rows(neg,N)
    same(Qc*neg,Qc*delta)
    debit = dot(theta*col(scale)+occ+col(map(abs,states[a].entries())),v)
    height = dot(na,va)
    facts["hinge"] = height-debit
    for k in (1,4,16):
        filtered = (I_aug-Ca)**k*va
        facts[f"moment_{k}"] = dot(va,filtered)
        assert abs(height-dot(na,filtered)) < arb(k).sqrt()*norm(delta)
    for tag,lam in [("one", arb(1)/T), ("log2", G**2/T)]:
        sol = (Cn+lam*I_N).solve(vn)
        qsol = (Cn+lam*I_N).solve(q)
        pivot = lam+Qc[0,0]-dot(q,qsol)
        raw = dot(q,sol)
        coeff = (lam/pivot).sqrt()*raw
        augsol = (Ca+lam*I_aug).solve(va)
        dual = qmask.transpose()*qmask+lam*Id
        root_column = Qc*e
        same(pivot,lam*(1+dot(root_column,dual.solve(root_column))))
        assert neg[0,0]**2*pivot < lam*dot(na,na)+dot(delta,delta)
        same(augsol[len(N),0],-raw/pivot)
        same(rows(augsol,list(range(len(N)))),sol+qsol*raw/pivot)
        same(lam*dot(va,augsol),lam*dot(vn,sol)+coeff**2)
        signed = lam*dot(nn,sol)-neg[0,0]*raw
        same(height-signed,dot(Qc*delta,qmask.transpose()*sol))
        same(lam*raw,dot(q,vn)-dot(q,Cn*sol))
        assert abs(height-signed) < norm(delta)*dot(vn,sol).sqrt()
        smooth = lam*dot(na,augsol)
        assert abs(smooth-height) < norm(delta)/(2*lam.sqrt())
        assert abs(signed-height) < norm(delta)/(2*lam.sqrt())
        hard = I_aug-upper(Ca,lam.sqrt(),I_aug)
        assert abs(dot(na,hard*va)-height) < norm(delta)/lam.sqrt()
        facts.update({tag+"_"+k:z for k,z in dict(pivot=pivot,raw=raw,normalized=coeff,
                  ordinary=lam*dot(vn,sol),augmented=lam*dot(va,augsol),
                  hard_mass=dot(va,hard*va),smooth_hinge=smooth-debit,
                  signed_bulk_hinge=signed-debit).items()})

    sigma = G.sqrt()/arb(T)**(arb(3)/4)
    high = upper(So,sigma,Id)
    high_i = K*high*K
    F = Si**2-D**2*D.transpose()**2
    # The actual filtered commutator range, using its eight signed source columns.
    eps = (1-M[0,0]**2).sqrt()
    V = cols(eps*ec,h)
    adjcol = (2*P-C.transpose())*V
    L = cols(*(col([B[i,k] for i in range(dim)]) for B in (V,adjcol) for k in range(2)))
    gens = cols(*(col([B[i,k] for i in range(dim)]) for B in (D*K*L,D*L) for k in range(4)))
    same(F,gens*diag([1]*4+[-1]*4)*gens.transpose())
    filt = ((Si+Id-high_i)**2).solve(high_i*gens)
    hi = filt*(filt.transpose()*filt).solve(filt.transpose())
    mid = (So+(G**2/T)*Id).solve((G**2/T)*Id)
    wp = (Id-(So+rho**2*Id).solve(rho**2*Id))*w
    ui = K*mid*K*(states[3*T+1]-states[3*T])
    vo = mid*wp
    x = K*hi*ui
    A = (Id+C)/2
    # The frozen central windows on these inputs include every k.
    assert frozen[p]["central_indices"] == list(range(T+1))
    B = A**T
    hh = -m*dot(B*K*x,K*hi*K*vo)
    facts["HH"] = hh
    assert hh.overlaps(arb(frozen[p]["intervals"]["HH"]))
    yh = K*hi*K*vo
    blocksum = -m*dot(B*((P-high_i)+hi)*ui, ((P-high)+K*hi*K)*vo)
    for in_name, source in [("L",(P-high_i)*ui),("H",hi*ui)]:
        for out_name, target in [("L",(P-high)*vo),("H",yh)]:
            block = -m*dot(B*source,target)
            assert block.overlaps(arb(frozen[p]["intervals"][in_name+out_name]))
    assert blocksum.overlaps(arb(frozen[p]["intervals"]["reduced"]))
    half = T//2
    half_bound = m*norm(A**half*K*x)*norm(A.transpose()**(T-half)*yh)
    assert abs(hh) < half_bound+2*m*norm(x)*norm(yh)/T**2
    poly = sum((arb(comb(T,k))/2**T*C**(k-2) for k in range(2,T+1)),arb_mat(dim,dim))
    Bh = C**2*poly*K
    E = P-C.transpose()*C
    U = D*poly*(R*K*E-C*K*E*R)
    same(So*Bh-Bh*So,U-U.transpose())
    for tag,r in [("one",arb(1)/T),("log",G/T)]:
        y = (P-upper(So,r,Id))*vo
        invhigh = (So+Id-high).solve(high)
        sx, sy = x, y
        paid = kept = arb(0)
        for _ in range(14):
            sx = invhigh*sx
            paid -= m*dot(U.transpose()*sx,sy)
            kept += m*dot(U*sx,sy)
            sy = So*sy
        rest = -m*dot(Bh*sx,sy)
        same(paid+kept+rest,-m*dot(Bh*x,y))
        assert abs(rest) < m*norm(x)*norm(y)*(r/sigma)**28
        if tag == "one":
            assert abs(rest) < arb("8e-21")
        facts.update({tag+"_series_"+k:z for k,z in dict(paid=paid,kept=kept,rest=rest,
                         central_change=-m*dot((B*K-Bh)*x,y)).items()})
    # One iteration at the narrower donor boundary, including the upper strip
    # of the original low donor. The inverse uses the full strict upper band.
    narrow = arb(T)**(-arb(3)/4)*G**(arb(1)/3)
    above = upper(So,narrow,Id)
    below_i = K*(P-above)*K
    mid_donor = (P-high_i-below_i)*ui
    combined = K*(mid_donor+hi*ui)
    back = (So+Id-above).solve(above*combined)
    y = low*vo
    paid = -m*dot(U.transpose()*back,y)
    kept = m*dot(U*back,y)
    tail = -m*dot(Bh*back,So*y)
    change = -m*dot((B*K-Bh)*combined,y)
    genuine = -m*dot(B*K*combined,y)
    same(genuine,change+paid+kept+tail)
    facts.update(narrow_strip_norm_squared=dot(mid_donor,mid_donor), narrow_kept=kept, narrow_paid=paid,
                 narrow_tail=tail, narrow_central_change=change, narrow_genuine=genuine)
    # Retain the entry point's original annulus and ledger for its own downstream checks.
    ann, activity, Z, Ev, _ = prior["annulus"](K,P,M,j,xb,states,delta,v,theta,scale,occ,T,a,b,rho,G,p)
    for name, value in facts.items():
        assert value.rad() < tol, (p, name, value)
    # Insert the actual ledger complements. The mean in the two Schur rows
    # uses the frozen rounded R271 score, so allow the inherited decimal radius.
    ref = r272["saved"][p]
    if p == 97:
        kind = "physical_mean"
        mean = arb(ref["intervals"]["physical_joint"])-ann-activity+Z+Ev
    else:
        kind = "frozen_schur"
        mean = arb(ref["annulus_cut"]["intervals"]["narrowed_schur_joint"])-blocksum-activity+Z+Ev
    t_high = (P-low)*wp
    yr = -m*dot(delta-B*(states[3*T+1]-states[3*T]),t_high)
    er = dot(xb-states[a+1]-m*delta,t_high)
    ledger = mean+activity-yr-Z-Ev+er+dot(states[a+1],t_high)
    deep = -m*dot(B*below_i*ui,y)
    original = ledger+deep+genuine
    reduced = ledger+deep+kept
    assert original.overlaps(arb(frozen[p]["intervals"][kind+"_joint_remaining_log_over_T"]))
    assert (original-reduced-change-paid-tail).contains(0)
    assert max(original.rad(),reduced.rad()) < arb("1e-14")
    facts[kind+"_original"] = original
    facts[kind+"_one_boundary"] = reduced
    return ann,activity,Z,Ev,{k:z.str(16) for k,z in facts.items()}


if __name__ == "__main__":
    # run_path returns a namespace copy. Keep an independent original callback.
    finite.__globals__["annulus"] = audit
    for p, num, den in [(53,119,1000),(97,1,200),(181,119,1000)]:
        row = finite(p,num,den)
        assert row["hinge_even"] == r272["saved"][p]["hinge_even"]
        assert row["historical_positive_even"] == r272["saved"][p]["historical_positive_even"]
        assert all(arb(z).overlaps(arb(r272["saved"][p]["intervals"][k])) for k,z in row["intervals"].items())
        print(json.dumps({k:row[k] for k in ("p","T","generator","eta","precision_bits","hinge_even",
              "historical_positive_even")} | {"intervals":row["annulus_cut"]},sort_keys=True),flush=True)
