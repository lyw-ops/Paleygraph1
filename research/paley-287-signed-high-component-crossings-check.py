"""Replay the R286 interval archive and test residue-class cuts on its original hard levels."""
import io
import json
import re
import sys
from collections import Counter
from contextlib import redirect_stdout
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

from flint import arb, ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ZERO, ONE = arb(0), arb(1)


def bind():
    stem = ROOT / "coordination/missions/round-287/signed-high-component-crossings"
    parts = []
    for suffix, digest in [
        (".md", "d2cc29d3d41579346a3333f7b48400e47d8fd73b9db4969847d23d088dac0bcc"),
        (".brief.md", "b7c57b1163e519149f9018acab5d53a49ada9260d91be5909034a8680b2609eb"),
    ]:
        data = stem.with_suffix(suffix).read_bytes()
        assert sha256(data).hexdigest() == digest
        parts.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(parts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", parts[0]).groups())
    assert len(refs) == len(dict(refs)) == 25
    for path, digest in refs:
        assert sha256((ROOT / path).read_bytes()).hexdigest() == digest, path


def replay():
    """Observe normal returns from the pinned adaptive constructor. Preserve its archived order."""
    old = run_path(str(HERE / "paley-286-signed-persistent-positive-visits-check.py"))
    snapshots = []
    wanted = ("p", "n", "g", "steps", "w", "heights", "charge", "mass", "k", "candidates",
              "height_order", "threshold", "boundary_bound", "positive_layers", "negative_layers")

    def observe(frame, event, result):
        if frame.f_code is old["adaptive_plan"].__code__ and event == "return" and result is not None:
            snapshots.append({key: frame.f_locals[key] for key in wanted})

    buffer = io.StringIO()
    previous = sys.getprofile()
    try:
        sys.setprofile(observe)
        with redirect_stdout(buffer):
            old["main"]()
    finally:
        sys.setprofile(previous)
    archive = (HERE / "paley-286-signed-persistent-positive-visits-interval.jsonl").read_bytes()
    assert buffer.getvalue().encode() == archive
    rows = [row for row in map(json.loads, archive.splitlines()) if row["method"] == "adaptive_bins"]
    return old, zip(snapshots, rows, strict=True)


def fibers(w, d, u):
    n = len(w)
    m = n // d
    result = []
    for c in range(d):
        sites = [c + d*j for j in sorted(range(m), key=lambda j: (u*j) % m)]
        total = sum((w[i] for i in sites), ZERO)
        prefix = low = high = ZERO
        for i in sites:
            prefix += w[i] - total/m
            low, high = low.min(prefix), high.max(prefix)
        result.append((sites, total, high-low))
    return result


def count_frequency_fibers(n, units):
    """Check all quotient maps in the second-moment proof, including nonunit frequencies."""
    cases = 0
    for d in range(1, n+1):
        if n % d:
            continue
        m = n//d
        for t in range(1, m):
            bound = d*gcd(t, m)
            lifts = Counter((u*t) % m for u in range(n))
            assert set(lifts.values()) == {bound}
            restricted = Counter((u*t) % m for u in units)
            assert all(count <= lifts[image] for image, count in restricted.items())
            cases += 1
    return cases


def count_runs(sites, active):
    return sum(i in active and sites[j-1] not in active for j, i in enumerate(sites))


def check_pairs(state, widths, expected, old):
    """Integrate each of the three new level sets on every original bin match."""
    n, w, k, mass = (state[key] for key in ("n", "w", "k", "mass"))
    degree = isqrt(state["p"].bit_length()-1)
    count = 2*degree+1
    delta = state["candidates"][k]
    bin_width = (delta+ONE/n)/count
    coordinate = sorted(range(n), key=lambda i: (k*i) % n)
    height_order = state["height_order"]
    transforms = [[ZERO]*n for _ in range(3)]
    for block in range(3):
        total = ZERO
        for i, lengths in reversed(list(zip(height_order, widths, strict=True))):
            total += lengths[block]
            transforms[block][i] = total
    visit = [[ZERO, ZERO] for _ in range(3)]
    marginals = [[ZERO]*n for _ in range(2)]
    for center in range(count):
        window = []
        for i in range(n):
            phase = 2*(arb(k*i)/n-arb(center)/count)
            kernel = ONE+2*sum(((1-arb(h)/(degree+1))*(h*phase).cos_pi()
                                for h in range(1, degree+1)), ZERO)
            window.append((1+kernel)/(2*count))
        rows = [[weight*(sgn*wi).max(ZERO)/mass for weight, wi in zip(window, w, strict=True)]
                for sgn in (1, -1)]
        site_intervals = [old["mass_intervals"](row, coordinate) for row in rows]
        endpoint = sum(rows[0], ZERO)
        for index in range(count*n):
            lo, hi = index*bin_width, (index+1)*bin_width
            if lo > endpoint:
                break
            pieces = []
            for intervals in site_intervals:
                row = [ZERO]*n
                for i, (start, end) in intervals.items():
                    row[i] = (hi.min(end)-lo.max(start)).max(ZERO)
                pieces.append(old["mass_intervals"](row, height_order))
            for i, (a, b) in pieces[0].items():
                for j, (c, d) in pieces[1].items():
                    matched = mass*(b.min(d)-a.max(c)).max(ZERO)
                    if matched.is_zero():
                        continue
                    marginals[0][i] += matched
                    marginals[1][j] += matched
                    for block, heights in enumerate(transforms):
                        diff = heights[i]-heights[j]
                        visit[block][0] += matched*diff.max(ZERO)
                        visit[block][1] += matched*(-diff).max(ZERO)
    for marginal, sign in zip(marginals, (1, -1), strict=True):
        for observed, wi in zip(marginal, w, strict=True):
            old["zero"](observed-(sign*wi).max(ZERO))
    for block, targets in zip(visit, expected, strict=True):
        for value, target in zip(block, targets, strict=True):
            old["zero"](value-target)


def evaluate(state, row, old):
    zero, upper, pretty = (old[key] for key in ("zero", "upper", "pretty"))
    n, p, w, heights = (state[key] for key in ("n", "p", "w", "heights"))
    k, order, threshold = (state[key] for key in ("k", "height_order", "threshold"))
    divisors = [d for d in range(2, max(2, isqrt(state["steps"]))+1) if n % d == 0]
    frequency_cases = count_frequency_fibers(n, state["candidates"])
    options = {(d, u): fibers(w, d, u) for u in sorted(state["candidates"]) for d in divisors}
    # The analytic bound holds simultaneously over the candidate orders and levels.
    # Verify the genuine parity packet for the original adaptive unit.
    degree = isqrt(p.bit_length()-1)
    for h in range(1, degree//2+1):
        for xi in (h*k, h*k+n//2):
            assert pow(1-pow(state["g"], 2*xi, p), n, p) == 1
            for trig in ("cos_pi", "sin_pi"):
                zero(sum((wi*getattr(2*arb(xi*i)/n, trig)() for i, wi in enumerate(w)), ZERO))
    negative = [xi for xi in range(1, n) if pow(1-pow(state["g"], 2*xi, p), n, p) == p-1]
    angles = [(2*arb(j)/n).cos_pi() for j in range(n)]
    sines = [(2*arb(j)/n).sin_pi() for j in range(n)]
    coeff = {xi: (ZERO, ZERO) for xi in negative}
    norm = sum((wi*wi for wi in w), ZERO).sqrt()
    cap = ZERO
    for wi in w:
        cap = cap.max(abs(wi))
    if p % 8 == 1:
        zero(sum(w[::2], ZERO))
        zero(sum(w[1::2], ZERO))

    active = set()
    orig_up = orig_down = paid_up = paid_down = ZERO
    quotient = centered = left_up = left_down = width_paid = width_quotient = ZERO
    quotient_up = quotient_down = ZERO
    geom_paid = size_paid = ZERO
    h0 = ONE/n
    widths = []
    orig_sites = sorted(range(n), key=lambda i: k*i % n)
    for j, i in enumerate(order):
        active.add(i)
        for xi in negative:
            re, im = coeff[xi]
            angle = (xi*i) % n
            coeff[xi] = re+angles[angle], im-sines[angle]
        energies = {d: sum((re*re+im*im for xi, (re, im) in coeff.items()
                            if (d*xi) % n), ZERO)/n for d in divisors}
        top = heights[i]
        bot = heights[order[j+1]] if j+1 < n else ZERO
        above = sum((w[a] for a in sorted(active)), ZERO)
        up, down = state["positive_layers"][j], state["negative_layers"][j]
        zero(above-(up-down))
        gross = state["mass"].min(state["boundary_bound"]*count_runs(orig_sites, active))
        if gross.is_zero():
            widths.append((ZERO, ZERO, ZERO))
            continue
        lower = bot.max(threshold/gross-h0)
        width = (top-lower).max(ZERO)
        orig_up += width*up
        orig_down += width*down
        small_side = min(len(active), n-len(active))
        cardinal = (cap*small_side).min(norm*arb(small_side).sqrt())
        upper(up+down, cardinal)
        entries = []
        for key, classes in options.items():
            bias = error = variance = ZERO
            for sites, total, osc in classes:
                density = arb(sum(i in active for i in sites))/len(sites)
                variance += len(sites)*density*(1-density)
                bias += total*density
                error += osc*count_runs(sites, active)
            energy = energies[key[0]]
            upper(energy, variance)
            root = energy.sqrt() if energy > 0 else ZERO.union(abs(energy).upper().sqrt())
            error = error.min(norm*root).min(2*cap*variance)
            upper(abs(above-bias), error)
            entries.append((error+abs(bias), error, bias, key))

        def length_below(cost):
            if cost < arb("1e-80"):
                # A certified upper times the entire height range passes this cutoff.
                assert cost*(top+h0) < threshold
                return width
            return (top.min(threshold/cost-h0)-lower).max(ZERO)

        # Take the least full bound, then the least centered bound (ties may use either chart).
        whole_cost, center_cost = entries[0][:2]
        for cost, err, _, _key in entries[1:]:
            whole_cost = whole_cost.min(cost)
            center_cost = center_cost.min(err)
        rem = min(entries, key=lambda entry: (entry[1].mid(), entry[3]))
        for _cost, err, bias, key in entries:
            if not rem[1] < err:
                # All overlapping candidate minima on these controls use the same divisor.
                assert key[0] == rem[3][0]
                zero(bias-rem[2])
        small = length_below(whole_cost.min(cardinal))
        size_paid += length_below(cardinal)
        geom_paid += length_below(whole_cost)
        upto = length_below(center_cost).max(small)
        mid = upto-small
        widths.append((small, mid, width-upto))
        width_paid += small
        width_quotient += mid
        paid_up += small*up
        paid_down += small*down
        quotient_up += mid*up
        quotient_down += mid*down
        quotient += mid*rem[2]
        centered += mid*(above-rem[2])
        left_up += (width-upto)*up
        left_down += (width-upto)*down
    check_pairs(state, widths, [(paid_up, paid_down), (quotient_up, quotient_down),
                                (left_up, left_down)], old)
    zero(quotient_up-quotient_down-quotient-centered)
    error = paid_up-paid_down+centered
    residual = left_up-left_down+quotient
    zero(orig_up-orig_down-residual-error)
    upper(abs(error), threshold*(1+arb(n)*max(heights)).log())
    for value, key in [(orig_up, "hard_up"), (orig_down, "hard_down"), (state["charge"], "charge")]:
        assert value.overlaps(arb(row[key]))
    return dict(p=p, M=row["M"], eta=row["eta"], timing=row["timing"], cut=row["cut"], k=k,
                units=len(state["candidates"]), divisors=divisors, fiber_cases=frequency_cases,
                **{name: pretty(value) for name, value in
                   [("hard_up", orig_up), ("hard_down", orig_down), ("paid_up", paid_up),
                    ("paid_down", paid_down), ("width_paid", width_paid),
                    ("width_quotient", width_quotient), ("width_cardinal", size_paid),
                    ("width_class", geom_paid), ("quotient", quotient),
                    ("quotient_up", quotient_up), ("quotient_down", quotient_down),
                    ("centered_error", centered), ("residual_up", left_up),
                    ("residual_down", left_down), ("error", error), ("residual", residual),
                    ("charge", state["charge"])]})


if __name__ == "__main__":
    ctx.prec = 1024
    bind()
    old, inputs = replay()
    for state, row in inputs:
        print(json.dumps(evaluate(state, row, old), sort_keys=True))
