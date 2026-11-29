"""Outward checks on the frozen R277 physical orbits and the R278 signed rows."""
import json
import re
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
ZERO = arb(0)
ONE = arb(1)


def bind():
    base = ROOT / "coordination/missions/round-278"
    texts = []
    for name, digest in [
        ("signed-endpoint-shallow-hinge.md", "b28032a89ebe4f058a93d8608462cb96dbc17cce73bf82a390eccc9c985ac8df"),
        ("signed-endpoint-shallow-hinge.brief.md", "e84c9538c937874ca1fe2cd6ff56320ebb6db8e8d6df00cbcb8d3450b9b47487"),
    ]:
        data = (base / name).read_bytes()
        assert sha256(data).hexdigest() == digest
        texts.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", "\n".join(texts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", texts[0]).groups())
    assert len(refs) == len(dict(refs)) == 17
    for name, digest in refs:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    # These routines are also dependencies of the bound R277 interval checker.
    run_path(str(RESEARCH / "paley-277-signed-warm-transport-check.py"))["bind_mission"]()


def control(row, orbit, col_mean, generator, water_level, gt, dot, close, dec, *, split_hinge=False):
    p, T = row["p"], row["T"]
    n, a, b = (p-1)//2, isqrt(T), 4*T
    assert (T-1)**3 < n <= T**3 and p % 4 == 1
    assert all(p % i for i in range(2, isqrt(p)+1))
    gen = generator(p)
    assert len({pow(gen, i, p) for i in range(p-1)}) == p-1
    symbol = [pow(1-pow(gen, 2*i, p), n, p) for i in range(n)]
    symbol = [-1 if s == p-1 else s for s in symbol]
    G = arb(T+2).log()
    ell = (2+G).log()
    num, den = map(int, row["eta"].split("/"))
    theta = arb(num)*(b-a)/(den*arb(n).sqrt())

    def K(f):
        out = acb.dft([s*x for s, x in zip(symbol, acb.dft(f), strict=True)], inverse=True)
        assert all(t.imag.contains(0) for t in out)
        return [t.real for t in out]

    def minus(f):
        mean = sum(f, ZERO)/n
        return [(x-mean-z)/2 for x, z in zip(f, K(f))]

    def norm(f):
        return dot(f, f).sqrt()

    x, cold, neg = orbit(K, n, T, b, False)
    z, warm, _ = orbit(K, n, T, b, True)
    omega = [t*(b-a-1) for t in col_mean(warm[a+1:b])]
    gap = [(-x[b][i]-abs(x[a][i])-omega[i]-theta).max(ZERO) if i else ZERO for i in range(n)]
    S = [i for i in range(n) if gt(gap[i], ZERO)]
    support = set(S)
    H = norm(gap)
    v = [t/H for t in gap] if S else [ZERO]*n
    beta = [ZERO]*n
    J = max(1, int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    lag = int((arb(T).sqrt()/G).floor().unique_fmpz())
    for i in S:
        r = -x[b][i]
        assert all(x[t][i] < 0 for t in range(a+1, b))
        for t in range(a+1, b-lag):
            if gt(G**2*r/arb(T).sqrt(), abs(x[t][i])) and gt(
                    r/G, sum(abs(x[t+s][i]) for s in range(J))/J):
                beta[i] += z[t][i].max(ZERO)
    V = dot(v, beta)
    ker = K([ONE]+[ZERO]*(n-1))
    flat = ZERO
    for t in ker:
        flat = flat.max(abs(t)*arb(n).sqrt())
    t0 = 1/(T*G**2)
    t1 = t0.max(2*flat*dot(neg[b], neg[b])/(theta*arb(n).sqrt()))
    u0 = [t if not gt(t, t0) else ZERO for t in neg[b]]
    u2 = [t if gt(t, t1) else ZERO for t in neg[b]]
    diff = [t-s-d-e for t, s, d, e in zip(neg[b], u0, u2, neg[a])]
    excess = [(-t).max(ZERO) for t in diff]
    level = water_level(excess, theta*arb(n).sqrt()/(4*flat))
    B = [(t-level).max(ZERO) for t in excess]
    F = [t+w for t, w in zip(diff, B)]

    def means(start, end):
        return [t+w for t, w in zip(col_mean(cold[start:end]), col_mean(warm[start:end]))]

    whole = means(a+1, b)
    alpha = ONE.min(arb(T).sqrt().sqrt()/(1+norm(whole)))
    W = [a*(u+t+alpha*w) for u, t, w in zip(means(0, a), means(b-a, b), whole)]
    U = [t-s for t, s in zip(neg[b], neg[a])]
    h, upper = 1/(T*ell**6), ell**2/arb(T).sqrt().sqrt()
    if split_hinge:
        # Supplementary finite cutoff only. Put a positive timed payment in the
        # deep part while preserving a shallow receiver on this frozen input.
        bottom, timed_top = -x[b][S[0]], ZERO
        for i in S:
            bottom = bottom.min(-x[b][i])
            if gt(beta[i], ZERO):
                timed_top = timed_top.max(-x[b][i])
        assert timed_top > bottom
        upper = (bottom+timed_top)/2
        h = h.min(upper/2)
    deep_sites = [i for i in S if gt(-x[b][i], upper)]
    deep_payment = sum((v[i]*beta[i] for i in deep_sites), ZERO)
    if split_hinge:
        assert 0 < len(deep_sites) < len(S) and deep_payment > 0
    field, height = [], []
    for i in range(n):
        if i in support:
            keep = not gt(-x[b][i], upper)
            field.append(gap[i]+theta+beta[i] if keep else ZERO)
            height.append(-x[b][i] if keep else ZERO)
        else:
            keep = gt(abs(U[i]), h) and not gt(abs(U[i]), upper)
            field.append(U[i] if keep else ZERO)
            height.append(abs(U[i]) if keep else ZERO)
    blocks = {}
    for i in S:
        power = 0
        while -x[b][i] >= 2**(power+1)*theta:
            power += 1
        assert 2**power*theta <= -x[b][i] < 2**(power+1)*theta
        blocks.setdefault(power, []).append(i)
    results = []
    for M in (2, 1):
        h0 = ONE/(M**3*T)
        cap = ONE-ONE/(2*arb(M).sqrt())
        L = [f/t if gt(abs(f), h0) and not gt(w, G**3*abs(f)) else ZERO
             for f, t, w in zip(F, diff, W)]
        y, removed = [ZERO]*n, [ZERO]*n
        threshold = c = residual = mismatch = tail = gross = paid = favorable = rho_total = ZERO
        sign_imbalance = cap_cost = cap_error = ZERO
        fully_paid = cut_edges = 0
        KB = K(B)
        for power, sites in sorted(blocks.items()):
            R = 2**power*theta
            hR = h0.max(M**2/(T*arb(T).sqrt()*R**2))
            mask = [l if not gt(abs(f), hR) else ZERO for l, f in zip(L, F)]
            w = [ZERO]*n
            for i in sites:
                w[i] = v[i]
            kw = K(w)
            y = [t+s*bv for t, s, bv in zip(y, mask, kw)]
            removed = [t+(l-s)*bv for t, l, s, bv in zip(removed, L, mask, kw)]
            deep = K([(1-s)*t for s, t in zip(mask, u2)])
            for i in sites:
                charge = theta-KB[i]+deep[i]
                assert charge > 0
                threshold += v[i]*charge
                A = N = retained_a = retained_n = ZERO
                for j, (d, height_j, mult) in enumerate(zip(field, height, mask)):
                    edge = -ker[(i-j) % n]*d
                    if gt(-x[b][i]*height_j, ell/T):
                        tail += v[i]*mult*edge
                        cut_edges += 1
                        continue
                    ap, nm = edge.max(ZERO), (-edge).max(ZERO)
                    A += ap
                    N += nm
                    retained_a += mult*ap
                    retained_n += mult*nm
                # Empty sign classes impose no constraint on the matched fraction.
                adverse_share = retained_a/A if gt(A, ZERO) else ONE
                favorable_share = retained_n/N if gt(N, ZERO) else ONE
                common = adverse_share.min(favorable_share)
                frac = common.min(cap).min(
                    (charge+beta[i])/(theta+beta[i]))
                rho = charge+beta[i]-frac*(theta+beta[i])
                c += frac*v[i]**2
                gross += v[i]*retained_a
                paid += v[i]*frac*A
                favorable += v[i]*(retained_n-frac*N)
                rho_total += v[i]*rho
                residual += v[i]*(retained_a-frac*A-retained_n+frac*N-rho)
                physical = gap[i]+theta+beta[i]
                row_error = A-N-physical
                mismatch += v[i]*frac*row_error
                sign_imbalance += v[i]*(A*(adverse_share-favorable_share).max(ZERO)
                                        - N*(favorable_share-adverse_share).max(ZERO))
                cap_cost += v[i]*(common-frac)*physical
                cap_error += v[i]*(common-frac)*row_error
                if adverse_share < favorable_share and adverse_share < cap and (
                        adverse_share*(theta+beta[i]) < charge+beta[i]):
                    fully_paid += 1
        k = minus(y)
        q = K(v)
        for l, z1, z2, qj in zip(L, y, removed, q):
            close(l*qj, z1+z2)
        ret = dot(u0, y)
        residual += ret
        score = -dot(field, k)-V-threshold+ret
        lift = dot(field, [yj-kj for yj, kj in zip(y, k)])
        close(score, c*H+residual+mismatch+tail+lift)
        close(residual, gross-paid-favorable-rho_total+ret)
        close(residual, sign_imbalance+cap_cost+cap_error-rho_total+ret)
        close((1-c)*score, residual+mismatch+tail+lift+c*(H-score))
        assert c < cap+arb("1e-50") and favorable > arb("-1e-50")
        assert rho_total > arb("-1e-50") and gross-paid > arb("-1e-50")
        if M == 2 and not split_hinge:
            assert score.overlaps(arb(row["ranked"]))
        out = dict(M=M, J=dec(score), c=dec(c), residual=dec(residual),
                   H=dec(H), retained_adverse=dec(gross), matched_adverse=dec(paid),
                   remaining_favorable=dec(favorable), remaining_debit=dec(rho_total),
                   fully_paid_strict=fully_paid, edge_cuts=cut_edges, lift=dec(lift),
                   sign_imbalance=dec(sign_imbalance), cap_cost=dec(cap_cost),
                   cap_error=dec(cap_error),
                   edge_tail=dec(tail), row_defect=dec(mismatch),
                   mask_error_squared=dec(dot(removed, removed)))
        # Check the positive-shift correction and negative-sector leakage on small rows.
        if M == 2 and p <= 181:
            D = [i for i in range(n) if i not in support and not gt(abs(U[i]), 1/(T*ell**3))]
            lam = 1/ell
            ext = [ZERO]*n
            if D:
                gram = arb_mat([[(int(i == j)-ONE/n-ker[(i-j) % n])/2
                                 + int(i == j)*lam for j in D] for i in D])
                coeff = gram.solve(arb_mat([[k[i]] for i in D]))
                for s, i in enumerate(D):
                    ext[i] = coeff[s, 0]
            shifted = [t-z1 for t, z1 in zip(k, minus(ext))]
            for i in D:
                close(shifted[i], lam*ext[i])
            close(dot(omega, [b1-b2 for b1, b2 in zip(k, shifted)]), dot(minus(omega), ext))
            close(dot(shifted, shifted)+sum((shifted[i]**2 for i in D), ZERO)/lam, dot(y, shifted))
            for z1, z2 in zip(K(shifted), shifted):
                close(z1, -z2)
            out["shift_low_sites"] = len(D)
            out["shift_signed_correction"] = dec(-dot(minus(omega), ext))
        results.append(out)
    return dict(p=p, eta=row["eta"], sites=len(S), deep_sites=len(deep_sites),
                deep_V=dec(deep_payment), V=dec(V), upper=dec(upper), lower=dec(h), results=results)


if __name__ == "__main__":
    ctx.prec = 1024
    bind()
    base = run_path(str(RESEARCH / "paley-276-signed-depth-band-comparison-check.py"))
    prev = run_path(str(RESEARCH / "paley-275-signed-middle-height-pairing-check.py"))
    gen = run_path(str(RESEARCH / "paley-274-signed-real-mark-warm-ledger-check.py"))["generator"]
    for line in (RESEARCH / "paley-277-signed-warm-transport-interval.jsonl").read_text().splitlines():
        row = json.loads(line)
        routines = (base["orbit"], base["col_mean"], gen, prev["water_level"],
                    prev["greater"], prev["dot"], prev["close"], base["dec"])
        result = control(row, *routines)
        if row["p"] == 2069:
            result["finite_split_hinge"] = control(row, *routines, split_hinge=True)
        print(json.dumps(result, sort_keys=True), flush=True)
