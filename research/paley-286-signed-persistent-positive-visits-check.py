"""Outward checks of local signed pairing on the frozen R285 finite controls."""
import json
import re
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

from flint import arb, ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ZERO, ONE = arb(0), arb(1)


def bind():
    stem = ROOT / "coordination/missions/round-286/signed-persistent-positive-visits"
    parts = []
    for suffix, digest in [
        (".md", "0cd6bb49b7bf3f16c92bcc84856d33e2f8a2aada0aedd6b8d3bca315bae60b47"),
        (".brief.md", "5a9d688b4cba06e04f34a7eb0f7614bd82f8d1a4e576cde9b3a167c61fcf4faa"),
    ]:
        data = stem.with_suffix(suffix).read_bytes()
        assert sha256(data).hexdigest() == digest
        parts.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(parts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", parts[0]).groups())
    assert len(refs) == len(dict(refs)) == 24
    for path, digest in refs:
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path


def zero(x):
    assert x.contains(0) and abs(x) < arb("1e-50"), x


def upper(x, bound):
    if not x <= bound:
        zero(x-bound)


def pretty(x):
    assert x.rad() < arb("1e-50"), x
    return x.str(16)


def run_direction(p, g):
    n = (p-1)//2
    length = (p**9).bit_length()-1
    length //= 20
    # Finite p need not yet have a primitive run of the asymptotic length.
    for degree in range(length, 0, -1):
        for k in range(1, n):
            if gcd(k, n) == 1 and all(pow(1-pow(g, 2*k*h, p), n, p) == 1
                                      for h in range(1, degree+1)):
                return k, degree
    raise AssertionError("No primitive positive direction in this finite input")


def mass_intervals(row, order):
    intervals = {}
    total = ZERO
    for i in order:
        if not row[i].is_zero():
            end = total+row[i]
            intervals[i] = (total, end)
            total = end
    return intervals


def plan(p, g, w, heights, gross, charge, method):
    n = len(w)
    k, degree = run_direction(p, g)
    # Reflection partners have identical heights on these even controls. Use their
    # common representative midpoint so that an exact reflected tie uses site order.
    for i in range(n):
        zero(heights[i]-heights[-i % n])
    order = sorted(range(n), key=lambda i: (-heights[min(i, -i % n)].mid(), i))
    for i, j in zip(order, order[1:]):
        if j != -i % n:
            upper(heights[j], heights[i])
    count = 6*(degree+1)
    c = (ONE/6).cos_pi()
    denom = (1/c).chebyshev_t(degree)

    def window(delta):
        amplitude = ((arb(delta)/(n*count)).cos_pi()/c).chebyshev_t(degree)/denom
        return amplitude**2

    normalizer = sum((window(b*n) for b in range(count)), ZERO)
    upper(arb(count)/(degree+1), normalizer)
    signed = [[wi.max(ZERO) for wi in w], [(-wi).max(ZERO) for wi in w]]
    u, v = signed
    mass = sum(u, ZERO)
    zero(mass-sum(v, ZERO))
    marg = [[ZERO]*n for _ in range(2)]
    near_pos = near_neg = shared = far = far_abs = far_mass = far_cap = ZERO
    far_uncanceled = ZERO
    for b in range(count):
        delta = [(b*n-count*k*i) % (n*count) for i in range(n)]
        local = [6*min(d, n*count-d) <= n*count for d in delta]
        weights = [window(d)/normalizer for d in delta]
        left, right = [[ri*wi for ri, wi in zip(weights, row, strict=True)] for row in signed]
        m = sum(left, ZERO)
        zero(m-sum(right, ZERO))
        if m.is_zero():
            continue
        assert m > 0
        far_cap += sum((left[i]+right[i] for i in range(n) if not local[i]), ZERO)
        if method == "sorted":
            left_intervals = mass_intervals(left, order)
            right_intervals = mass_intervals(right, order)
        for i, left_i in enumerate(left):
            if left_i.is_zero():
                continue
            for j, right_j in enumerate(right):
                if right_j.is_zero():
                    continue
                if method == "sorted":
                    a, b1 = left_intervals[i]
                    c1, d = right_intervals[j]
                    weight = (b1.min(d)-a.max(c1)).max(ZERO)
                else:
                    weight = left_i*right_j/m
                marg[0][i] += weight
                marg[1][j] += weight
                diff = heights[i]-heights[j]
                if local[i] and local[j]:
                    distance = (k*(i-j)) % n
                    assert 3*min(distance, n-distance) <= n
                    near_pos += weight*diff.max(ZERO)
                    near_neg += weight*(-diff).max(ZERO)
                    shared += weight*heights[i].min(heights[j])
                else:
                    far += weight*diff
                    far_abs += weight*abs(diff)
                    far_mass += weight
                    far_uncanceled += weight*(heights[i]+heights[j])
    for row, expected in zip(marg, signed, strict=True):
        for actual, original in zip(row, expected, strict=True):
            zero(actual-original)
    tau = arb(4*(degree+1))/3**degree
    upper(far_cap, 2*mass*tau)
    upper(far_mass, far_cap)
    upper(far_abs, far_mass*max(heights))
    full = gross[0]-gross[1]
    zero(full-charge-(near_pos-near_neg-charge)-far)
    zero(sum(gross)-near_pos-near_neg-2*shared-far_uncanceled)
    return dict(method=method, k=k, degree=degree, centers=count, charge=pretty(charge),
                full=pretty(full), near_positive=pretty(near_pos), near_negative=pretty(near_neg),
                near_common_each_sign=pretty(shared), far=pretty(far),
                far_absolute=pretty(far_abs), far_mass=pretty(far_mass))


def adaptive_plan(p, g, steps, w, heights, persistent, gross, charge):
    n = len(w)
    degree = isqrt(p.bit_length()-1)
    count = 2*degree+1
    signed = [[(sgn*wi).max(ZERO) for wi in w] for sgn in (1, -1)]
    mass = sum(signed[0], ZERO)
    assert mass > 0
    zero(mass-sum(signed[1], ZERO))
    prob = [[wi/mass for wi in row] for row in signed]
    candidates = {}
    for k in range(1, n):
        if gcd(k, n) != 1 or any(pow(1-pow(g, 2*k*j, p), n, p) != 1 for j in range(1, degree+1)):
            continue
        order = sorted(range(n), key=lambda i: k*i % n)
        discrepancy = ZERO
        for row in prob:
            prefix = ZERO
            for h, i in enumerate(order, 1):
                prefix += row[i]
                discrepancy = discrepancy.max(abs(prefix-arb(h)/n))
        candidates[k] = discrepancy
    k = min(candidates, key=lambda k: candidates[k].mid())
    delta = candidates[k]
    for other in candidates.values():
        upper(delta, other+ONE/n)
    order = sorted(range(n), key=lambda i: k*i % n)
    height_order = sorted(range(n), key=lambda i: (-heights[min(i, -i % n)].mid(), i))
    for i, j in zip(height_order, height_order[1:]):
        upper(heights[j], heights[i])
    width = (delta+ONE/n)/count
    bins = count*n
    marginals = [[ZERO]*n for _ in range(2)]
    up = down = common = persistent_up = other_up = ZERO
    longest = 0
    positive_layers = [ZERO]*n
    negative_layers = [ZERO]*n
    for b in range(count):
        window = []
        for i in range(n):
            phase = 2*(arb(k*i)/n-arb(b)/count)
            fejer = ONE+2*sum(((1-arb(h)/(degree+1))*(h*phase).cos_pi()
                               for h in range(1, degree+1)), ZERO)
            window.append((1+fejer)/(2*count))
        weights = [[v*r for v, r in zip(row, window, strict=True)] for row in prob]
        zero(sum(weights[0], ZERO)-sum(weights[1], ZERO))
        source = [mass_intervals(row, order) for row in weights]
        E = ZERO
        for row in weights:
            error = ZERO
            for i in order:
                error += row[i]-window[i]/n
                E = E.max(abs(error))
        upper(E, delta*((degree+2)/arb(2)+arb.pi()*degree*(degree+1))/count)
        for bidx in range(bins):
            lo, hi = bidx*width, (bidx+1)*width
            if lo > sum(weights[0], ZERO):
                break
            rows = []
            for intervals in source:
                pieces = [ZERO]*n
                for i, (start, end) in intervals.items():
                    pieces[i] = (end.min(hi)-start.max(lo)).max(ZERO)
                rows.append(pieces)
            zero(sum(rows[0], ZERO)-sum(rows[1], ZERO))
            # Layer integration gives an independent check of both uncanceled signs.
            prefix = layer_up = layer_down = ZERO
            for index, i in enumerate(height_order):
                prefix += rows[0][i]-rows[1][i]
                below = heights[height_order[index+1]] if index+1 < n else ZERO
                dy = heights[i]-below
                positive_layers[index] += mass*prefix.max(ZERO)
                negative_layers[index] += mass*(-prefix).max(ZERO)
                layer_up += dy*prefix.max(ZERO)
                layer_down += dy*(-prefix).max(ZERO)
            left, right = [mass_intervals(row, height_order) for row in rows]
            local_up = local_down = ZERO
            for i, (a0, a1) in left.items():
                for j, (b0, b1) in right.items():
                    weight = mass*(b1.min(a1)-b0.max(a0)).max(ZERO)
                    if weight.is_zero():
                        continue
                    distance = abs((k*i % n)-(k*j % n))
                    upper(arb(distance)/n, ONE/n+4*count*E+2*(delta+ONE/n))
                    if weight > 0:
                        longest = max(longest, distance)
                    marginals[0][i] += weight
                    marginals[1][j] += weight
                    diff = heights[i]-heights[j]
                    local_up += weight*diff.max(ZERO)
                    local_down += weight*(-diff).max(ZERO)
                    common += weight*heights[i].min(heights[j])
                    persistent_up += weight*(persistent[i]-heights[j]).max(ZERO)
                    spare = (heights[j]-persistent[i]).max(ZERO)
                    other_up += weight*(heights[i]-persistent[i]-spare).max(ZERO)
            zero(local_up-mass*layer_up)
            zero(local_down-mass*layer_down)
            up += local_up
            down += local_down
    for row, expected in zip(marginals, signed, strict=True):
        for value, original in zip(row, expected, strict=True):
            zero(value-original)
    zero(sum(gross)-2*common-up-down)
    zero(up-persistent_up-other_up)
    zero(up-down-charge-(gross[0]-gross[1]-charge))
    prefix_bound = delta*((degree+2)/arb(2)+arb.pi()*degree*(degree+1))/count
    radius = int((1+n*(4*count*prefix_bound+2*(delta+ONE/n))).ceil().unique_fmpz())
    boundary_bound = 1+2*mass*((2*radius+2)*ONE/n+2*delta)
    threshold = arb(steps).sqrt().sqrt()/arb(2+steps).log()**2
    floor_height = ONE/n
    simple_up = simple_down = hard_up = hard_down = ZERO
    active = [False]*n
    for index, i in enumerate(height_order):
        active[k*i % n] = True
        runs = sum(state and not active[r-1] for r, state in enumerate(active))
        below = heights[height_order[index+1]] if index+1 < n else ZERO
        dy = (heights[i]-below).max(ZERO)
        lp, lm = positive_layers[index], negative_layers[index]
        cost = mass.min(runs*boundary_bound)
        upper(lp+lm, cost)
        if runs:
            cut = threshold/cost-floor_height
            easy = (heights[i].min(cut)-below).max(ZERO)
        else:
            easy = dy
        simple_up += easy*lp
        simple_down += easy*lm
        hard_up += (dy-easy)*lp
        hard_down += (dy-easy)*lm
    zero(up-simple_up-hard_up)
    zero(down-simple_down-hard_down)
    upper(simple_up+simple_down, threshold*(1+max(heights)/floor_height).log())
    zero(hard_up-hard_down-charge+(simple_up-simple_down)-(gross[0]-gross[1]-charge))
    return dict(method="adaptive_bins", k=k, degree=degree, centers=count, units=len(candidates),
                discrepancy=pretty(delta), max_confirmed_rank_distance=longest, up=pretty(up),
                hard_up=pretty(hard_up), hard_down=pretty(hard_down),
                simple_up=pretty(simple_up), simple_down=pretty(simple_down),
                down=pretty(down), common_each_sign=pretty(common), persistent_up=pretty(persistent_up),
                other_up=pretty(other_up), charge=pretty(charge), full=pretty(gross[0]-gross[1]))


def main():
    ctx.prec = 1024
    bind()
    def module(number):
        return run_path(str(next(HERE.glob(f"paley-{number}-*-check.py"))))
    r279, r280, r281, r282, r283, r285 = map(module, (279, 280, 281, 282, 283, 285))
    generator = module(274)["generator"]
    base = list(map(json.loads, r283["bind"]().splitlines()))
    r282["verify_inputs"]()
    r285["bind"]()
    build = r279["setup"]()
    def archive(number):
        return list(map(json.loads, next(HERE.glob(f"paley-{number}-*-interval.jsonl")).read_text().splitlines()))
    for src, timing, prior in zip(base, archive(284), archive(285), strict=True):
        p, eta, M = (src[key] for key in ("p", "eta", "M"))
        if (p, eta, M) not in {(53, "119/1000", 4), (97, "1/200", 2), (181, "119/1000", 2)}:
            continue
        T = next(t for t in range(1, p) if t**3 >= (p-1)//2)
        s = build(dict(p=p, eta=eta, T=T))
        read = r281["returned_fields"]
        fields = read(r283["control"], ["mask", "nu", "charge"], s, M, src, r282, r281, r279["stages"], r280)
        for key in (["main", "auxiliary"] if "auxiliary" in prior else ["main"]):
            timing_row = timing if key == "main" else timing["auxiliary_blocks"]
            data = read(r285["check_timing"], ["J", "dual", "levels", "amplitude", "taper", "l"],
                        s, fields, timing_row, key == "auxiliary")
            for label, old in prior[key]["cases"].items():
                sites = sorted(set(data["J"]) | set(old["B"]))
                w = r285["compression"](s["minus"], sites, s["n"])(data["dual"])
                heights = [ZERO]*s["n"]
                persistent = [ZERO]*s["n"]
                for i, wi in enumerate(w):
                    if i in sites or i in s["S"]:
                        continue
                    threshold = s["theta"]*ONE.min(abs(wi)/data["amplitude"])
                    for t in range(data["l"], s["b"]):
                        contribution = data["taper"][t]*s["cold"][t][i]
                        if contribution.is_zero():
                            continue
                        if not s["gt"](data["levels"][t][i], threshold):
                            heights[i] += contribution
                            depth = data["levels"][t][i]
                            if depth.is_zero():
                                persistent[i] += contribution
                            else:
                                assert depth > 0
                gross = [sum(((sgn*wi).max(ZERO)*height for wi, height in zip(w, heights, strict=True)), ZERO)
                         for sgn in (1, -1)]
                assert all(value.overlaps(arb(old[name])) for value, name in zip(gross, ["kept_pos", "kept_neg"]))
                for method in ("product", "sorted"):
                    result = plan(p, generator(p), w, heights, gross, fields["charge"], method)
                    print(json.dumps(dict(p=p, eta=eta, M=M, timing=key, cut=label, **result),
                                     sort_keys=True), flush=True)
                result = adaptive_plan(p, generator(p), T, w, heights, persistent, gross, fields["charge"])
                print(json.dumps(dict(p=p, eta=eta, M=M, timing=key, cut=label, **result),
                                 sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
