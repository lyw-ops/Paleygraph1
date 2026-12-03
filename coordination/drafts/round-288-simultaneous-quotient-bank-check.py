"""Outward finite checks for the quotient-bank draft, with inherited physical inputs."""
import json
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

from flint import arb, arb_mat, ctx

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / "research"
ZERO, ONE = arb(0), arb(1)


def module(num):
    return run_path(str(next(HERE.glob(f"paley-{num}-*-check.py"))))


def archive(num):
    return list(map(json.loads, next(HERE.glob(f"paley-{num}-*-interval.jsonl")).read_text().splitlines()))


def basis(n, negative, periods):
    for xi in negative:
        order = n // gcd(xi, n)
        if order not in periods or 2 * xi > n:
            continue
        scale = (arb(1 if 2 * xi == n else 2) / n).sqrt()
        phases = [arb(2 * xi * i) / n for i in range(n)]
        yield order, [scale * phase.cos_pi() for phase in phases]
        if 2 * xi != n:
            yield order, [scale * phase.sin_pi() for phase in phases]


def norm(x):
    return sum((abs(z).upper()**2 for z in x), ZERO).sqrt()


def evaluate(s, fields, state, spatial, periods, negative, r285, r286):
    dot, gt, K, Q = (s[k] for k in ("dot", "gt", "K", "minus"))
    n, T, b, G, theta, S = (s[k] for k in ("n", "T", "b", "G", "theta", "S"))
    t0, taper, depth, amplitude = (state[k] for k in ("l", "taper", "levels", "amplitude"))
    zero, upper, pretty = (r286[k] for k in ("zero", "upper", "pretty"))
    sub, mul = (r285[k] for k in ("sub", "mul"))
    mask, price, D = fields["mask"], fields["charge"], state["dual"]
    C = s["cold"]
    R = r285["compression"](Q, spatial, n)
    w = R(D)
    tags = list(basis(n, negative, periods))
    fibers = [f for _, f in tags]
    assert len(fibers) == sum(n // gcd(xi, n) in periods for xi in negative)
    O = [sum((taper[t] * C[t][i] for t in range(t0, b)), ZERO) for i in range(n)]
    U = sub(s["neg"][b], s["neg"][t0 - 1])
    P = R(Q(O))
    if fibers:
        Rf = [R(f) for f in fibers]
        B = arb_mat([[dot(f, g) for g in Rf] for f in fibers])
        for i, f in enumerate(fibers):
            for j, g in enumerate(fibers):
                zero(dot(f, g) - int(i == j))
                zero(B[i, j] - dot(Rf[i], Rf[j]))
        coeff = arb_mat([[dot(f, w)] for f in fibers])
        Bcoeff = B.solve(coeff)
        h = [sum((row[i] * Bcoeff[j, 0] for j, row in enumerate(Rf)), ZERO) for i in range(n)]
        exact = sum((Bcoeff[j, 0] * dot(f, P) for j, f in enumerate(fibers)), ZERO)
        zero(dot(h, O) - exact)
        r = len(fibers)
        Binv = B.inv()
        frobenius = norm(Binv[i, j] - int(i == j) for i in range(r) for j in range(r))
    else:
        h, exact, frobenius = [ZERO] * n, ZERO, ZERO
    wperp = sub(w, h)
    for diff in sub(Q(wperp), wperp):
        zero(diff)
    for i in spatial:
        zero(wperp[i])
    for f in fibers:
        zero(dot(f, wperp))
    endpoint = sum((dot(f, w) * dot(f, U) for f in fibers), ZERO)
    upper(abs(exact - endpoint), norm(w) * (norm(sub(P, U)) + frobenius * norm(P)))

    kept, uniform = [[ZERO] * n for _ in range(2)]
    norm_gate = sum((C[t][i]*depth[t][i] for i in range(1, n) for t in range(t0, b)), ZERO)
    for i in range(n):
        if i in S:
            zero(O[i])
        if i in spatial or i in S:
            continue
        relative = theta * ONE.min(abs(w[i]) / amplitude)
        for t in range(t0, b):
            mass = taper[t] * C[t][i]
            if not gt(depth[t][i], relative):
                kept[i] += mass
            if not gt(depth[t][i], theta):
                uniform[i] += mass
    gross_w = dot(list(map(abs, w)),
                  [ZERO if i in spatial or i in S else O[i]-kept[i] for i in range(n)])
    gross_new = dot(list(map(abs, wperp)),
                    [ZERO if i in spatial or i in S else O[i]-uniform[i] for i in range(n)])
    cap = max(abs(x).upper() for x in wperp)
    oldcap = max(abs(x).upper() for x in w)
    upper(gross_w, amplitude.max(oldcap)*norm_gate/theta)
    upper(gross_new, cap*norm_gate/theta)
    signed_w, signed_new = dot(w, sub(O, kept)), dot(wperp, sub(O, uniform))
    zero((dot(w, kept)-price) - (dot(wperp, uniform)-price) - exact + signed_w - signed_new)

    # Layer test with the gross smaller-side bound and the centered L1 bound.
    # The analytic proof also permits the within-class run and Fourier cuts.
    order = sorted(range(n), key=lambda i: (-uniform[i].mid(), i))
    active, total, paid = set(), ZERO, ZERO
    coefficient, eps = arb(T).sqrt().sqrt()/G**2, ONE/n
    width_paid = ZERO
    for j, i in enumerate(order):
        active.add(i)
        hi, lo = uniform[i], uniform[order[j+1]] if j+1 < n else ZERO
        upper(lo, hi)  # exact order or an unresolved tie below the replay tolerance
        width = (hi-lo).max(ZERO)
        mass = sum((wperp[k] for k in sorted(active)), ZERO)
        bd = cap * min(j+1, n-j-1)
        for d in periods:
            size = n // d
            count = [sum(k % d == c for k in active) for c in range(d)]
            var = sum((arb(v) * (1-arb(v)/size) for v in count), ZERO)
            bd = bd.min(2 * cap * var)
            zero(sum((wperp[k] * count[k % d]/size for k in range(n)), ZERO))
        upper(abs(mass), bd)
        if bd > arb("1e-50"):
            w_paid = ((coefficient/bd-eps).min(hi)-lo).max(ZERO)
        else:
            w_paid = width
        width_paid += w_paid
        total += mass * width
        paid += mass * w_paid
    zero(total - dot(wperp, uniform))
    upper(abs(paid), coefficient*(1+n*uniform[order[0]]).log())

    # Check the disjoint exact-order transfer, its covariance split and bounds.
    m = len(periods)
    cutoff = ONE / (sum(n%d == 0 for d in range(1, n+1))*G**2)
    receiver = s["v"]
    donor_endpoint = [ZERO] * n
    mean_part = low_part = high_part = ZERO
    selected = 0
    for d in periods:
        rows = [(dot(f, U), f) for order, f in tags if d == order]
        Ud = [sum((coeff * f[i] for coeff, f in rows), ZERO) for i in range(n)]
        for i in range(n):
            zero(Ud[i]-Ud[i % d])
        donor_endpoint = [x+y for x, y in zip(donor_endpoint, Ud, strict=True)]
        a_d = [sum(mask[c::d], ZERO)/(n//d) for c in range(d)]
        variance = [sum(((x-a_d[c])**2 for x in mask[c::d]), ZERO)/(n//d) for c in range(d)]
        busy = {c for c in range(d) if gt(variance[c], cutoff)}
        selected += len(busy)
        upper(cutoff*len(busy), arb(d)*sum((x*x for x in mask), ZERO)/n)
        periodic = K([a_d[i % d] * Ud[i] for i in range(n)])
        for i in range(n):
            zero(periodic[i]-periodic[i % d])
        mean_part -= dot(receiver, periodic)
        low = [(mask[i]-a_d[i % d]) * Ud[i] if i % d not in busy else ZERO for i in range(n)]
        high = [(mask[i]-a_d[i % d]) * Ud[i] if i % d in busy else ZERO for i in range(n)]
        upper(norm(low), cutoff.sqrt()*norm(Ud))
        low_part -= dot(receiver, K(low))
        high_part -= dot(receiver, K(high))
    mean_bound = sum(map(abs, receiver), ZERO)*(arb(sum(periods))/n).sqrt()*norm(U)
    upper(abs(mean_part), mean_bound)
    upper(abs(low_part), (m*cutoff).sqrt()*norm(U))
    zero(-dot(receiver, K(mul(mask, donor_endpoint)))-mean_part-low_part-high_part)
    zero(endpoint+dot(receiver, K(mul(mask, donor_endpoint)))
         -dot(sub(w, [-x for x in mul(mask, K(receiver))]), donor_endpoint))
    return dict(periods=sorted(periods), modes=len(fibers), spectral_price=pretty(exact),
                endpoint=pretty(endpoint), mean_price=pretty(mean_part), localized=pretty(high_part),
                variance_classes=selected, original=pretty(dot(w, kept)-price),
                auxiliary=pretty(dot(wperp, uniform)-price), paid_height_width=pretty(width_paid))


def main():
    ctx.prec = 1024
    r279, r280, r281, r282, r283, r285, r286 = map(module, (279, 280, 281, 282, 283, 285, 286))
    generator = module(274)["generator"]
    r285["bind"]()
    r282["verify_inputs"]()
    build = r279["setup"]()
    base = map(json.loads, r283["bind"]().splitlines())
    for src, timing, saved in zip(base, archive(284), archive(285), strict=True):
        p, eta, M = (src[k] for k in ("p", "eta", "M"))
        if (p, eta, M) not in {(53, "119/1000", 4), (97, "1/200", 2), (181, "119/1000", 2)}:
            continue
        n = (p-1)//2
        T = next(t for t in range(1, p) if t**3 >= n)
        s = build(dict(p=p, eta=eta, T=T))
        g = generator(p)
        negative = [xi for xi in range(1, n) if pow(1-pow(g, 2*xi, p), n, p) == p-1]
        read = r281["returned_fields"]
        fields = read(r283["control"], ["mask", "nu", "charge"],
                      s, M, src, r282, r281, r279["stages"], r280)
        for label in ("main", "auxiliary") if "auxiliary" in saved else ("main",):
            state = read(r285["check_timing"], ["J", "dual", "l", "taper", "levels", "amplitude"],
                         s, fields, timing["auxiliary_blocks"] if label == "auxiliary" else timing,
                         label == "auxiliary")
            divisors = {d for d in range(2, max(2, isqrt(T))+1) if n % d == 0}
            diagnostic = {d for d in range(2, min(10, n)+1) if n % d == 0}
            for name, row in saved[label]["cases"].items():
                spatial = sorted(set(state["J"]) | set(row["B"]))
                for option, periods in (("prescribed", divisors), ("wider_finite_control", diagnostic)):
                    info = evaluate(s, fields, state, spatial, periods, negative, r285, r286)
                    print(json.dumps(dict(p=p, eta=eta, M=M, timing=label, cut=name, option=option, **info),
                                     sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
