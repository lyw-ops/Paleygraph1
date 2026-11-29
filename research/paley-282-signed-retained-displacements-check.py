"""Outward finite controls for the narrow R282 window and genuine two-shift scores."""
from hashlib import sha256
import json
from pathlib import Path
import re
from runpy import run_path

from flint import acb, arb, arb_mat, ctx


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ZERO = arb(0)
ONE = arb(1)


def verify_inputs():
    mission = ROOT / "coordination/missions/round-282/signed-retained-displacements.md"
    brief = mission.with_suffix(".brief.md")
    source = mission.read_text() + "\n" + brief.read_text()
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", source, re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", source).groups())
    assert len(set(refs)) == len(dict(refs)) == 17
    for name, digest in refs:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name
    for name, digest in [
        (mission, "ee01d7f3c39496c33420147f65d6fe5dc022bbbd30ccd1f1a246ec95a8262a51"),
        (brief, "b295e2364d8132ead84cf53f47fbb1880ab7da48962984a8381919f57e0df730"),
        (HERE / "paley-279-signed-retention-rate-gap-check.py",
         "569e2997abc8a74f76818596956e99b320e801d3404cbfa04b00652031bd43ed"),
        (HERE / "paley-280-signed-common-mask-payment-check.py",
         "154eb8d14454b9d7b7bc82ef551170ae79d752bd312ea265f3226c75c8be588f"),
        (HERE / "paley-281-signed-even-bottom-overlap-check.py",
         "f6afe38f1338480eb5df683baeebb8be77db72ca34e4f32cae7ab807a21d47fa"),
        (HERE / "paley-280-signed-common-mask-payment-interval.jsonl",
         "143d79767dcaa8c65c132e330588a7df11ce18a4528ca0ba230ff7921c593ff6"),
    ]:
        assert sha256(name.read_bytes()).hexdigest() == digest, name


