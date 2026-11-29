"""Outward checks of the R285 Gram correction and two-time signed occupation."""
import json
import re
from hashlib import sha256
from pathlib import Path
from runpy import run_path

from flint import arb, arb_mat, ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
Z, U = arb(0), arb(1)
TOL = arb("1e-50")


def bind():
    stem = ROOT / "coordination/missions/round-285/signed-cold-bulk-occupation"
    parts = []
    for suffix, digest in [
        (".md", "d81a548df90293dcbd0213501bd990fb9c42eb274a5542560fc71f2af6b62750"),
        (".brief.md", "f34551dbd288e788381c535d4e37163f3b4f6d2df79449f1651de84543ee7eeb"),
    ]:
        data = stem.with_suffix(suffix).read_bytes()
        assert sha256(data).hexdigest() == digest
        parts.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(parts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", parts[0]).groups())
    assert len(refs) == len(dict(refs)) == 21
    for path, digest in refs:
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path


def zero(value):
    assert value.contains(0) and abs(value) < TOL, value


def sub(x, y):
    return [a-b for a, b in zip(x, y, strict=True)]


def mul(x, y):
    return [a*b for a, b in zip(x, y, strict=True)]


def compression(proj, sites, n):
    if not sites:
        return proj
    columns = [proj([U if i == b else Z for i in range(n)]) for b in sites]
    gram = arb_mat([[c[i] for c in columns] for i in sites])

    def residual(x):
        y = proj(x)
        v = gram.solve(arb_mat([[y[b]] for b in sites]))
        return [y[i]-sum((c[i]*v[k, 0] for k, c in enumerate(columns)), Z) for i in range(n)]
    return residual


def lag_control(s, l, q):
    n, b, x, C, A, dot, T, G = (s[k] for k in ("n", "b", "x", "cold", "neg", "dot", "T", "G"))
    root_n = arb(n).sqrt()
    N = arb(T).sqrt().sqrt()
    depths = [[Z]*n for _ in range(b)]
    bound = Z
    for lag in range(1, q+1):
        for j in range(l, b-lag):
            k = j+lag
            delta, after = sub(x[k], x[j]), sub(x[k+1], x[j+1])
            dphi = [C[k][i]+A[k][i]-C[j][i]-A[j][i] for i in range(n)]
            cross = sum((C[j][i]*A[k][i]+A[j][i]*C[k][i] for i in range(1, n)), Z)
            loss = dot(delta, delta)-dot(after, after)
            accel = sub(after, delta)
            mark = (delta[0]**2-dphi[0]**2)/2
            zero(loss-2*cross-dot(accel, accel)-(sum(dphi, Z)/root_n)**2/2-mark)
            assert mark >= 0 or (mark.contains(0) and abs(mark) < TOL)
            cj, ck = [N*arb(t).sqrt()/(G**4*lag**3) for t in (j, k)]
            bound += ck*loss/2
            for i in range(1, n):
                depths[j][i] += cj*A[k][i]
                depths[k][i] += ck*A[j][i]
    cost = sum((sum(mul(C[t][1:], depths[t][1:]), Z) for t in range(l, b)), Z)
    assert cost <= bound or (bound-cost).contains(0) and abs(bound-cost) < TOL
    return depths, cost, bound


def check_timing(s, fields, archived, auxiliary):
    n, T, b, G, K, Q, dot, S, C, x, dec, gt = (
        s[k] for k in ("n", "T", "b", "G", "K", "minus", "dot", "S", "cold", "x", "dec", "gt"))
    a0, (early, late) = archived["prefix_time"], archived["lags"]
    l = a0+1
    # Small archived times have an empty prescribed early block. Their established
    # timing controls are used for both means. q here is solely the depth radius.
    q = max(1, int((s["a"]/G).floor().unique_fmpz())) if not auxiliary else max(late)
    mask, nu, charge = (fields[k] for k in ("mask", "nu", "charge"))
    f = mul(mask, [sum((x[a0-k][i]-x[b-k][i] for k in early), Z)/len(early) for i in range(n)])
    dual = mul(mask, K(mul(nu, K(f))))
    taper = [arb(sum(k < b-t for k in late))/len(late) for t in range(b)]
    O = [sum((taper[t]*C[t][i] for t in range(l, b)), Z) for i in range(n)]
    d = Q(O)
    for i in S:
        zero(O[i])
    assert arb(archived["charge"]).overlaps(charge)
    cutoff = U.max((8*(1+s["flat"])).sqrt()*s["norm"](s["W"])/arb(n).sqrt().sqrt())
    J = sorted({0} | {i for i, v in enumerate(s["W"]) if gt(v, cutoff)})
    assert J == archived["tests"]["bounded_W"]["J"]
    R = compression(Q, J, n)
    w = R(dual)
    old = dot(w, O)
    assert arb(archived["tests"]["bounded_W"]["compensated"]).overlaps(old)
    levels, depth_mass, lag_budget = lag_control(s, l, q)
    amplitude = G/arb(T).sqrt()
    layouts = {"level": [i for i in range(n) if i not in J and gt(abs(w[i]), amplitude)]}
    if n >= 20:
        i = max(range(1, n//2), key=lambda k: float(abs(w[k]).mid()))
        layouts["pair_control"] = sorted({i, n-i}-set(J))
    cases = {}
    for label, B in layouts.items():
        large = sorted(set(J) | set(B))
        direct = compression(Q, large, n)(dual)
        nested = compression(R, B, n)(dual)
        for diff in sub(direct, nested):
            zero(diff)
        for i in large:
            zero(direct[i])
        diff = sub(w, direct)
        net = dot(direct, O)
        correction = dot(diff, d)
        raw = sum((w[i]*O[i] for i in B), Z)
        off = sum((diff[i]*O[i] for i in range(n) if i not in large), Z)
        zero(old-net-correction)
        zero(correction-raw-off)
        pos, neg, cut_pos, cut_neg = [Z]*4
        for i, wi in enumerate(direct):
            if i in large or i in S or wi.is_zero():
                continue
            pos_w, neg_w = wi.max(Z), (-wi).max(Z)
            level = s["theta"]*U.min(abs(wi)/amplitude)
            for t in range(l, b):
                mass = taper[t]*C[t][i]
                if mass.is_zero():
                    continue
                if gt(levels[t][i], level):
                    cut_pos += pos_w*mass
                    cut_neg += neg_w*mass
                else:
                    pos += pos_w*mass
                    neg += neg_w*mass
        zero(net-(pos-neg)-(cut_pos-cut_neg))
        finite_bound = amplitude.max(max(map(abs, direct)))*depth_mass/s["theta"]
        gross = cut_pos+cut_neg
        assert gross <= finite_bound or (finite_bound-gross).contains(0) and abs(finite_bound-gross) < TOL
        zero(old-charge-(pos-neg-charge)-correction-cut_pos+cut_neg)
        cases[label] = dict(B=B, old_sup=dec(max(map(abs, w))), new_sup=dec(max(map(abs, direct))),
                            correction=dec(correction), raw=dec(raw), complement=dec(off),
                            kept_pos=dec(pos), kept_neg=dec(neg), cut_pos=dec(cut_pos),
                            cut_neg=dec(cut_neg), finite_bound=dec(finite_bound))
    return dict(l=l, blocks=[early, late], depth_radius=q, occupation_depth=dec(depth_mass),
                lag_bound=dec(lag_budget), old=dec(old), charge=dec(charge), cases=cases)


def main():
    ctx.prec = 1024
    bind()
    def module(num):
        return run_path(str(next(HERE.glob(f"paley-{num}-*-check.py"))))
    r279, r280, r281, r282, r283 = map(module, range(279, 284))
    base = r283["bind"]()
    r282["verify_inputs"]()
    build = r279["setup"]()
    archived = (HERE / "paley-284-signed-lag-two-shift-interval.jsonl").read_text()
    for src, ref in zip(map(json.loads, base.splitlines()), map(json.loads, archived.splitlines()), strict=True):
        p, eta, M = (src[k] for k in ("p", "eta", "M"))
        assert (p, eta, M) == tuple(ref[k] for k in ("p", "eta", "M"))
        T = next(t for t in range(1, p) if t**3 >= (p-1)//2)
        s = build(dict(p=p, eta=eta, T=T))
        fields = r281["returned_fields"](r283["control"], ["mask", "nu", "charge"],
                                         s, M, src, r282, r281, r279["stages"], r280)
        result = dict(p=p, eta=eta, M=M, main=check_timing(s, fields, ref, False))
        if "auxiliary_blocks" in ref:
            result["auxiliary"] = check_timing(s, fields, ref["auxiliary_blocks"], True)
        print(json.dumps(result, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
