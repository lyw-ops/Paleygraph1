"""Check the displaced pairs of the true complementary endpoint on three R284 main timings."""
import json
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, ctx

HERE = Path(__file__).resolve().parent
ZERO = arb(0)


def module(round_number):
    (path,) = HERE.glob(f"paley-{round_number}-*-check.py")
    return run_path(str(path))


def check(s, fields, timing, helpers, r285):
    zero, upper, pretty = (helpers[key] for key in ("zero", "upper", "pretty"))
    n, T, b, K, dot = (s[key] for key in ("n", "T", "b", "K", "dot"))
    a0 = timing["prefix_time"]
    assert a0 == s["a"]
    early, late = timing["lags"]
    mask = fields["mask"]
    f = [mask[i] * sum((s["x"][a0-k][i] - s["x"][b-k][i] for k in early), ZERO) / len(early)
         for i in range(n)]
    receiver = [nu * x for nu, x in zip(fields["nu"], K(f), strict=True)]
    endpoint = [v - w for v, w in zip(s["neg"][b], s["neg"][a0], strict=True)]
    def project_complement(values):
        freq = acb.dft(values)
        for xi in range(n):
            if s["symbol"][xi] != -1 or n // gcd(xi, n) <= max(2, isqrt(T)):
                freq[xi] = acb(0)
        projected = acb.dft(freq, inverse=True)
        assert all(z.imag.contains(0) for z in projected)
        return [z.real for z in projected]

    complement = project_complement(endpoint)
    donor = [a * x for a, x in zip(mask, complement, strict=True)]
    output = K(donor)
    early_adjoint = [a * x for a, x in zip(mask, K(receiver), strict=True)]
    zero(dot(early_adjoint, complement) - dot(receiver, output))
    # Project the entire late forcing. Check the two signed spatial/endpoint
    # errors of (2) before either auxiliary truncation.
    taper = [arb(sum(time < b-k for k in late))/len(late) for time in range(b)]
    occupation = [sum((taper[time] * s["cold"][time][i] for time in range(a0+1, b)), ZERO)
                  for i in range(n)]
    initial_sites = timing["tests"]["bounded_W"]["J"]
    original = r285["compression"](s["minus"], initial_sites, n)(early_adjoint)
    spatial = sorted(set(initial_sites) | {i for i in range(n)
                      if s["gt"](abs(original[i]), s["G"] / arb(T).sqrt())})
    joint = r285["compression"](project_complement, spatial, n)
    perpendicular = joint(early_adjoint)
    diff = r285["sub"]
    for i in spatial:
        zero(perpendicular[i])
    for z in diff(project_complement(perpendicular), perpendicular):
        zero(z)
    forcing_error = dot(perpendicular, diff(s["minus"](occupation), endpoint))
    spatial_error = dot(early_adjoint, diff(complement, joint(endpoint)))
    zero(dot(perpendicular, occupation) - dot(receiver, output) - forcing_error + spatial_error)
    kernel = K([arb(1)] + [ZERO] * (n-1))
    diag_energy = near_quartic = far_quartic = low_score = high_score = trimmed_score = ZERO
    trimmed_error_sq = ZERO
    high_count = 0
    ratios = []
    for i in range(n):
        row = [kernel[(i-j) % n] * x for j, x in enumerate(donor)]
        zero(sum(row, ZERO) - output[i])
        shifts = [sum((row[j] * row[(j+r) % n] for j in range(n)), ZERO) for r in range(n)]
        zero(sum(shifts, ZERO) - output[i]**2)
        # Fourier modulation Parseval gives the same diagonal by an independent DFT.
        diagonal = dot(shifts, shifts)
        zero(sum((abs(x)**4 for x in acb.dft(row)), ZERO) / n - diagonal)
        diag_energy += diagonal
        # The graph r -> {r, -r} has maximum degree two, including its loops once.
        near = sum((cr * sum((shifts[k] for k in {r, (-r) % n}), ZERO)
                    for r, cr in enumerate(shifts)), ZERO)
        far = sum((cr * sum((shifts[k] for k in range(n) if k not in {r, (-r) % n}), ZERO)
                   for r, cr in enumerate(shifts)), ZERO)
        near_quartic += near
        far_quartic += far
        upper(abs(near), 2 * diagonal)
        if i not in s["S"]:
            continue
        # Illustrative budget one and largest off-diagonal displacement per receiver.
        if diagonal > 0:
            ratios.append(output[i]**4 / diagonal)
        is_high = output[i]**4 > diagonal
        if not is_high:
            upper(output[i]**4, diagonal)
            low_score += receiver[i] * output[i]
            continue
        high_count += 1
        high_score += receiver[i] * output[i]
        selected = max(range(1, n), key=lambda r: abs(shifts[r]).mid())
        remainder = sum((cr for r, cr in enumerate(shifts) if r != selected), ZERO)
        assert output[i] > 0 or output[i] < 0
        restored = remainder.max(ZERO).sqrt() * (1 if output[i] > 0 else -1)
        upper((output[i] - restored)**2, abs(shifts[selected]))
        trimmed_score += receiver[i] * restored
        trimmed_error_sq += (output[i] - restored)**2
    zero(dot(receiver, output) - low_score - high_score)
    zero(sum((y**4 for y in output), ZERO) - near_quartic - far_quartic)
    bound = s["norm"](receiver) * (len(s["S"]) * diag_energy).sqrt().sqrt()
    upper(abs(low_score), bound)
    upper(abs(high_score - trimmed_score), s["norm"](receiver) * trimmed_error_sq.sqrt())
    upper(abs(high_score - trimmed_score), bound)
    return dict(p=s["p"], sites=len(s["S"]), high_sites=high_count, price=pretty(fields["charge"]),
                low=pretty(low_score), high=pretty(high_score), trimmed_high=pretty(trimmed_score),
                receiver_fourth_ratios=sorted(pretty(x) for x in ratios),
                displacement_energy=pretty(diag_energy), far_quartic=pretty(far_quartic))


def main():
    ctx.prec = 1024
    r279, r280, r281, r282, r283, r284, r285, r286 = map(module, (279, 280, 281, 282, 283, 284, 285, 286))
    r285["bind"]()
    r284["bind"]()
    build = r279["setup"]()
    (timings_path,) = HERE.glob("paley-284-*-interval.jsonl")
    timings = [json.loads(line) for line in timings_path.read_text().splitlines()]
    controls = [json.loads(line) for line in r283["bind"]().splitlines()]
    selected = {(53, "119/1000", 4), (97, "1/200", 2), (181, "119/1000", 2)}
    for control, timing in zip(controls, timings, strict=True):
        key = tuple(control[k] for k in ("p", "eta", "M"))
        assert key == tuple(timing[k] for k in ("p", "eta", "M"))
        if key not in selected:
            continue
        p, eta, M = key
        T = next(t for t in range(1, p) if t**3 >= (p-1)//2)
        s = build(dict(p=p, T=T, eta=eta))
        fields = r281["returned_fields"](r283["control"], ["mask", "nu", "charge"],
                                        s, M, control, r282, r281, r279["stages"], r280)
        print(json.dumps(check(s, fields, timing, r286, r285), sort_keys=True), flush=True)
        selected.remove(key)
    assert not selected


if __name__ == "__main__":
    main()