def control(s, M, eta, old, stages, blocks):
    n, T, v = s["n"], s["T"], s["v"]
    zero, dot, eye = old["zero"], s["dot"], old["eye"]
    get = old["returned_fields"]
    phys = get(blocks["calculate"], ["E", "C", "m0", "rejected", "KB", "correction"], s, M, None)
    finite = get(stages, ["threshold", "rectangle", "residual", "c", "J", "lift",
                          "signed_cut", "defect", "ret"], s, M)
    zero(finite["J"] - finite["c"] * s["H"] - finite["residual"]
         - finite["lift"] - finite["signed_cut"] - finite["defect"])
    charge = finite["threshold"] + s["V"] - finite["rectangle"]
    E, C = phys["E"], phys["C"]
    K = arb_mat([[s["ker"][(i-j) % n] for j in range(n)] for i in range(n)])
    A = eye(n) + K

    def block(I, J):
        return arb_mat([[A[i, j] for j in J] for i in I])

    B = block(E, E)
    if C:
        ext = -block(C, C).solve(block(C, E))
        B += block(E, C) * ext
    lam = (arb(2+M).log() / M)**2
    rank = blocks["negative_inertia"](B - lam * eye(len(E)))
    Q = old["projector"](B, lam)
    w = Q * old["column"]([s["field"][j] for j in E])
    uE = (eye(len(E)) - B * Q).solve(w)
    u = [ZERO] * n
    for row, j in enumerate(E):
        u[j] = uE[row, 0]
    if C:
        uC = ext * uE
        for row, j in enumerate(C):
            u[j] = uC[row, 0]
    Ku = s["K"](u)
    for row, j in enumerate(E):
        zero(Ku[j] + w[row, 0])
    mask = [phys["m0"][j] if j in E else ZERO for j in range(n)]
    mean = sum(mask) / n
    mhat = acb.dft([a - mean for a in mask])
    gram, _ = old["centered_gram"](K, mask, s["p"])
    symbol = s["symbol"]
    shifts = [acb.dft([symbol[k] * symbol[(k+t) % n] for k in range(n)])
              for t in range(n)]
    scores = []
    for d in range(n):
        weights = [u[h] * v[(h+d) % n] for h in range(n)]
        direct = sum(weights[h] * gram[h, (h+d) % n] for h in range(n))
        bhat = acb.dft(weights)
        paired = sum(bhat[t].conjugate() * mhat[t] * shifts[t][d]
                     for t in range(1, n)) / n**2
        zero(paired.real - direct)
        zero(paired.imag)
        scores.append(direct)
    mean_score = mean * (dot(u, v) - sum(u)*sum(v)/n)
    full = dot([a*k for a, k in zip(mask, Ku)], s["K"](v))
    zero(sum(scores) + mean_score - full)
    for d in range(n):
        zero(scores[d] - scores[(-d) % n])
    count_ball = (arb(T).sqrt().sqrt()**3 / arb(2+T).log()).floor()
    count = int(count_ball.unique_fmpz())
    # Evenness gives exact ties at d and -d. Choose representatives deterministically.
    order = sorted(range(n), key=lambda d: (-float(abs(scores[min(d, (-d) % n)]).mid()), d))
    removed = order[:count]
    if rank and s["support"]:
        for d in removed:
            for e in order[count:]:
                if (d-e) % n and (d+e) % n:
                    assert abs(scores[d]) > abs(scores[e])
    retained = sum(scores[d] for d in order[count:])
    # Illustrative finite cut only; D_0 in the asymptotic moment estimate is absolute.
    peak = max(abs(gram[h, i]) for h in range(n) for i in range(n) if h != i)
    cutoff = (peak / 2).min(ONE / T)
    gt = s["gt"]
    small_flux = moment = squares = cross = slack = price_check = ZERO
    active = exceptions = 0
    for power, sites in s["blocks"].items():
        R = 2**power * s["theta"]
        h0 = ONE / (M**3 * T)
        hR = h0.max(M**2 / (T * arb(T).sqrt() * R**2))
        gate = [m if not bad and not gt(abs(f), hR) else ZERO
                for m, bad, f in zip(phys["m0"], phys["rejected"], s["F"])]
        deep = s["K"]([(ONE-m)*val for m, val in zip(gate, s["u2"])])
        for i in sites:
            depth = -s["x"][s["b"]][i]
            rect = ZERO if gt(depth, M*s["theta"]) else phys["correction"][i]
            price = s["theta"] - phys["KB"][i] + deep[i] + s["beta"][i] - rect
            assert price > 0
            price_check += v[i] * price
            terms = []
            for h in range(n):
                if h == i or (i-h) % n in removed:
                    continue
                if gt(abs(gram[h, i]), cutoff):
                    exceptions += 1
                else:
                    terms.append(u[h] * gram[h, i])
            response = sum(terms, ZERO)
            small_flux += v[i] * response
            positive = response.max(ZERO)
            slack += v[i] * ((positive-price)**2/price + 2*(-response).max(ZERO))
            if gt(response, ZERO):
                active += 1
                weight = v[i] / price
                moment += weight * response**2
                squares += weight * sum((z*z for z in terms), ZERO)
                cross += weight * sum((z*t for j,z in enumerate(terms)
                                       for k,t in enumerate(terms) if j != k), ZERO)
    zero(price_check-charge)
    zero(cross+squares-moment)
    zero(moment-charge-slack-2*(small_flux-charge))
    dec = s["dec"]
    return dict(p=s["p"], eta=eta, M=M, full_space_rank=rank, removed=removed,
                H=dec(s["H"]), charge=dec(charge), centered=dec(sum(scores)),
                retained=dec(retained), excess=dec(retained-charge),
                mean_term=dec(mean_score), finite_rectangle=dec(finite["rectangle"]),
                diagnostic_cut=dec(cutoff), diagnostic_positive_rows=active,
                diagnostic_omitted_large_edges=exceptions, diagnostic_flux=dec(small_flux),
                diagnostic_distinct_donor_sum=dec(cross), diagnostic_repeated=dec(squares),
                diagnostic_slack=dec(slack))


if __name__ == "__main__":
    ctx.prec = 1024
    verify_inputs()
    old = run_path(str(HERE / "paley-281-signed-even-bottom-overlap-check.py"))
    blocks = run_path(str(HERE / "paley-280-signed-common-mask-payment-check.py"))
    r279 = run_path(str(HERE / "paley-279-signed-retention-rate-gap-check.py"))
    build = r279["setup"]()
    for row in map(json.loads, (HERE / "paley-280-signed-common-mask-payment-interval.jsonl").read_text().splitlines()):
        cases = [case for case in row["cases"] if "bottom_flux" in case]
        if cases:
            T = 1
            while T**3 < (row["p"]-1)//2:
                T += 1
            state = build(dict(p=row["p"], eta=row["eta"], T=T))
            for case in cases:
                record = control(state, case["M"], row["eta"], old, r279["stages"], blocks)
                print(json.dumps(record, sort_keys=True), flush=True)
