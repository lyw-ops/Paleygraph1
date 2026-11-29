"""Outward checks of the R272 four-block decomposition on the frozen R271 orbits."""
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import re
from runpy import run_path

from flint import arb, arb_mat

ROOT = Path(__file__).resolve().parents[1]
STEM = "signed-annulus-defect-pairing"
mission = ""
for suffix, digest in [
    (".md", "8d4369f086a02f69b4ab28e866a5b0bf7b7ad2527d0c71c9cfee42e338886ac9"),
    (".brief.md", "348b09d2e085a4577d42f86c04538aadf8f21ddbcfea8a53083795259d91b8bf"),
]:
    raw = (ROOT / "coordination/missions/round-272" / (STEM + suffix)).read_bytes()
    assert sha256(raw).hexdigest() == digest
    mission += raw.decode() + "\n"
refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission, re.M)
refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
assert len(dict(refs)) == len(refs) == 17
for filename, digest in refs:
    assert sha256((ROOT / filename).read_bytes()).hexdigest() == digest, filename

prior = run_path(str(ROOT / "research/paley-271-schur-terminal-activation-check.py"))
finite = prior["finite"]
col, dot, equal, eye, diag = (prior[name] for name in ("col", "dot", "equal", "eye", "diag"))
cols = prior["helpers"]["cols"]
saved = {r["p"]: r for r in map(json.loads, (ROOT / "research/paley-271-schur-terminal-activation-prime.jsonl").read_text().splitlines())}


def frobenius_upper(A):
    return sum(abs(z).upper()**2 for z in A.entries()).sqrt().upper()


def enclosed_inverse(X, identity):
    # A point preconditioner avoids interval dependency growth in dense LU.
    B = X.mid().inv().mid()
    defect = frobenius_upper(identity-B*X)
    assert defect < arb("0.5")
    radius = (defect*frobenius_upper(B)/(1-defect)).upper()
    for i in range(X.nrows()):
        for k in range(X.ncols()):
            B[i,k] += arb(0,radius)
    return B


def upper(S, sigma, identity):
    # Newton sign on a symmetric matrix, with a posteriori interval enlargement.
    X = S - sigma**2 * identity
    for step in range(40):
        X = (X + enclosed_inverse(X,identity)) / 2
        error = frobenius_upper(X**2-identity)
        if error < arb("1e-150"):
            break
    assert error < arb("1e-150")
    high = (identity + X) / 2
    for i in range(X.nrows()):
        for k in range(X.ncols()):
            high[i,k] += arb(0, error)
    return high


