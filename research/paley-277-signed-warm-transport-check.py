"""Replay the R277 exterior identities on the seven R276 interval controls."""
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


def checked(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest, path
    return data.decode()


def bind_mission():
    base = ROOT / "coordination/missions/round-277"
    mission = checked(base / "signed-warm-transport.md",
                      "e248e1e0f2620e8d913afdf9e61c6bf1e061edfdcb4c76bf1c0adf3fb8c032a4")
    brief = checked(base / "signed-warm-transport.brief.md",
                    "bc0e6f71e75afa34f2d757356575749dfab6569c66f5057ce6a5e2b9a199796c")
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission+"\n"+brief, re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
    assert len(dict(refs)) == len(refs) == 16
    for name, digest in refs:
        checked(ROOT / name, digest)
    accepted = json.loads((RESEARCH / "round-276-acceptance.json").read_text())
    for stem in ("275-signed-middle-height-pairing", "274-signed-real-mark-warm-ledger"):
        name = f"research/paley-{stem}-check.py"
        checked(ROOT / name, accepted["proof_and_code_sha256"][name])


def control(row, generator, orbit, dot, close, greater, water_level, col_mean, dec):
    p, T = row["p"], row["T"]
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    n, a, b = (p-1)//2, isqrt(T), 4*T
    assert (T-1)**3 < n <= T**3
    G = arb(T+2).log()
    eta_num, eta_den = map(int, row["eta"].split("/"))
    theta = arb(eta_num)*(b-a)/(eta_den*arb(n).sqrt())
    gen = generator(p)
    assert len({pow(gen, i, p) for i in range(p-1)}) == p-1
    raw = [pow(1-pow(gen, 2*i, p), n, p) for i in range(n)]
    symbol = [-1 if i == p-1 else i for i in raw]

    def K(f):
        spec = acb.dft(f)
        out = acb.dft([s*y for s, y in zip(symbol, spec, strict=True)], inverse=True)
        assert all(z.imag.contains(0) for z in out)
        return [z.real for z in out]

    def minus(f):
        mean = sum(f, ZERO)/n
        return [(x-mean-y)/2 for x, y in zip(f, K(f), strict=True)]

    def norm(f):
        return dot(f, f).sqrt()

    x, cold, neg = orbit(K, n, T, b, False)
    z, warm, _ = orbit(K, n, T, b, True)
    omega = [w*(b-a-1) for w in col_mean(warm[a+1:b])]
    gap = [-x[b][i]-abs(x[a][i])-omega[i]-theta if i else ZERO for i in range(n)]
    S = [i for i in range(n) if greater(gap[i], ZERO)]
    hinge_sites = set(S)
    exterior = [i for i in range(n) if i not in hinge_sites]
    H = norm([gap[i] for i in S])
    v = [ZERO]*n
    for i in S:
        v[i] = gap[i]/H
        assert all(x[t][i] < 0 for t in range(a+1, b))
    assert len(S) == row["hinge_sites"]

    d = [ZERO]*n
    lag = int((arb(T).sqrt()/G).floor().unique_fmpz())
    J = max(1, int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    for i in S:
        r = -x[b][i]
        for t in range(a+1, b-lag):
            if greater(G**2*r/arb(T).sqrt(), abs(x[t][i])) and greater(
                    r/G, sum(abs(x[t+h][i]) for h in range(J))/J):
                d[i] += v[i]*z[t][i].max(ZERO)
    V = sum(d, ZERO)
    assert V.overlaps(arb(row["V"]))
    ker = K([arb(1)]+[ZERO]*(n-1))
    flat_ball = ZERO
    for t in ker:
        flat_ball = flat_ball.max(abs(t)*arb(n).sqrt())
    lo = 1/(T*G**2)
    hi = lo.max(2*flat_ball*dot(neg[b], neg[b])/(theta*arb(n).sqrt()))
    shallow, middle, deep = [], [], []
    for height in neg[b]:
        high = greater(height, hi)
        above = greater(height, lo)
        shallow.append(ZERO if above else height)
        middle.append(height if above and not high else ZERO)
        deep.append(height if high else ZERO)
    diff = [m-w for m, w in zip(middle, neg[a])]
    excess = [(-t).max(ZERO) for t in diff]
    s = water_level(excess, theta*arb(n).sqrt()/(4*flat_ball))
    B = [(t-s).max(ZERO) for t in excess]
    F = [t+w for t, w in zip(diff, B)]
    gamma = [f/t if greater(abs(t), ZERO) else ZERO for f, t in zip(F, diff)]

    def mean_pos(start, stop):
        return [u+w for u, w in zip(col_mean(cold[start:stop]), col_mean(warm[start:stop]))]

    whole = mean_pos(a+1, b)
    alpha = arb(1).min(arb(T).sqrt().sqrt()/(1+norm(whole)))
    W = [a*(c+e+alpha*w) for c, e, w in zip(mean_pos(0, a), mean_pos(b-a, b), whole)]
    blocks = {}
    for i in S:
        R = theta
        power = 0
        while greater(-x[b][i], 2*R) or -x[b][i] == 2*R:
            power += 1
            R *= 2
        assert R <= -x[b][i] < 2*R
        blocks.setdefault(power, [ZERO]*n)[i] = v[i]

    M = 2
    h0 = arb(1)/(M**3*T)
    y = [ZERO]*n
    ordered = sorted(blocks)
    last = [-1]*n
    for block_index, power in enumerate(ordered):
        receiver = blocks[power]
        hR = h0.max(M**2/(T*arb(T).sqrt()*(2**power*theta)**2))
        field = K(receiver)
        for i in range(n):
            if (greater(abs(F[i]), h0) and not greater(abs(F[i]), hR)
                    and not greater(W[i], G**3*abs(F[i]))):
                assert last[i] == block_index-1
                last[i] = block_index
                y[i] += gamma[i]*field[i]
    levels = 1+(max(1, len(blocks))-1).bit_length()
    if S:
        assert norm(y) < levels
    k = minus(y)
    close(sum(k), ZERO)
    shallow_return = dot(shallow, y)
    threshold = dot([theta+m-w for m, w in zip(K(deep), K(B))], v)-dot(deep, y)
    P = [w*(-f).max(ZERO) for w, f in zip(omega, k)]
    used = sum((t.min(e) for t, e in zip(P, d)), ZERO)
    local = (sum(((P[i]-d[i]).max(ZERO)-omega[i]*k[i].max(ZERO) for i in S), ZERO)
             -(V-used)-threshold+shallow_return)
    off = -sum((omega[i]*k[i] for i in exterior), ZERO)
    score = off+local
    close(score, -dot(omega, k)-V-threshold+shallow_return)
    prev = next(ex for ex in row["experiments"] if ex["M"] == M and ex["L"] == "log_cubed")
    for value, key in [(score, "warm_score"), (threshold, "deep_threshold"), (used, "warm_debit_used")]:
        assert value.overlaps(arb(prev[key]))

    U = [t-w for t, w in zip(neg[b], neg[a])]
    delta_b = [(t-w)/2 for t, w in zip(K([u+c for u, c in zip(neg[b], cold[b])]), x[b])]
    endpoint = dot([delta_b[i]-(z[b][i]-x[b][i])+(z[a+1][i]-x[a+1][i])
                    for i in range(n)], k)
    close(dot(omega, k)-dot(U, k), endpoint)
    hinge = sum(((gap[i]+theta)*k[i] for i in S), ZERO)
    prefix = sum((x[a][i].max(ZERO)*k[i] for i in S), ZERO)
    small, mid, large = ZERO, ZERO, ZERO
    for i in exterior:
        amount = -U[i]*k[i]
        if not greater(abs(U[i]), 1/(T*G**3)):
            small += amount
        elif greater(abs(U[i]), G/arb(T).sqrt().sqrt()):
            large += amount
        else:
            mid += amount
    close(off, small+mid+large-hinge-prefix-endpoint)
    close(score, mid-hinge+local+small+large-prefix-endpoint)
    ell = (2+G).log()
    B0 = ell**2
    h_lo, h_hi = 1/(T*B0**3), B0/arb(T).sqrt().sqrt()
    beta = [ZERO]*n
    for i in S:
        beta[i] = d[i]/v[i]
    close(dot(beta, v), V)

    def ranked_control(lower, upper):
        assert lower < upper
        narrowed = {i for i in exterior if greater(abs(U[i]), lower)
                    and not greater(abs(U[i]), upper)}
        deep_hinge = {i for i in S if greater(-x[b][i], upper)}
        shallow_hinge = [i for i in S if i not in deep_hinge]
        narrowed_mid = -sum((U[i]*k[i] for i in sorted(narrowed)), ZERO)
        value = (narrowed_mid-sum(((gap[i]+theta+beta[i])*k[i] for i in shallow_hinge), ZERO)
                 -V-threshold+shallow_return)
        outside_band = -sum((U[i]*k[i] for i in exterior if i not in narrowed), ZERO)
        deep_error = -sum(((gap[i]+theta+omega[i])*k[i] for i in sorted(deep_hinge)), ZERO)
        timed_error = -sum(((omega[i]-beta[i])*k[i] for i in shallow_hinge), ZERO)
        error = outside_band-prefix-endpoint+deep_error+timed_error
        close(score-value, error)
        return dict(ranked=dec(value), narrowed_sites=len(narrowed),
                    deep_hinge=len(deep_hinge), ranked_gap=dec(error))

    ranked_row = ranked_control(h_lo, h_hi)
    if p == 389:
        boundary = 2**max(blocks)*theta
        stress = ranked_control(boundary/10, boundary)
        assert 0 < stress["deep_hinge"] < len(S)
        ranked_row["hinge_cut_stress"] = stress
        max_change = ZERO
        for i in exterior:
            max_change = max_change.max(abs(U[i]))
        upper = max_change*37/100
        assert any(abs(U[i]) > upper for i in exterior)
        ranked_row["exterior_cut_stress"] = ranked_control(upper/10, upper)
    mean = sum(omega)/n
    close(off, -sum(((omega[i]-mean)*k[i] for i in exterior), ZERO)
          +mean*sum((k[i] for i in S), ZERO))

    # Fixed physical root and one other adverse exterior site when available.
    # The finite identities need invertibility; the asymptotic cardinality
    # bounds need not hold at these small T.
    D = [0]
    for i in exterior:
        if i and k[i] < 0:
            D.append(i)
            break
    m = len(D)
    gram = arb_mat([[(int(i == j)-arb(1)/n-ker[(i-j) % n])/2 for j in D] for i in D])
    coeff = gram.solve(arb_mat([[k[i]] for i in D]))
    extended = [ZERO]*n
    for j, i in enumerate(D):
        extended[i] = coeff[j, 0]
    q = minus(extended)
    mean_coeff = sum(extended)/n
    spill = [c+mean_coeff for c in K(extended)]
    for i in D:
        close(q[i], k[i])
    outside = [i for i in exterior if i not in D]
    source = -sum((omega[i]*k[i] for i in D), ZERO)
    comp = sum((omega[i]*spill[i]/2 for i in outside), ZERO)
    leakage = sum((omega[i]*q[i] for i in S), ZERO)
    close(source+comp, -dot(minus(omega), extended)+leakage)
    close(off, source+comp-sum((omega[i]*(k[i]+spill[i]/2) for i in outside), ZERO))
    close(dot(q, q), sum(k[i]*extended[i] for i in D))
    endpoint_term = -2*sum(U[i]*k[i] for i in D)
    correction = (-dot([t-w for t, w in zip(minus(omega), U)], extended)
                  -sum(U[i]*(extended[i]-2*k[i]) for i in D)+leakage)
    close(source+comp, endpoint_term+correction)
    return dict(p=p, eta=row["eta"], T=T, D=D, hinge_sites=len(S), off=dec(off),
                adverse_off=dec(sum(P[i] for i in exterior)),
                favorable_off=dec(sum(omega[i]*k[i].max(ZERO) for i in exterior)),
                source=dec(source), compensation=dec(comp), endpoint_mid=dec(mid),
                hinge_correction=dec(-hinge), off_error=dec(small+large-prefix-endpoint),
                V_used=dec(used), warm_score=dec(score), D_endpoint=dec(endpoint_term),
                D_correction=dec(correction), blocks=len(blocks), **ranked_row)


if __name__ == "__main__":
    ctx.prec = 1024
    bind_mission()
    old = run_path(str(RESEARCH / "paley-276-signed-depth-band-comparison-check.py"))
    prior = run_path(str(RESEARCH / "paley-275-signed-middle-height-pairing-check.py"))
    gen = run_path(str(RESEARCH / "paley-274-signed-real-mark-warm-ledger-check.py"))["generator"]
    for line in (RESEARCH / "paley-276-signed-depth-band-comparison-interval.jsonl").read_text().splitlines():
        result = control(json.loads(line), gen, old["orbit"], prior["dot"], prior["close"],
                         prior["greater"], prior["water_level"], old["col_mean"], old["dec"])
        print(json.dumps(result, sort_keys=True), flush=True)
