"""Outward finite checks of the R275 signed prefix and depth-dependent cut."""
import hashlib
import json
import re
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, ctx


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
STEM = "signed-middle-height-pairing"
ZERO = arb(0)


def bound_inputs():
    folder = ROOT / "coordination/missions/round-275"
    files = [(STEM + ".md", "f9009b3a8b79553c3369446f8a43613406a4ab9857d4c29756819ef037130d4b"),
             (STEM + ".brief.md", "3f273c819f24246a849b998443ac3ca0e276577b2d5ddeefe5bb02a55a08b1f1")]
    inputs = []
    for filename, digest in files:
        raw = (folder / filename).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == digest, filename
        inputs.append(raw.decode())
    mission, brief = inputs
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission + "\n" + brief, re.M)
    record = re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups()
    assert record == ("coordination/round-274.json", "0a85fa2ec5b1b776a51882769cca659af6b1be55ed88d55d9f3866e8c69b3304")
    assert len(set(refs)) == len(refs) == 15
    for name, expected in refs + [record]:
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name


def dot(x, y):
    return sum((a*b for a, b in zip(x, y, strict=True)), ZERO)


def greater(x, y):
    if x > y:
        return True
    assert x <= y, (x, y)
    return False


def close(x, y):
    error = x-y
    assert error.contains(0) and abs(error) < arb("1e-50"), error


def water_level(excess, budget):
    if not greater(sum(excess), budget):
        return ZERO
    # Midpoints only suggest the active set. Strict interval checks certify it.
    order = sorted(range(len(excess)), key=lambda i: float(excess[i].mid()), reverse=True)
    total = ZERO
    for k, i in enumerate(order, 1):
        total += excess[i]
        s = (total-budget)/k
        if k == len(order) or excess[order[k]] < s:
            assert s > 0 and all(excess[j] > s for j in order[:k])
            assert all(excess[j] < s for j in order[k:])
            return s
    raise ArithmeticError("cap level unresolved")