def check_blocks(K, P, M, j, xb, states, delta, v, theta, scale, occ, T, a, b, rho, G, p):
    ref = saved[p]
    geom = ref["annulus_cut"]
    dim, m = len(scale), b - a - 1
    identity = eye(dim)
    e = col([1] + [0] * (dim - 1))
    ec, h = P*e, P*M*j
    S = P*M*P
    C = K*S
    Ct = C.transpose()
    D = (P - C)**2
    Dt = D.transpose()
    Si, So = D*Dt, Dt*D
    epsilon = (1 - M[0,0]**2).sqrt()
    H = cols(epsilon*ec, h)
    second = (2*P - Ct)*H
    L = cols(*(col([A[i,k] for i in range(dim)]) for A in (H,second) for k in range(2)))
    loss = L*L.transpose()
    comm = Dt*D - D*Dt
    equal(P-Ct*C, H*H.transpose())
    equal(comm, K*loss*K-loss)
    equal(Si**2-D**2*Dt**2, D*comm*Dt)
    cols_i = cols(*(col([A[i,k] for i in range(dim)]) for A in (D*K*L,D*L) for k in range(4)))
    signed = diag([1]*4+[-1]*4)
    equal(Si**2-D**2*Dt**2, cols_i*signed*cols_i.transpose())
    sigma = G.sqrt()/arb(T)**(arb(3)/4)
    high = upper(Si,sigma,identity)
    count = sum(high[i,i] for i in range(dim)).unique_fmpz()
    assert count is not None
    Zi = ((Si+identity-high)**2).solve(high)
    gen = Zi*cols_i
    gt = gen.transpose()
    hi = gen*(gt*gen).solve(gt)
    equal(hi*hi, hi)
    equal(hi*gen, gen)
    li, lo, ho = P-high, K*(P-high)*K, K*hi*K
    equal(hi*li, arb_mat(dim,dim))
    equal(So, K*Si*K)
    Lp = (K-S)*(K+j*j.transpose())*(K-S)
    def smooth(t):
        return (Lp**2+t**2*identity).solve(t**2*identity)
    mid = smooth(G/arb(T).sqrt())
    u = states[3*T+1]-states[3*T]
    wp = (identity-smooth(rho))*P*v
    donor, receiver = K*mid*K*u, mid*wp
    central = arb_mat(dim,dim)
    J = []
    for i in range(T+1):
        dist = abs(arb(i)-arb(T)/2)
        edge = (T*arb(T).log()).sqrt()
        assert dist < edge or dist > edge
        if dist < edge:
            central += arb(comb(T,i))/2**T * C**i
            J.append(i)
    symmetric = central*K
    equal(symmetric,symmetric.transpose())
    def charge(x,y):
        return -m*dot(central*x,y)
    vals = {"LL":charge(li*donor,lo*receiver), "LH":charge(li*donor,ho*receiver),
            "HL":charge(hi*donor,lo*receiver), "HH":charge(hi*donor,ho*receiver)}
    total = sum(vals.values())
    mixed = vals["LH"] + vals["HL"]
    ann = charge(donor,receiver)
    equal(total,charge((li+hi)*donor,(lo+ho)*receiver))
    equal(mixed,-m*(dot(symmetric*K*li*donor,ho*receiver)+dot(symmetric*lo*receiver,K*hi*donor)))
    vals.update(reduced=total, without_HH=total-vals["HH"], central_uncut=ann)
    assert ann.overlaps(arb(ref["intervals"]["annulus"]))
    if geom:
        assert int(count) == geom["upper_dimension"]
        for field, key in [("LL","low_only"),("reduced","narrowed_annulus")]:
            assert vals[field].overlaps(arb(geom["intervals"][key]))
    # Search a deterministic list of exact vectors for both signs of the
    # Rayleigh quotient on the conjugated exceptional space.
    output_columns = K*gen
    restricted = output_columns.transpose()*symmetric*output_columns
    candidates = [[int(i == k) for i in range(8)] for k in range(8)]
    for i in range(8):
        for k in range(i+1,8):
            for sign in (-1,1):
                coeff = [0]*8
                coeff[i], coeff[k] = 1, sign
                candidates.append(coeff)
    witnesses = []
    for sign in (-1,1):
        for coeff in candidates:
            c = col(coeff)
            value = dot(c,restricted*c)
            if sign*value > 0:
                z = output_columns*c
                rayleigh = value/dot(z,z)
                assert sign*rayleigh > 0 and rayleigh.rad() < arb("1e-40")
                witnesses.append({"coefficients":coeff,"rayleigh":rayleigh.str(15)})
                break
        else:
            raise AssertionError(f"missing sign witness at {p}")
    propagated = ((identity+C)/2)**T*u
    w_high = K*high*K*wp
    displacement = xb-states[a+1]
    Y = -m*dot(delta-propagated,wp)
    high_activity = -m*dot(delta-propagated,w_high)
    high_debit = dot(displacement-m*delta,w_high)
    signed_displacement = -dot(displacement,w_high)
    high_pair = vals["LH"] + vals["HH"]
    remainder = high_pair + m*dot(propagated,w_high)
    equal(high_pair+high_activity-high_debit,signed_displacement+remainder)
    # True marked source of the terminal state. Check the joint cancellation
    # with the corresponding part of the actual prefix, at two output radii.
    equal((P-C)*xb, 2*epsilon*K*ec-2*delta)
    for label, radius, out_upper in [
        ("sigma", sigma, K*high*K),
        ("log_over_T", G/T, K*upper(Si,G/T,identity)*K),
    ]:
        assert label == "sigma" or radius < sigma
        t_hi = out_upper*wp
        out = (lo+ho)*out_upper*receiver
        ann_hi = charge((li+hi)*donor,out)
        ys_hi = -m*dot(delta-propagated,t_hi)
        ev_hi = dot(displacement-m*delta,t_hi)
        prefix_hi = dot(states[a+1],t_hi)
        tail_height = prior["norm"](out_upper*xb)
        assert tail_height < 13/radius.sqrt().sqrt()+9*prior["norm"](delta)/radius.sqrt()
        paired = ann_hi+ys_hi-ev_hi-prefix_hi
        cut_error = ann_hi + m*dot(propagated,t_hi)
        equal(paired,cut_error-dot(xb,t_hi))
        vals.update({label+"_terminal_high_norm":tail_height,
                     label+"_signed_terminal_high":-dot(xb,t_hi),
                     label+"_joint_including_prefix":paired,
                     label+"_outer_and_cut_error":cut_error})
    vals.update(high_output_activity=high_activity,high_output_Ev=high_debit,
                signed_displacement=signed_displacement,high_output_remainder=remainder)
    if T >= 4:
        tau = G/arb(T).sqrt()
        error_factor = 16/(T*tau) + 2*(32/(T*sigma))**2 + arb(6)/T**2
        assert abs(remainder) < m*prior["norm"](u)*prior["norm"](w_high)*error_factor
    Z = dot(theta*col(scale)+occ+states[a+1]+col(map(abs,states[a].entries())),v)
    Ev = dot(xb-states[a+1]-m*delta,v)
    for key,value in [("Y_s",Y),("Z",Z),("E_v",Ev)]:
        assert value.overlaps(arb(ref["intervals"][key]))
    if geom and "narrowed_schur_joint" in geom["intervals"]:
        score_kind = "frozen_schur"
        baseline = arb(geom["intervals"]["narrowed_schur_joint"])
    else:
        score_kind = "physical_mean"
        baseline = arb(ref["intervals"]["physical_joint"])+total-ann
    vals[score_kind+"_joint_without_HH"] = baseline-vals["HH"]
    for label in ("sigma","log_over_T"):
        vals[score_kind+"_joint_remaining_"+label] = baseline-vals[label+"_joint_including_prefix"]
    for key,val in vals.items():
        assert val.rad() < arb("1e-14" if key.startswith(score_kind+"_joint_") else "1e-40")
    data = dict(p=p,T=T,generator=ref["generator"],eta=ref["eta"],bits=ref["precision_bits"],
                central_indices=J,upper_even_centered_dimension=int(count),rank_per_end=8,
                intervals={key:val.str(15) for key,val in vals.items()},high_witnesses=witnesses)
    return ann,Y,Z,Ev,data


if __name__ == "__main__":
    # Reuse the exact frozen finite orbit entry point. Only the in-memory
    # annular measurement callback changes, and the wrapper exits with this process.
    finite.__globals__["annulus"] = check_blocks
    for p, top, bottom in [(53,119,1000),(97,1,200),(181,119,1000),(389,1,200)]:
        row = finite(p,top,bottom)
        assert row["hinge_even"] == saved[p]["hinge_even"]
        assert row["historical_positive_even"] == saved[p]["historical_positive_even"]
        assert all(arb(z).overlaps(arb(saved[p]["intervals"][k])) for k,z in row["intervals"].items())
        print(json.dumps(row["annulus_cut"],sort_keys=True),flush=True)
