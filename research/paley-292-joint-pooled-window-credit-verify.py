"""Outward checks on the R291 physical p=181 timing. Run from the repository root."""
from hashlib import sha256
from math import gcd
from pathlib import Path
from runpy import run_path
import json
import re

from flint import arb, ctx

R = Path("research")
Z, ONE = arb(0), arb(1)
ctx.prec = 1024


def bind():
    mission = Path("coordination/missions/round-292/joint-pooled-window-credit.md").read_text()
    refs = dict(re.findall(r"^- (\S+) \(SHA-256 (\w{64})\)$", mission, re.M))
    assert len(refs) == 7
    refs.update({
        "coordination/round-291.json": "ee68ba222ea138fc7809f3ff653f47254ea90a3c12112eed821c28a5b5af85d0",
        "coordination/checkpoints/round-291.md": "be6be6c2e1951a71827bbce8d225369f9c6cf7fcffd80369473c762e693dcc0f",
    })
    for name, digest in refs.items():
        assert sha256(Path(name).read_bytes()).hexdigest() == digest, name
    for idx in [290, 291]:
        rec = json.loads((R / f"round-{idx}-acceptance.json").read_bytes())
        for name, digest in rec["proof_and_code_sha256"].items():
            assert sha256(Path(name).read_bytes()).hexdigest() == digest, name


def add(x, y, weight=ONE):
    return [a + weight*b for a, b in zip(x, y, strict=True)]


def mul(x, y):
    return [a*b for a, b in zip(x, y, strict=True)]


def dot(x, y):
    return sum(mul(x, y), Z)


def zero(x):
    assert x.contains(0) and abs(x) < arb("1e-50"), x


def above(x, y):
    if x > y:
        return True
    assert x <= y, (x, y)
    return False


def setup():
    archive = run_path(str(R / "paley-291-weighted-shallow-receiver-load-verify.py"))
    r279, r280, r281, r282, r283, r284, r285 = map(archive["module"], range(279, 286))
    r284["bind"]()
    r285["bind"]()
    rows = map(json.loads, r283["bind"]().splitlines())
    control = next(row for row in rows if (row["p"], row["M"], row["eta"]) == (181, 2, "119/1000"))
    rows = map(json.loads, next(R.glob("paley-284-*-interval.jsonl")).read_text().splitlines())
    timing = next(row for row in rows if (row["p"], row["M"], row["eta"]) == (181, 2, "119/1000"))
    state = r279["setup"]()(dict(p=181, T=5, eta="119/1000"))
    fields = r281["returned_fields"](r283["control"], ["mask", "nu"], state, 2, control,
                                     r282, r281, r279["stages"], r280)
    project = run_path(str(R / "paley-289-bad-bank-simultaneous-window-verify.py"))["project"]
    return state, fields, timing, project, r285["compression"]


