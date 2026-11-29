"""Outward checks for the R284 temporal endpoints and forcing projection."""
import json
import re
from hashlib import sha256
from pathlib import Path
from runpy import run_path

from flint import acb, arb, arb_mat, ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def bind():
    stem = ROOT / "coordination/missions/round-284/signed-lag-two-shift"
    parts = []
    for suffix, digest in [
        (".md", "65e49f0faab151640c4c65f413d538f6c6bc11e1333c6eb8dffa4a9ec9ab4908"),
        (".brief.md", "d349d25de9d906c6fbae111de2f1f0c3dc5e89ca037ac8b8206382b9be057a98"),
    ]:
        data = stem.with_suffix(suffix).read_bytes()
        assert sha256(data).hexdigest() == digest
        parts.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(parts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", parts[0]).groups())
    assert len(set(refs)) == len(dict(refs)) == 19
    for name, digest in refs:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name


def zero(y):
    assert y.contains(0) and abs(y) < TOL, y


def subtract(left, right):
    return [x-y for x, y in zip(left, right, strict=True)]


def multiply(left, right):
    return [x*y for x, y in zip(left, right, strict=True)]


def kept(s, nu, f, h):
    n, T, symbol = (s[k] for k in ("n", "T", "symbol"))
    r = int((T*arb(T).sqrt()/s["G"]).floor().unique_fmpz())
    allowed = [d for d in range(n) if min(d, n-d) > r]
    wh = acb.dft(nu)
    bh = {d: acb.dft([v*h[(i+d) % n] for i, v in enumerate(f)]) for d in allowed}
    result = acb(0)
    for t in allowed:
        kernel = acb.dft([v*symbol[(k+t) % n] for k, v in enumerate(symbol)])
        result += wh[t]*sum((bh[d][t].conjugate()*kernel[d] for d in allowed), acb(0))/n**2
    zero(result.imag)
    return result.real


def run_row(s, mask, nu, charge, *, multi=False):
    n, a0, b, x, cold, minus, K, dot, W, gt, dec = (
        s[k] for k in ("n", "a", "b", "x", "cold", "minus", "K", "dot", "W", "gt", "dec"))
    # The archived prefixes have a0 <= 2. Include x_0 explicitly when reached.
    if multi:
        assert s["p"] == 181
        a0, early, late = 9, [1, 2], [6, 7, 8]
    else:
        early, late = [1], [min(2, a0)]

    def average(block, make):
        rows = [make(k) for k in block]
        return [sum(values, ZERO)/len(rows) for values in zip(*rows, strict=True)]

    f, h = [multiply(mask, average(block, lambda k: subtract(x[a0-k], x[b-k])))
            for block in (early, late)]
    dual = multiply(mask, K(multiply(nu, K(f))))
    mixed = dot(multiply(nu, K(f)), K(h))
    value_kept = kept(s, nu, f, h)

    def occupation(start, stop):
        return [sum((cold[t][i] for t in range(start, stop)), ZERO) for i in range(n)]

    def positive_boundary(time):
        if not time:
            return [ZERO]*n
        prev = cold[time-1]
        mean = sum(prev, ZERO)/n
        return [(v-mean+image)/2 for v, image in zip(prev, K(prev))]

    assert a0+1 <= b-max(late)
    interior = average(late, lambda k: occupation(a0+1, b-k))
    prefix = minus(average(late, lambda k: occupation(a0-k, a0+1)))
    boundary = average(late, lambda k: subtract(positive_boundary(a0-k), positive_boundary(b-k)))
    early_interior = average(early, lambda k: occupation(a0+1, b-k))
    projected = minus(interior)
    for i, value in enumerate(average(late, lambda k: subtract(x[a0-k], x[b-k]))):
        zero(value-projected[i]-prefix[i]-boundary[i])
    terminal_difference = subtract(average(late, lambda k: x[b-k]), average(early, lambda k: x[b-k]))
    for diff in subtract(minus(subtract(early_interior, interior)), minus(terminal_difference)):
        zero(diff)
    for value in subtract(early_interior, interior):
        assert value >= 0 or value.contains(0) and abs(value) < TOL
    for i in s["S"]:
        zero(interior[i])
    prefix_score, boundary_score, full = [dot(dual, v) for v in (prefix, boundary, projected)]
    zero(mixed-full-prefix_score-boundary_score)
    cutoff = ONE.max((8*(1+s["flat"])).sqrt()*s["norm"](W)/arb(n).sqrt().sqrt())
    groups = {"bounded_W": sorted({0} | {i for i in range(n) if gt(W[i], cutoff)})}
    if n >= 20:
        # An additional finite compression with off-mark columns; keep ties under reflection.
        largest = max(range(1, n//2), key=lambda i: float(W[i].mid()))
        groups["three_sites"] = sorted({0, largest, n-largest})
    rows = {}
    for label, J in groups.items():
        cols = [minus([ONE if i == j else ZERO for i in range(n)]) for j in J]
        gram = arb_mat([[col[i] for col in cols] for i in J])
        def split(projected_row):
            coeff = gram.solve(arb_mat([[projected_row[i]] for i in J]))
            component = [sum((col[i]*coeff[k, 0] for k, col in enumerate(cols)), ZERO)
                         for i in range(n)]
            return component, subtract(projected_row, component)

        projected_dual = minus(dual)
        correction, test = split(projected_dual)
        for i in J:
            zero(test[i])
        for diff in subtract(test, minus(test)):
            zero(diff)
        outside = [ZERO if i in J else value for i, value in enumerate(interior)]
        inside = subtract(interior, outside)
        net = dot(test, outside)
        naive = dot(minus(dual), outside)
        removed = dot(correction, projected)
        zero(full-net-removed)
        zero(full-naive-dot(minus(dual), inside))
        # Charge is the full inherited receiver charge on every comparison.
        zero(value_kept-charge-(net-charge) -
             (removed+prefix_score+boundary_score+value_kept-mixed))
        pos = dot([t.max(ZERO) for t in test], outside)
        neg = dot([(-t).max(ZERO) for t in test], outside)
        zero(net-pos+neg)
        fields = []
        for source in (early_interior, interior):
            bulk = [ZERO if i in J or i in s["S"] else value for i, value in enumerate(source)]
            _, whole_proj = split(minus(source))
            _, bulk_proj = split(minus(bulk))
            for diff in subtract(whole_proj, bulk_proj):
                zero(diff)
            fields.append(K(multiply(mask, bulk_proj)))
        left, right = fields
        mean = [(l+r)/2 for l, r in zip(left, right)]
        difference = subtract(left, right)
        both = dot(multiply(nu, left), right)
        savings = dot(multiply(nu, difference), difference)/4
        zero(dot(multiply(nu, mean), mean)-both-savings)
        zero(net-dot(multiply(nu, K(f)), right))
        rows[label] = dict(J=J, both_blocks=dec(both), polarization_debit=dec(savings),
                           compensated=dec(net), raw_omission=dec(naive),
                           removed=dec(removed), positive=dec(pos), negative=dec(neg))
    return dict(prefix_time=a0, lags=[early, late], charge=dec(charge), mixed=dec(mixed), kept=dec(value_kept),
                boundary=dec(boundary_score), prefix=dec(prefix_score), interior=dec(full),
                W_cutoff=dec(cutoff), tests=rows)


def main():
    ctx.prec = 1024
    bind()
    r283 = run_path(str(HERE / "paley-283-signed-priced-donor-pairs-check.py"))
    records = r283["bind"]()
    r282 = run_path(str(HERE / "paley-282-signed-retained-displacements-check.py"))
    r282["verify_inputs"]()
    r281 = run_path(str(HERE / "paley-281-signed-even-bottom-overlap-check.py"))
    r280 = run_path(str(HERE / "paley-280-signed-common-mask-payment-check.py"))
    r279 = run_path(str(HERE / "paley-279-signed-retention-rate-gap-check.py"))
    build = r279["setup"]()
    for row in map(json.loads, records.splitlines()):
        p, eta, M = (row[k] for k in ("p", "eta", "M"))
        T = 1
        while T**3 < (p-1)//2:
            T += 1
        s = build(dict(p=p, eta=eta, T=T))
        fields = r281["returned_fields"](r283["control"], ["mask", "nu", "charge"],
                                         s, M, row, r282, r281, r279["stages"], r280)
        out = dict(p=p, eta=eta, M=M, **run_row(s, **fields))
        if p == 181:
            out["auxiliary_blocks"] = run_row(s, **fields, multi=True)
        print(json.dumps(out, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
