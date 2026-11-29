"""Outward selector increments and the finite signed localization error for R279."""
import json
import re
from hashlib import sha256
from pathlib import Path
from runpy import run_path

from flint import arb, ctx

RESEARCH = Path(__file__).resolve().parent
ROOT = RESEARCH.parent
ZERO, ONE = arb(0), arb(1)


def checked(path, digest):
    data = path.read_bytes()
    assert sha256(data).hexdigest() == digest, path
    return data.decode()


def setup():
    missions = ROOT / "coordination/missions/round-279"
    stem = "signed-retention-rate-gap"
    mission = checked(missions / (stem + ".md"),
                      "fa1ecfec9c8d36c9e5d5bd941b269a409631e1fe212be2085a485b7930dbdd4f")
    brief = checked(missions / (stem + ".brief.md"),
                    "9e5e857d10eca8487e7b7efcf53ecd468c096a0cb3e944d5104e8e24af05a542")
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission + "\n" + brief, re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
    assert len(refs) == len(dict(refs)) == 18
    for name, digest in refs:
        checked(ROOT / name, digest)

    # Use the pinned R278 constructor through its last physical depth assignment.
    # Only the in-memory copy returns the fields for new row observables.
    path = RESEARCH / "paley-278-signed-endpoint-shallow-hinge-check.py"
    code = checked(path, dict(refs)[str(path.relative_to(ROOT))])
    marker = "    results = []\n    for M in (2, 1):"
    assert code.count(marker) == 1
    ns = {"__file__": str(path), "__name__": "r278_physical_inputs"}
    exec(compile(code.split(marker)[0] + "    return locals()\n", str(path), "exec"), ns)
    ns["bind"]()
    old = run_path(str(RESEARCH / "paley-275-signed-middle-height-pairing-check.py"))
    base = run_path(str(RESEARCH / "paley-276-signed-depth-band-comparison-check.py"))
    gen = run_path(str(RESEARCH / "paley-274-signed-real-mark-warm-ledger-check.py"))["generator"]
    args = (base["orbit"], base["col_mean"], gen, old["water_level"], old["greater"],
            old["dot"], old["close"], base["dec"])
    return lambda row: ns["control"](row, *args)