def check(p, num, den, old, frozen):
    ctx.prec = 1024
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p)+1))
    eta = arb(num)/den
    n, gen = (p-1)//2, old["generator"](p)
    T = next(t for t in range(1, n+1) if t**3 >= n)
    a, b, G = isqrt(T), 4*T, arb(T+2).log()
    rootn = arb(n).sqrt()
    theta = eta*(b-a)/rootn
    symbol = [pow(1-pow(gen, 2*k, p), n, p) for k in range(n)]
    symbol = [-1 if q == p-1 else q for q in symbol]
    assert symbol[0] == 0 and all(abs(q) == 1 for q in symbol[1:])

    def K(f):
        spectrum = acb.dft(f)
        values = acb.dft([q*s for q, s in zip(symbol, spectrum)], inverse=True)
        assert all(z.imag.contains(0) for z in values)
        return [z.real for z in values]

    unit = [arb(1)] + [ZERO]*(n-1)
    flat = ZERO
    for value in K(unit):
        flat = flat.max(abs(value)*rootn)

    x, z, occupation = ([ZERO]*n for _ in range(3))
    histories = []
    for k in range(b+1):
        f = [(x[0]**2+4).sqrt()] + [abs(q) for q in x[1:]]
        if k == a:
            xa = x
            prefix = [(f[0]-x[0])/2] + [(-q).max(ZERO) for q in x[1:]]
            Ka = K(prefix)
            dx = [(kf-q)/2 for kf, q in zip(K(f), x)]
        if k == b:
            break
        fw = [(z[0]**2+4).sqrt()] + [(q**2+arb(4)/(n*T)).sqrt() for q in z[1:]]
        if k > a:
            histories.append((x, z))
            occupation = [o+(q+w)/2 for o, q, w in zip(occupation, z, fw)]
        x = [(q+kf)/2 for q, kf in zip(x, K(f))]
        z = [(q+kf)/2 for q, kf in zip(z, K(fw))]

    terminal = [(f[0]-x[0])/2] + [(-q).max(ZERO) for q in x[1:]]
    gaps = [-q-abs(qa)-o-theta for q, qa, o in zip(x, xa, occupation)]
    sites = [i for i in range(1, n) if greater(gaps[i], ZERO)]
    assert all(xc[i] < 0 for xc, _ in histories for i in sites)
    H = sum((gaps[i]**2 for i in sites), ZERO).sqrt()
    v = [ZERO]*n
    for i in sites:
        v[i] = gaps[i]/H
    L = int((arb(T).sqrt()/G).floor().unique_fmpz())
    J = max(1, int((arb(T).sqrt()/G**3).floor().unique_fmpz()))
    V = ZERO
    for k, (xc, zw) in enumerate(histories):
        if a+1+k >= b-L:
            continue
        for i in sites:
            if greater(zw[i], ZERO) and greater(G**2*abs(x[i])/arb(T).sqrt(), abs(xc[i])):
                mean = sum(abs(histories[k+j][0][i]) for j in range(J))/J
                if greater(abs(x[i])/G, mean):
                    V += v[i]*zw[i]
    t0 = 1/(T*G**2)
    window = max(1, int((a/G**(arb(4)/3)).floor().unique_fmpz()))
    prefix_tiny = [q.min(t0) for q in prefix]
    price = arb(2*window).sqrt() + (t0*rootn).sqrt()*(arb(a)/window).sqrt().sqrt()
    assert dot(prefix_tiny, prefix_tiny).sqrt() < price
    t1 = t0.max(2*flat*dot(terminal, terminal)/(eta*(b-a)))
    middle, deep = [], []
    for q in terminal:
        high = greater(q, t1)
        middle.append(q if not high and greater(q, t0) else ZERO)
        deep.append(q if high else ZERO)
    Kdeep = K(deep)
    excess = [(qa-u).max(ZERO) for qa, u in zip(prefix, middle)]
    budget = eta*(b-a)/(4*flat)
    s = water_level(excess, budget)
    peeled = [(q-s).max(ZERO) for q in excess]
    if s > 0:
        close(sum(peeled), budget)
    Y = [u-qa+w for u, qa, w in zip(middle, prefix, peeled)]
    Kpeeled = K(peeled)
    assert all(abs(q) < theta/2 for q in Kdeep)
    effective = [theta+q for q in Kdeep]
    remaining = [q-w for q, w in zip(effective, Kpeeled)]
    assert all(q > theta/4 for q in remaining)
    defect = dot([abs(q)+ka for q, ka in zip(xa, Ka)], v)
    mu = sum(prefix)/rootn
    Kdx = K(dx)
    mean_dx = sum(dx)/n
    alt_defect = dot([q.max(ZERO)+d-mean_dx+kd+mu/rootn
                      for q, d, kd in zip(xa, dx, Kdx)], v)
    close(defect, alt_defect)
    original = -dot(K(middle), v)-dot([q+abs(y) for q, y in zip(effective, xa)], v)-V
    full = -dot(K(Y), v)-dot(remaining, v)-V
    close(original, full-defect)
    # Keep the strictly greater upper tail separate at each receiver depth.
    blocks = {}
    for i in sites:
        r = theta
        power = 0
        while greater(-x[i], 2*r) or (-x[i] == 2*r):
            r *= 2
            power += 1
        assert r <= -x[i] and -x[i] < 2*r
        blocks.setdefault(power, []).append(i)
    shallow = [q if not greater(abs(q), t0) else ZERO for q in Y]
    tiny = -dot(K(shallow), v)
    def cut_pairing(M):
        kept_gain = kept_loss = deleted = ZERO
        for power, inds in blocks.items():
            r = theta*(2**power)
            cut = t0.max(M**2/(T*arb(T).sqrt()*r**2))
            kept = [q if greater(abs(q), t0) and not greater(abs(q), cut) else ZERO for q in Y]
            tail = [q if greater(abs(q), cut) else ZERO for q in Y]
            kplus = K([q.max(ZERO) for q in kept])
            kminus = K([(-q).max(ZERO) for q in kept])
            ktail = K(tail)
            kept_gain -= sum(v[i]*kplus[i] for i in inds)
            kept_loss += sum(v[i]*kminus[i] for i in inds)
            signed_tail = sum(v[i]*ktail[i] for i in inds)
            w = [ZERO]*n
            for i in inds:
                w[i] = v[i]
            close(signed_tail, dot(tail, K(w)))
            deleted -= signed_tail
        score = kept_gain+kept_loss-dot(remaining, v)-V
        close(original, score+tiny+deleted-defect)
        return kept_gain, kept_loss, deleted, score

    gain, loss, deleted, score = cut_pairing(G)
    _, _, fixed_deleted, fixed_score = cut_pairing(arb(1)/2)
    if den != 1:
        assert frozen[p]["eta"] == f"{num}/{den}"
        prior = frozen[p]
        if p == 2069:
            assert H.overlaps(arb(prior["hinge"])) and V.overlaps(arb(prior["V"]))
        else:
            assert H.overlaps(arb(prior["intervals"]["hinge"]))
            assert [i for i in sites if i <= n//2] == prior["hinge_even"]
    if p == 181:
        assert gain-dot(remaining, v)-V < 0 and score > 0 and original < 0
    common = [q.min(u) for q, u in zip(prefix, middle)]
    values = dict(H=H, V=V, s=s, common_norm=dot(common, common).sqrt(),
                  R274_score=original, gain=gain, loss=loss, tiny=tiny,
                  high_interaction=deleted, prefix_error=defect, net_threshold=dot(remaining,v),
                  prefix_field=dot(Kpeeled,v), R275_score=score,
                  half_parameter_high=fixed_deleted, half_parameter_score=fixed_score)
    assert all(q.rad() < arb("1e-50") for q in values.values())
    if den == 1:
        assert not sites and deep[0] > 0
    return dict(p=p, T=T, eta=f"{num}/{den}", hinge_sites=len(sites), deep_donors=sum(q>0 for q in deep),
                deep_root=bool(deep[0] > 0),
                precision_bits=ctx.prec, values={k:q.str(16) for k,q in values.items()})


if __name__ == "__main__":
    bound_inputs()
    ctx.prec = 1024
    old = run_path(str(RESEARCH/"paley-274-signed-real-mark-warm-ledger-check.py"))
    frozen = {d["p"]:d for d in map(json.loads, (RESEARCH/"paley-274-signed-real-mark-warm-ledger-interval.jsonl").read_text().splitlines())}
    for prime, num, den in [(53,119,1000), (97,1,200), (181,119,1000), (389,1,200), (2069,1,200), (53,1,1)]:
        print(json.dumps(check(prime, num, den, old, frozen), sort_keys=True), flush=True)
