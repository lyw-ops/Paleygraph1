"""R283 finite identities on frozen genuine prime inputs, in Arb/Acb balls."""
from hashlib import sha256
import json
from pathlib import Path
import re
from runpy import run_path

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def checked(path, digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == digest, path
    return raw.decode()


def bind():
    stem = ROOT / "coordination/missions/round-283/signed-priced-donor-pairs"
    mission = checked(stem.with_suffix(".md"),
                      "3b38668cc43cf9bed7f30951d7a3ac73e4e7b70965d0e4886e58e3be8498718e")
    brief = checked(stem.with_suffix(".brief.md"),
                    "dfaf47339641a0a505ce3a2887b92adc8a04aaaaf15a01d02f017c5ca4b129df")
    refs = re.findall(r"^- (\S+) \(SHA-256 ([0-9a-f]{64})\)$", mission + "\n" + brief, re.M)
    refs.append(re.search(r"Coordinator record: (\S+)\nRecord SHA-256: (\w+)", mission).groups())
    assert len(set(refs)) == len(dict(refs)) == 19
    for name, digest in refs:
        checked(ROOT / name, digest)
    checked(HERE / "paley-282-signed-retained-displacements-check.py",
            "8cb5b730d80007eb0ef9054da9bf4b964fb1a3b7fb3df5082aee6bcbdf08a281")
    return checked(HERE / "paley-282-signed-retained-displacements-interval.jsonl",
                   "0232b2420fd210e197368aa55425fcd234722437d598bd85d8120f5f90df7804")


def check_zero(value):
    assert value.contains(0) and abs(value) < TOL, value


def verify_fourier(s, weight, left, right):
    """Evaluate every mixed cell and both marginals with the same real weight."""
    n, sym, ker, dot = (s[k] for k in ("n", "symbol", "ker", "dot"))
    yf, yg = s["K"](left), s["K"](right)
    total = dot(weight, [u*v for u, v in zip(yf, yg)])
    active = [i for i, w in enumerate(weight) if w > 0]
    wh = acb.dft(weight)
    spectrum = acb.dft([u*v for u, v in zip(yf, yg)])
    shifts = [acb.dft([sym[k]*sym[(k+t) % n] for k in range(n)]) for t in range(n)]
    freq = [acb(0) for _ in range(n)]
    kept = acb(0)
    cut = {0, 1, n-1}
    # Remove two additional cells at d=2 and opposite nonzero frequencies.
    extra = {(2, 2), (2, n-2)}
    for d in range(n):
        pair = [u * right[(h+d) % n] for h, u in enumerate(left)]
        ph = acb.dft(pair)
        kernel_product = acb.dft([ker[j]*ker[(j-d) % n] for j in range(n)])
        direct = sum((weight[i] * sum((pair[h]*ker[(i-h) % n]*ker[(i-h-d) % n]
                                       for h in range(n)), ZERO) for i in active), ZERO)
        marginal = acb(0)
        for t in range(n):
            check_zero(shifts[t][d]/n - kernel_product[t].conjugate())
            cell = ph[t].conjugate() * wh[t] * shifts[t][d] / n**2
            marginal += cell
            freq[t] += cell
            if t:
                assert abs(shifts[t][d]) < 2*arb(s["p"]).sqrt() + TOL
            if d not in cut and t not in cut and (d, t) not in extra:
                kept += cell
        check_zero(marginal - direct)
    for t, value in enumerate(freq):
        check_zero(value - wh[t] * spectrum[t].conjugate() / n)
    check_zero(sum(freq, acb(0)) - total)
    check_zero(kept.imag)
    return total, kept.real


def control(s, M, stored, r282, r281, stages, blocks):
    n, T, K, v, H, dot, gt = (s[k] for k in ("n", "T", "K", "v", "H", "dot", "gt"))
    get = r281["returned_fields"]
    data = get(r282["control"],
               ["phys", "finite", "removed", "cutoff", "gram", "u", "mask", "price_check"],
               s, M, stored["eta"], r281, stages, blocks)
    phys, finite, gram, u, mask = (data[k] for k in ("phys", "finite", "gram", "u", "mask"))
    psi = [a*x for a, x in zip(mask, s["U"])]
    Z = [-x for x in K(psi)]
    nu = [ZERO]*n
    xi_radius = int((arb(T).sqrt()/s["G"]).floor().unique_fmpz())
    Xi = {d % n for d in range(-xi_radius, xi_radius+1)}
    charge = F = slack = retained = omitted = linear_baseline = gate_error = ZERO
    capped = row_error = z_error = wrong_linear = wrong_square = single_square = ZERO
    single_removed = ZERO
    residual_variation = omitted_absolute = ZERO
    active_Z = 0
    h0 = ONE/(M**3*T)
    KU, Ku0, KF = K(s["U"]), K(s["u0"]), K(s["F"])
    Theta = [s["theta"] + kd - kb for kd, kb in zip(K(s["u2"]), phys["KB"])]
    for power, sites in sorted(s["blocks"].items()):
        R = 2**power * s["theta"]
        hR = h0.max(M**2/(T*arb(T).sqrt()*R**2))
        band = [not bad and gt(abs(f), h0) and not gt(abs(f), hR)
                for f, bad in zip(s["F"], phys["rejected"])]
        gate = [m if ok else ZERO for m, ok in zip(phys["m0"], band)]
        deep = K([(ONE-m)*x for m, x in zip(gate, s["u2"])])
        masked_U = K([m*x for m, x in zip(gate, s["U"])])
        return0 = K([m*x for m, x in zip(gate, s["u0"])])
        band_F = K([f if ok else ZERO for f, ok in zip(s["F"], band)])
        for i in sites:
            r = -s["x"][s["b"]][i]
            b = s["theta"] - phys["KB"][i] + deep[i]
            correction = ZERO if gt(r, M*s["theta"]) else phys["correction"][i]
            pi = b + s["beta"][i] - correction
            target = pi + s["gap"][i]
            assert pi > 0
            check_zero(-masked_U[i] - b + return0[i] + band_F[i] + Theta[i])
            check_zero(-KF[i] - Theta[i] + KU[i] - Ku0[i] + s["theta"])
            terms = [ZERO]*n
            signed_row = baseline = ZERO
            for h in range(n):
                entry = s["ker"][(i-h) % n]
                if not gt(r*s["height"][h], s["ell"]/T):
                    edge = -entry*s["field"][h]
                    signed_row += gate[h]*edge
                    if not gt(s["W"][h], M**3*abs(s["U"][h])):
                        baseline += phys["m0"][h]*edge
                if h != i and (i-h) % n not in data["removed"] and not gt(abs(gram[h,i]), data["cutoff"]):
                    terms[h] = u[h]*gram[h,i]
            linear_baseline += v[i]*baseline
            gate_error += v[i]*(signed_row - baseline - correction)
            z = sum(terms, ZERO)
            charge += v[i]*pi
            F += v[i]*z
            row_error += v[i]*abs(z-target)
            z_error += v[i]*abs(Z[i]-target)
            row_slack = v[i]*((z.max(ZERO)-pi)**2/pi + 2*(-z).max(ZERO))
            slack += row_slack
            row_retained = ZERO
            if gt(z, ZERO):
                weight = v[i]/pi
                nu[i] = v[i]/target.max(z)
                assert H*nu[i] <= ONE + TOL and nu[i] <= weight + TOL
                capped += nu[i]*z*z
                for d in range(n):
                    part = weight*sum((term*terms[(h+d) % n] for h, term in enumerate(terms)), ZERO)
                    if d in Xi:
                        omitted += part
                        omitted_absolute += weight*sum((abs(term*terms[(h+d) % n])
                                                         for h, term in enumerate(terms)), ZERO)
                    else:
                        row_retained += part
            retained += row_retained
            residual_variation += abs(row_retained - v[i]*pi - row_slack - 2*H*v[i]**2)
            if gt(Z[i], ZERO):
                active_Z += 1
                single_square += v[i]/pi*Z[i]**2
                for d in {0, 1, n-1}:
                    single_removed += v[i]/pi*sum((psi[h]*psi[(h+d) % n]*s["ker"][(i-h) % n]
                                                   *s["ker"][(i-h-d) % n] for h in range(n)), ZERO)
            else:
                wrong_linear += v[i]*abs(Z[i])
                wrong_square += v[i]/pi*Z[i]**2
    check_zero(charge - data["price_check"])
    assert arb(stored["charge"]).contains(charge)
    assert arb(stored["diagnostic_flux"]).contains(F)
    check_zero(H + charge - linear_baseline - finite["ret"] - (H-finite["J"])
               - finite["lift"] - finite["signed_cut"] - gate_error)
    check_zero(retained + omitted - charge - slack - 2*(F-charge))
    assert abs(capped-H-charge) < 2*row_error + TOL
    assert abs(capped-F) < row_error + TOL
    assert wrong_linear < z_error + TOL
    assert residual_variation < omitted_absolute + 2*row_error + TOL
    source_square, source_kept = verify_fourier(s, nu, psi, psi)
    q = min(2, s["a"])
    lags = [[m*(early-late) for m, early, late in
             zip(mask, s["x"][s["a"]-k], s["x"][s["b"]-k])] for k in range(1, q+1)]
    avg = [sum(values, ZERO)/q for values in zip(*lags)]
    average_square, average_kept = verify_fourier(s, nu, avg, avg)
    mixed, mixed_kept = verify_fourier(s, nu, lags[0], lags[-1])
    k_rows = [K(f) for f in lags]
    check_zero(average_square - sum((dot(nu, [x*y for x,y in zip(f,g)])
                                     for f in k_rows for g in k_rows), ZERO)/q**2)
    out = dict(charge=charge, original_X=retained, original_omitted=omitted, original_slack=slack,
               residual_variation=residual_variation, omitted_absolute=omitted_absolute,
               exact_excess_with_cut=retained-charge-slack, original_flux=F, capped_schur=capped,
               capped_physical=source_square, physical_two_shift_kept=source_kept,
               lag_average=average_square, lag_average_kept=average_kept,
               lag_mixed=mixed, lag_mixed_kept=mixed_kept, weighted_schur_error=row_error,
               weighted_physical_error=z_error, wrong_linear=wrong_linear, wrong_square=wrong_square,
               physical_positive_square=single_square, physical_positive_distinct=single_square-single_removed)
    return dict(p=s["p"], eta=stored["eta"], M=M, q=q, Xi=sorted(Xi),
                positive_schur=sum(x > 0 for x in nu), positive_physical=active_Z,
                **{key:s["dec"](value) for key,value in out.items()})


if __name__ == "__main__":
    ctx.prec = 1024
    records = bind()
    r282 = run_path(str(HERE / "paley-282-signed-retained-displacements-check.py"))
    r282["verify_inputs"]()
    r281 = run_path(str(HERE / "paley-281-signed-even-bottom-overlap-check.py"))
    blocks = run_path(str(HERE / "paley-280-signed-common-mask-payment-check.py"))
    r279 = run_path(str(HERE / "paley-279-signed-retention-rate-gap-check.py"))
    build = r279["setup"]()
    for record in map(json.loads, records.splitlines()):
        p = record["p"]
        T = 1
        while T**3 < (p-1)//2:
            T += 1
        state = build(dict(p=p, eta=record["eta"], T=T))
        result = control(state, record["M"], record, r282, r281, r279["stages"], blocks)
        print(json.dumps(result, sort_keys=True), flush=True)