def stages(s, M, archived=None):
    gt, close, dec = (s[key] for key in ("gt", "close", "dec"))
    F, W, U, u2 = (s[key] for key in ("F", "W", "U", "u2"))
    T, n, G, theta, v = (s[key] for key in ("T", "n", "G", "theta", "v"))
    h0 = ONE / (M**3*T)
    cap = ONE - ONE/(2*arb(M).sqrt())
    base = [f/d if gt(abs(f), h0) else ZERO for f, d in zip(F, s["diff"])]
    lost = [gt(w, G**3*abs(f)) for w, f in zip(W, F)]
    timed = [ZERO if bad else z for z, bad in zip(base, lost)]
    pool = [not gt(w, M**3*abs(u)) for w, u in zip(W, U)]
    exception = [pool[j] and lost[j] and gt(base[j], ONE/G) and gt(U[j], ZERO)
                 and gt(u2[j], ZERO) and not gt(u2[j], M*s["t1"])
                 and not gt(s["neg"][s["a"]][j], M**3*u2[j]/G**2)
                 for j in range(n)]
    centers, signed, loss = [ZERO]*3, [ZERO]*3, [ZERO]*2
    y = [ZERO]*n
    c = threshold = debit = matched = residual = localized = exceptional = ZERO
    time_error = depth_error = local_error = rectangle = rectangle_error = ZERO
    signed_cut = defect = exceptional_debit = deep_allowance = ZERO
    K, dot = s["K"], s["dot"]
    KB = K(s["B"])
    for power, sites in sorted(s["blocks"].items()):
        R = 2**power*theta
        hR = h0.max(M**2/(T*arb(T).sqrt()*R**2))
        final = [ZERO if gt(abs(f), hR) else z for f, z in zip(F, timed)]
        block = [ZERO]*n
        for i in sites:
            block[i] = v[i]
        kw = K(block)
        y = [z + mask*k for z, mask, k in zip(y, final, kw)]
        deep = K([(ONE-t)*u for t, u in zip(final, u2)])
        for i in sites:
            depth = -s["x"][s["b"]][i]
            entries = [s["ker"][(i-j) % n] for j in range(n)]
            raw = [-k*d for k, d in zip(entries, s["field"])]
            deleted = [gt(depth*h, s["ell"]/T) for h in s["height"]]
            flux = [ZERO if cut else edge for edge, cut in zip(raw, deleted)]
            signed_cut += v[i]*sum((edge*m for edge, m, cut in zip(raw, final, deleted) if cut), ZERO)
            ap = [x.max(ZERO) for x in flux]
            nm = [(-x).max(ZERO) for x in flux]
            A, N = sum(ap, ZERO), sum(nm, ZERO)
            sigma = A-N
            fractions, scores, qs = [], [], []
            for k, mask in enumerate((base, timed, final)):
                p, neg = dot(ap, mask), dot(nm, mask)
                q = (p+neg)/(A+N) if gt(A+N, ZERO) else ZERO
                plus = p/A if gt(A, ZERO) else ONE
                minus = neg/N if gt(N, ZERO) else ONE
                center = p-neg-q*sigma
                if gt(A+N, ZERO):
                    close(center, 2*A*N/(A+N)*(plus-minus))
                centers[k] += v[i]*center
                signed[k] += v[i]*(p-neg)
                scores.append(p-neg)
                fractions.append(plus.min(minus))
                qs.append(q)
            for k in range(2):
                loss[k] += v[i]*(qs[k]-qs[k+1])*sigma
            charge, beta = theta-KB[i]+deep[i], s["beta"][i]
            t = fractions[-1].min(cap).min((charge+beta)/(theta+beta))
            rho = charge+beta-t*(theta+beta)
            selected_deep = sum((k*z*u for k, z, u, flag in zip(entries, base, u2, exception)
                                 if flag), ZERO)
            floor = theta-KB[i]-sum(abs(k)*(ONE-m)*u for k, m, u in zip(entries, final, u2))
            positive_deep = sum(k.max(ZERO)*(ONE-m)*u for k, m, u in zip(entries, final, u2))
            close(charge-floor, 2*positive_deep)
            assert selected_deep.max(ZERO) <= positive_deep + arb("1e-50")
            assert floor >= theta/4-arb("1e-50")
            rect_deep = ZERO if gt(depth, M*theta) else selected_deep
            exceptional_debit += v[i]*selected_deep
            rectangle += v[i]*rect_deep
            deep_allowance += v[i]*positive_deep
            defect += v[i]*t*(sigma-s["gap"][i]-theta-beta)
            c += v[i]**2*t
            debit += v[i]*rho
            threshold += v[i]*charge
            matched += v[i]*t*sigma
            original = scores[2]-t*sigma
            correction = -sum((f*z for f,z,flag in zip(flux,base,exception) if flag), ZERO)
            approx = sum((f*(z-t) for f,z,flag in zip(flux,base,pool) if flag), ZERO) + correction
            residual += v[i]*(original-rho)
            localized += v[i]*(approx-rho)
            exceptional += v[i]*correction
            local_error += v[i]*abs(original-approx)
            rectangle_error += v[i]*abs(original-approx+correction-rect_deep)
            time_error += v[i]*abs(scores[1]-scores[0]-correction)
            depth_error += v[i]*abs(scores[2]-scores[1])
    ret = dot(s["u0"], y)
    residual += ret
    localized += ret
    close(residual, signed[2]-matched-debit+ret)
    for k in range(2):
        close(centers[k+1]-centers[k], signed[k+1]-signed[k]+loss[k])
    J = -dot(s["field"], s["minus"](y))-s["V"]-threshold+ret
    lift = dot(s["field"], [z-k for z, k in zip(y, s["minus"](y))])
    close(J, c*s["H"]+residual+lift+signed_cut+defect)
    close((ONE-c)*J, residual+lift+signed_cut+defect+c*(s["H"]-J))
    if archived is not None:
        for name, val in dict(c=c, J=J, residual=residual, remaining_debit=debit,
                              lift=lift, edge_tail=signed_cut, row_defect=defect).items():
            assert arb(archived[name]).contains(val), name
    assert abs(localized-residual) <= local_error + arb("1e-50")
    return dict(M=M, C=[dec(x) for x in centers], W_center=dec(centers[1]-centers[0]),
                depth_center=dec(centers[2]-centers[1]), net=[dec(x) for x in signed],
                share_losses=[dec(x) for x in loss], W_raw=dec(signed[1]-signed[0]),
                depth_raw=dec(signed[2]-signed[1]), exception_sites=sum(exception),
                exception_flux=dec(exceptional), deep_slice=dec(exceptional_debit),
                positive_deep_allowance=dec(deep_allowance), occupation_sites=sum(pool),
                rectangle_field=dec(rectangle), rectangle_localized=dec(localized-exceptional+rectangle),
                absolute_rectangle_error=dec(rectangle_error),
                row_absolute_W_error=dec(time_error), row_absolute_depth=dec(depth_error),
                row_absolute_local_error=dec(local_error), c=dec(c), rho=dec(debit),
                shallow_return=dec(ret), residual=dec(residual), localized=dec(localized),
                normalized_positive=dec(residual.max(ZERO)/((ONE-c)*arb(T).sqrt().sqrt())))


if __name__ == "__main__":
    ctx.prec = 1024
    build = setup()
    rows = (RESEARCH / "paley-278-signed-endpoint-shallow-hinge-interval.jsonl").read_text()
    for saved in map(json.loads, rows.splitlines()):
        p = saved["p"]
        T = 1
        while T**3 < (p-1)//2:
            T += 1
        physical = build(dict(p=p, T=T, eta=saved["eta"]))
        result = [stages(physical, rec["M"], rec) for rec in saved["results"]]
        if (p, saved["eta"]) == (53, "119/1000"):
            assert arb(result[0]["W_center"]) < 0 and result[0]["M"] == 2
        if (p, saved["eta"]) == (2069, "1/200"):
            assert arb(result[0]["W_center"]) > 0 and result[0]["M"] == 2
        print(json.dumps(dict(p=p, eta=saved["eta"], T=T, sites=len(physical["S"]),
                              results=result), sort_keys=True), flush=True)

    # A further genuine input where the depth cutoff acts at M=1.
    physical = build(dict(p=53, T=3, eta="1/20"))
    result = stages(physical, 1)
    assert arb(result["row_absolute_depth"]) > 0
    print(json.dumps(dict(p=53, eta="1/20", T=3, sites=len(physical["S"]),
                          results=[result]), sort_keys=True), flush=True)
