"""Outward finite checks of the original paired score, height cuts and time compression."""
import json
import re
from hashlib import sha256
from pathlib import Path
from runpy import run_path

from flint import arb, arb_mat, ctx


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research"
ZERO, ONE = arb(0), arb(1)


def bound_inputs():
    missions = ROOT / "coordination/missions/round-280"
    texts = []
    for suffix, expected in [
        (".md", "d6d44a5cbcf2e3bd62b42478a63b1795e3173e43fa0b1196baa1c292e6efc11d"),
        (".brief.md", "91a6265cf7fa3757a0915c659a4da549729269c0b2a7f0499a7b259eccca26d3"),
    ]:
        data = (missions / ("signed-common-mask-payment" + suffix)).read_bytes()
        assert sha256(data).hexdigest() == expected
        texts.append(data.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(texts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", texts[0]).groups())
    assert len(set(refs)) == len(dict(refs)) == 19
    for name, digest in refs:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name


def negative_inertia(matrix):
    """Congruence pivots. Strict interval signs certify inertia and exclude a zero mode."""
    work = arb_mat(matrix)
    negative = 0
    for k in range(work.nrows()):
        pivot = work[k, k]
        assert pivot > 0 or pivot < 0
        negative += int(pivot < 0)
        for i in range(k + 1, work.nrows()):
            factor = work[i, k] / pivot
            for j in range(i, work.nrows()):
                work[j, i] = work[j, i] - factor * work[j, k]
    return negative


def bottom_pair(shifted, donor, adjoint):
    """Enclose the signed projection even when eigenvalues within a cluster coincide."""
    size = shifted.nrows()
    identity = arb_mat([[int(i == j) for j in range(size)] for i in range(size)])
    iterate = shifted
    for _ in range(30):
        # This rational function preserves the scalar sign of each nonzero eigenvalue.
        iterate = (iterate + iterate.inv()) / 2
        error = iterate * iterate - identity
        radius = ZERO
        for i in range(size):
            radius = radius.max(sum(abs(error[i, j]) for j in range(size)))
        if radius < arb("1e-70"):
            value = -(donor.transpose() * (identity - iterate) * adjoint)[0, 0] / 2
            norms = ((donor.transpose() * donor)[0, 0] * (adjoint.transpose() * adjoint)[0, 0]).sqrt()
            return value + arb(0, radius * norms / 2)
    raise ArithmeticError("matrix sign residual did not certify the requested accuracy")


def threshold_separation(s):
    endpoint = s["neg"][s["b"]]
    peak = peak_hinge = ZERO
    for j, value in enumerate(endpoint):
        peak = peak.max(value)
        if j:
            bare = -s["x"][s["b"]][j] - abs(s["x"][s["a"]][j]) - s["omega"][j]
            peak_hinge = peak_hinge.max(bare)
    duration = s["b"] - s["a"]
    hinge_upper = peak_hinge * arb(s["n"]).sqrt() / duration
    deep_lower = 2 * s["flat"] * s["dot"](endpoint, endpoint) / (duration * peak)
    assert hinge_upper < deep_lower
    return dict(hinge_upper=s["dec"](hinge_upper), deep_lower=s["dec"](deep_lower))


def calculate(s, M, saved):
    n, T, theta = s["n"], s["T"], s["theta"]
    gt, dot, close, dec = (s[k] for k in ("gt", "dot", "close", "dec"))
    v, U, D, height = (s[k] for k in ("v", "U", "field", "height"))
    h0, h1 = ONE / (M**3 * T), M / (4 * arb(T).sqrt())
    cap = ONE - ONE / (2 * arb(M).sqrt())
    m0 = [f / d if gt(abs(f), h0) else ZERO for f, d in zip(s["F"], s["diff"])]
    pool = [not gt(w, M**3 * abs(u)) for w, u in zip(s["W"], U)]
    rejected = [gt(w, s["G"]**3 * abs(f)) for w, f in zip(s["W"], s["F"])]
    X = [pool[j] and rejected[j] and gt(m0[j], ONE / s["G"]) and gt(U[j], ZERO)
         and gt(s["u2"][j], ZERO) and not gt(s["u2"][j], M * s["t1"])
         and not gt(s["neg"][s["a"]][j], M**3 * s["u2"][j] / s["G"]**2)
         for j in range(n)]
    K, kernel = s["K"], s["ker"]
    KB = K(s["B"])
    correction = K([m * u if flag else ZERO for flag, m, u in zip(X, m0, s["u2"])])
    z = [ZERO] * n
    tv = [ZERO] * n
    y = [ZERO] * n
    ledger = c = baseline = ZERO
    height_budget = dot(height, list(map(abs, D)))
    for power, sites in s["blocks"].items():
        R = 2**power * theta
        hR = h0.max(M**2 / (T * arb(T).sqrt() * R**2))
        final = [m if not bad and not gt(abs(f), hR) else ZERO
                 for m, bad, f in zip(m0, rejected, s["F"])]
        block = [ZERO] * n
        for i in sites:
            block[i] = v[i]
        y = [a + m * b for a, m, b in zip(y, final, K(block))]
        deep = K([(ONE - m) * u for m, u in zip(final, s["u2"])])
        for i in sites:
            depth = -s["x"][s["b"]][i]
            row = [kernel[(i - j) % n] if not gt(depth * h, s["ell"] / T) else ZERO
                   for j, h in enumerate(height)]
            f = [-k * u for k, u in zip(row, D)]
            charge = theta - KB[i] + deep[i]
            beta = s["beta"][i]
            t = cap.min((charge + beta) / (theta + beta))
            for sign in (1, -1):
                mass = [(sign * a).max(ZERO) for a in f]
                gross = sum(mass, ZERO)
                t = t.min(dot(mass, final) / gross if gt(gross, ZERO) else ONE)
            tv[i] = t * v[i]
            c += t * v[i]**2
            rho = charge + beta - t * (theta + beta)
            ledger += v[i] * ((ZERO if gt(depth, M * theta) else correction[i]) - rho)
            pairs = [edge * (m - t) for edge, m in zip(f, m0)]
            baseline += v[i] * sum((a for a, keep in zip(pairs, pool) if keep), ZERO)
            high_abs = sum((abs(a) for a, h, keep in zip(pairs, height, pool)
                            if keep and gt(h, h1)), ZERO)
            assert high_abs <= s["flat"] * height_budget / (arb(n).sqrt() * h1) + arb("1e-50")
            z = [a + v[i] * k * (m - t) for a, k, m in zip(z, row, m0)]
    ledger += dot(s["u0"], y)
    uncut = [m * a - b for m, a, b in zip(m0, K(v), K(tv))]
    cut_constant = s["flat"] * s["norm"](s["x"][s["b"]]) * T / (arb(n).sqrt() * s["ell"])
    for a, b, h in zip(z, uncut, height):
        price = cut_constant * h
        assert abs(a - b) <= price + arb("1e-50")
    pieces = [ZERO, ZERO, ZERO]
    for a, field, h, keep in zip(z, D, height, pool):
        if keep:
            group = 0 if not gt(h, h0) else (2 if gt(h, h1) else 1)
            pieces[group] -= a * field
    close(sum(pieces, ZERO), baseline)
    score = baseline + ledger
    if saved is not None:
        assert arb(saved["rectangle_localized"]).contains(score)
        assert arb(saved["c"]).contains(c)
    ext = [(-s["x"][s["b"]][j] if j in s["support"] else abs(U[j])) for j in range(n)]
    E = [j for j, h in enumerate(ext) if pool[j] and gt(h, h0) and not gt(h, h1)]
    C = [j for j, h in enumerate(ext) if pool[j] and gt(h, h0.max(h1))]
    result = dict(M=M, E=len(E), C=len(C), X=sum(X), c=dec(c), score=dec(score),
                  height_pieces=list(map(dec, pieces)), band_score=dec(pieces[1] + ledger))
    # Small dense controls. Sylvester inertia verifies the spectral count without eigenvector rounding.
    if M > 1 and E and len(E) + len(C) <= 65:
        def block(I, J):
            return arb_mat([[kernel[(i-j) % n] + int(i == j) for j in J] for i in I])
        schur = block(E, E)
        if C:
            high, coupling = block(C, C), block(C, E)
            assert negative_inertia(high) == 0
            schur -= coupling.transpose() * high.solve(coupling)
        u = arb_mat([[U[i]] for i in E])
        trial = [U[i] if i in E or i in C else ZERO for i in range(n)]
        trial_energy = dot(trial, [a + b for a, b in zip(trial, K(trial))])
        minimum = (u.transpose() * schur * u)[0, 0]
        assert minimum >= -arb("1e-50") and minimum <= trial_energy + arb("1e-50")
        for i in range(len(E)):
            schur[i, i] -= ONE / arb(M).sqrt()
        result.update(rank=negative_inertia(schur), minimum=dec(minimum), trial=dec(trial_energy))
        # Unnormalized reflection-orbit indicators suffice for the inertia of a form.
        positions = {j: k for k, j in enumerate(E)}
        orbits = [sorted({k, positions[(-j) % n]}) for k, j in enumerate(E) if j <= (-j) % n]
        even_form = arb_mat([[sum((schur[i, j] for i in left for j in right), ZERO)
                              for right in orbits] for left in orbits])
        result["even_rank"] = negative_inertia(even_form)
        if len(E) <= 28:
            donor = arb_mat([[D[j]] for j in E])
            adjoint = arb_mat([[z[j]] for j in E])
            projected = bottom_pair(schur, donor, adjoint)
            result.update(bottom_flux=dec(projected), spectral_score=dec(projected + ledger))
    return result


if __name__ == "__main__":
    ctx.prec = 1024
    bound_inputs()
    build = run_path(str(RESEARCH / "paley-279-signed-retention-rate-gap-check.py"))["setup"]()
    archive = RESEARCH / "paley-279-signed-retention-rate-gap-interval.jsonl"
    for row in map(json.loads, archive.read_text().splitlines()):
        s = build(row)
        saved = {item["M"]: item for item in row["results"]}
        cases = [calculate(s, M, saved.get(M)) for M in sorted(set(saved) | {4})]
        print(json.dumps(dict(p=row["p"], eta=row["eta"], cases=cases,
                              eta_bounds=threshold_separation(s)), sort_keys=True), flush=True)
