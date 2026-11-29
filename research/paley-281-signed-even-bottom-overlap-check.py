"""Replay the signed Schur lift on the finite R280 cases with archived bottom flux."""
from hashlib import sha256
import json
from pathlib import Path
import re
from runpy import run_path
import sys

from flint import arb, arb_mat, ctx


RESEARCH = Path(__file__).resolve().parent
ROOT = RESEARCH.parent
ZERO, ONE = arb(0), arb(1)


def check_inputs():
    base = ROOT / "coordination/missions/round-281"
    texts = []
    for suffix, digest in [
        (".md", "ec3c69ea25404466ed598d746b8c452c3353e1277f4eeb8a74f0bbfcc4bc9b5e"),
        (".brief.md", "5bbe2e85237d19be4a262e78fdde80916c0c0a97610c412f9ae8d508c3f82da4"),
    ]:
        raw = (base / ("signed-even-bottom-overlap" + suffix)).read_bytes()
        assert sha256(raw).hexdigest() == digest
        texts.append(raw.decode())
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", "\n".join(texts), re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", texts[0]).groups())
    assert len(set(refs)) == len(dict(refs)) == 17
    for name, digest in refs:
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name


def returned_fields(fn, fields, *args):
    """Read the named locals at normal return from a pinned, unmodified constructor."""
    found = {}

    def observe(frame, event, arg):
        if event == "return" and frame.f_code is fn.__code__:
            found.update({key: frame.f_locals[key] for key in fields})

    previous = sys.getprofile()
    sys.setprofile(observe)
    try:
        fn(*args)
    finally:
        sys.setprofile(previous)
    assert set(found) == set(fields)
    return found


def zero(ball):
    assert ball.contains(ZERO) and abs(ball) < arb("1e-50"), ball


def eye(n):
    return arb_mat([[int(i == j) for j in range(n)] for i in range(n)])


def column(values):
    return arb_mat([[x] for x in values])


def inner(x, y):
    return (x.transpose() * y)[0, 0]


def projector(B, cutoff):
    size = B.nrows()
    I = eye(size)
    X = B - cutoff * I
    for _ in range(30):
        X = (X + X.inv()) / 2
        residual = X * X - I
        rad = max(sum(abs(residual[i, j]) for j in range(size)) for i in range(size))
        if rad < arb("1e-85"):
            enclosure = (I - X) / 2
            for i in range(size):
                for j in range(size):
                    enclosure[i, j] += arb(0, rad / 2)
            return enclosure
    raise ArithmeticError("incomplete matrix sign iteration")


def centered_gram(K, mask, p):
    n = len(mask)
    mean = sum(mask, ZERO) / n
    weights = [m - mean for m in mask]
    scaled = arb_mat([[weights[i] * K[i, j] for j in range(n)] for i in range(n)])
    G = K * scaled
    energy = sum(x*x for x in weights)
    powers = [sum(G[h, (h+d) % n]*G[h, (h+d) % n] for h in range(n)) for d in range(n)]
    zero(sum(powers) - (ONE - 2*ONE/n)*energy)
    for power in powers:
        assert power < 4*p*energy/n**2 + arb("1e-75")
    return G, mean


def control(s, M, saved, r279, r280):
    p, n = s["p"], s["n"]
    physical = returned_fields(r280["calculate"],
                               ["E", "C", "m0", "tv", "z", "uncut", "ledger"], s, M, None)
    finite = returned_fields(r279["stages"],
                             ["J", "c", "residual", "lift", "signed_cut", "defect"], s, M)
    zero(finite["residual"] + finite["c"] * s["H"] - finite["J"]
         + finite["lift"] + finite["signed_cut"] + finite["defect"])
    E, C = physical["E"], physical["C"]
    kernel = s["ker"]
    K = arb_mat([[kernel[(i-j) % n] for j in range(n)] for i in range(n)])
    A = eye(n) + K

    def block(I, J):
        return arb_mat([[A[i, j] for j in J] for i in I])

    B = block(E, E)
    if C:
        extension = -block(C, C).solve(block(C, E))
        B += block(E, C) * extension
    projection = projector(B, ONE / arb(M).sqrt())
    w = projection * column([s["field"][i] for i in E])
    bottom_input = (eye(len(E)) - B * projection).solve(w)
    lift = [ZERO] * n
    for k, j in enumerate(E):
        lift[j] = bottom_input[k, 0]
    if C:
        high = extension * bottom_input
        for k, j in enumerate(C):
            lift[j] = high[k, 0]
    u = column(lift)
    Ku = K * u
    for k, j in enumerate(E):
        zero(Ku[j, 0] + w[k, 0])
    cut_flux = -inner(w, column([physical["z"][j] for j in E]))
    correction = -inner(w, column([physical["z"][j]-physical["uncut"][j] for j in E]))
    assert arb(saved["bottom_flux"]).contains(cut_flux)
    assert arb(saved["spectral_score"]).contains(cut_flux + physical["ledger"])
    masks = [[physical["m0"][j] if j in E else ZERO for j in range(n)],
             [ONE if j in E else ZERO for j in range(n)]]
    weights = [s["v"], physical["tv"]]
    totals = [ZERO] * n
    mean_term = ZERO
    for sign, mask, weight in zip([1, -1], masks, weights):
        G, mean = centered_gram(K, mask, p)
        mean_term += sign * mean * (s["dot"](lift, weight)-sum(lift)*sum(weight)/n)
        for d in range(n):
            totals[d] += sign * sum(lift[h]*G[h, (h+d) % n]*weight[(h+d) % n]
                                    for h in range(n))
        if sign == -1:
            self_centered = inner(u, G*u)
            zero(self_centered + mean*(inner(u,u)-sum(lift)*sum(lift)/n) - inner(w,w))
    zero(cut_flux - correction - mean_term - sum(totals))
    dec = s["dec"]
    return dict(p=p, M=M, E=len(E), C=len(C), cut_flux=dec(cut_flux), cut_error=dec(correction),
                mean_term=dec(mean_term), centered_sum=dec(sum(totals)),
                displacement_zero=dec(totals[0]), centered_self=dec(self_centered))


if __name__ == "__main__":
    ctx.prec = 1024
    check_inputs()
    r280 = run_path(str(RESEARCH / "paley-280-signed-common-mask-payment-check.py"))
    r280["bound_inputs"]()
    r279 = run_path(str(RESEARCH / "paley-279-signed-retention-rate-gap-check.py"))
    build = r279["setup"]()
    archive = RESEARCH / "paley-280-signed-common-mask-payment-interval.jsonl"
    for row in map(json.loads, archive.read_text().splitlines()):
        cases = [case for case in row["cases"] if "bottom_flux" in case]
        if cases:
            p = row["p"]
            T = 1
            while T**3 < (p-1)//2:
                T += 1
            state = build(dict(p=p, eta=row["eta"], T=T))
            for case in cases:
                result = control(state, case["M"], case, r279, r280)
                print(json.dumps(dict(result, eta=row["eta"]), sort_keys=True), flush=True)