def run():
    bind()
    s, fields, timing, project, compress = setup()
    n, a, b, x, y, K, A, v = (s[key] for key in ("n", "a", "b", "x", "z", "K", "neg", "v"))
    assert (a, b, timing["lags"]) == (2, 20, [[1], [2]])
    mask = fields["mask"]
    t = mul(fields["nu"], K(mul(mask, add(x[a-1], x[b-1], -1))))
    full_D = mul(mask, K(t))
    orders = [n//gcd(j, n) for j in range(n)]
    sym = s["symbol"]
    for moment in range(b):
        for entry in project(add(x[moment+1], A[moment]), [sg == -1 for sg in sym]):
            zero(entry)
        difference = add(add(x[moment+1], x[moment], -1), A[moment], -1)
        for entry in project(difference, [sg == 1 for sg in sym]):
            zero(entry)
    xi = project(full_D, [sg == -1 and e > 2 for sg, e in zip(sym, orders)])
    J = timing["tests"]["bounded_W"]["J"]
    prior = compress(s["minus"], J, n)(full_D)
    sites = sorted(set(J) | {i for i, z in enumerate(prior) if above(abs(z), s["G"]/arb(5).sqrt())})
    residual = compress(s["minus"], sites, n)
    ua = []
    assert all(z == 0 for z in s["u2"])
    for xc, act, clip, kv in zip(x[a], A[a], s["B"], K(v), strict=True):
        if clip == 0 or xc > 0:
            ua.append(Z)
        else:
            assert xc < 0 and act > 0
            ua.append(-clip*kv/act)

    slopes, intercepts = [], []
    F = [[Z]*n]
    m = b-2
    for step in range(b):
        cold = [(x[step][0]**2+4).sqrt(), *map(abs, x[step][1:])]
        warm = [(yc**2+(4 if i == 0 else 4*ONE/(5*n))).sqrt() for i, yc in enumerate(y[step])]
        d = [(xc+yc)/(ec+ew) for xc, yc, ec, ew in zip(x[step], y[step], cold, warm)]
        r = add(cold, mul(d, x[step]), -1)
        slopes.append(d)
        intercepts.append(r)
        source = mul(d, F[-1])
        if step < m:
            source[0] += r[0]
        F.append([z/2 for z in add(F[-1], K(source))])
    cap = [Z]*n
    for i in s["S"]:
        c = s["theta"] + s["beta"][i]
        assert -F[b][i] > c
        cap[i] = v[i]*c/(-F[b][i])
    zero(dot(v, [s["theta"]+z for z in s["beta"]]) + dot(cap, F[b]))

    mark_test = [[Z]*n for _ in range(b+1)]
    for end, field, w in [(a, ua, 1), (a-2, xi, 1), (b-2, xi, -1), (b, cap, 1)]:
        mark_test[end] = add(mark_test[end], field, w)
    physical_mark = sum((dot(field, state) for field, state in zip(mark_test, F)), Z)
    mu = mark_test[b]
    mark = [Z]*b
    for step in reversed(range(b)):
        k = K(mu)
        if step < m:
            mark[step] = intercepts[step][0]*k[0]/2
        mu = add(mark_test[step], [z/2 for z in add(mu, mul(slopes[step], k))])
    zero(physical_mark-sum(mark, Z))
    assert arb("-0.271580") < physical_mark < arb("-0.271577")
    assert mark[0] > 0 and mark[1] > 0 and mark[2] < 0

    for label, bank in [("prescribed", [2]), ("enlarged finite bank only", [2, 3, 5, 6, 9, 10])]:
        cutoff = s["G"]*arb(len(bank)).sqrt()*s["theta"]
        tau = [z if z != 0 and above(-x[b][i], s["theta"]) and not above(-x[b][i], cutoff) else Z
               for i, z in enumerate(t)]
        kt = K(tau)
        D = mul(mask, kt)
        U = add(A[b], A[a], -1)
        neg_union = [e in bank and sg == -1 for e, sg in zip(orders, sym)]
        spatial = dot(add(residual(D), s["minus"](D), -1), project(U, neg_union))
        low = [e <= max(bank) for e in orders]  # illustrative enclosure for this finite test
        keep = lambda field: project(field, low)
        gneg, gpos = [Z]*n, [Z]*n
        retained = []
        heavy = Z
        length = 2
        windows = [[sum(row, Z)/length for row in zip(*A[end-length:end])] for end in (a, b)]
        for e in bank:
            lift = [Z]*n
            proj = [h == e for h in orders]
            true_window = K(project(add(*windows, -1), proj))
            for c in range(e):
                row = range(c, n, e)
                mean = sum((mask[i] for i in row), Z)/len(row)
                var = sum(((mask[i]-mean)**2 for i in row), Z)/len(row)
                load = sum((kt[i]**2 for i in row), Z)
                cut = ONE/(len(bank)*s["G"]**2)
                if above(var, cut) and above(load, cut):
                    retained.append((e, c))
                    omega = sum(((mask[i]-mean)*kt[i] for i in row), Z)
                    heavy += omega*true_window[c]
                    for i in row:
                        lift[i] = omega/len(row)
            gneg = add(gneg, project(lift, [h == e and sg == -1 for h, sg in zip(orders, sym)]))
            gpos = add(gpos, project(lift, [h == e and sg == 1 for h, sg in zip(orders, sym)]))
        tests = [[Z]*n for _ in range(b+1)]
        for end, sign in [(a, 1), (b, -1)]:
            for moment in range(end-length+1, end+1):
                tests[moment] = add(tests[moment], gneg, sign*ONE/length)
            tests[end] = add(tests[end], gpos, sign*ONE/length)
            tests[end-length] = add(tests[end-length], gpos, -sign*ONE/length)
        zero(heavy-sum((dot(test, state) for test, state in zip(tests, x)), Z))
        lam = full_lam = tests[b]
        flux, direct, bulk = [Z]*b, [Z]*b, [Z]*b
        common_trace = [Z]*b
        transported_mark = common_impulses = extra_drive = Z
        for step in reversed(range(b)):
            k = K(lam)
            full_k = K(full_lam)
            diff_k = add(full_k, k, -1)
            adj = [z/2 for z in add(lam, mul(slopes[step], k))]
            proj_adj = keep(adj)
            leak = add(adj, proj_adj, -1)
            flux[step] = dot(leak, x[step])
            zero(flux[step]-dot(add(x[step], keep(x[step]), -1), mul(slopes[step], k))/2)
            direct[step] = intercepts[step][0]*k[0]/2
            bulk[step] = dot(intercepts[step][1:], k[1:])/2
            transported_mark += dot(F[step], leak)
            extra_drive += dot(intercepts[step][1:], diff_k[1:])/2
            if step < m:
                common_trace[step] = intercepts[step][0]*diff_k[0]/2
                common_impulses += common_trace[step]
            else:
                extra_drive += intercepts[step][0]*diff_k[0]/2
            lam = add(tests[step], proj_adj)
            full_lam = add(tests[step], [z/2 for z in add(full_lam, mul(slopes[step], full_k))])
        zero(heavy-sum(flux+direct+bulk, Z))
        zero(heavy+physical_mark-sum(flux+direct+bulk+mark, Z))
        zero(transported_mark-common_impulses)
        zero(sum(flux, Z)-transported_mark-extra_drive)
        if len(bank) == 1:
            assert retained == [] and spatial == 0
        else:
            assert retained == [(2, 1)]
            assert heavy > 0 and sum(direct+bulk, Z) < 0 and sum(flux, Z) > 0
            assert flux[m] > 0 and mark[m] == 0
            assert common_trace[1] > 0 and mark[1] > 0
        print(label, "heavy", retained, "window", heavy.str(12), "Gram", spatial.str(12))
        print("  flux", sum(flux, Z).str(12), "direct", sum(direct, Z).str(12),
              "bulk", sum(bulk, Z).str(12))
        print("  marked times 0,1,2:", [v.str(12) for v in mark[:3]])
        if retained:
            print("  flux at m", flux[m].str(12), "marked work at m", mark[m].str(12))
            print("  common impulses", common_impulses.str(12), "extra drive", extra_drive.str(12))
            print("  common trace, times 0,1,2:", [z.str(12) for z in common_trace[:3]])


if __name__ == "__main__":
    run()
