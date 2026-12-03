"""Check the weighted rotations and both endpoint signs on inherited finite controls."""
import json
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, ctx

HERE = Path(__file__).resolve().parent
ctx.prec = 1024
Z = arb(0)
TOL = arb("1e-50")


def module(number):
    (path,) = HERE.glob(f"paley-{number}-*-check.py")
    return run_path(str(path))


def check_zero(value):
    assert value.contains(0) and abs(value) < TOL, value


def dot(x, y):
    return sum((u * v for u, v in zip(x, y, strict=True)), Z)


def sub(x, y):
    return [u - v for u, v in zip(x, y, strict=True)]


def above(x, y):
    if x > y:
        return True
    assert x <= y, (x, y)
    return False


def mean_window(A, end, length):
    return [sum(row, Z) / length for row in zip(*A[end-length:end])]


def phase(k, q, n):
    angle = arb(2 * ((k*q) % n)) / n
    return acb(angle.cos_pi(), angle.sin_pi())


def display(x):
    # An outward interval, including the uncertainty from decimal serialization.
    return x.str(12)


def run_bank(state, mask, receiver, compress, orders, label, windows, project):
    n, K, sym, X, A, G, theta = (state[key] for key in
                                   ("n", "K", "symbol", "x", "neg", "G", "theta"))
    b, a0 = state["b"], state["a"]
    ceiling = G * arb(len(orders)).sqrt() * theta
    shallow = [i for i, v in enumerate(receiver) if v != 0 and
               above(-X[b][i], theta) and not above(-X[b][i], ceiling)]
    tau = [v if i in shallow else Z for i, v in enumerate(receiver)]
    Ktau = K(tau)
    D = [a * v for a, v in zip(mask, Ktau)]
    weight = [Z for _ in range(n)]
    U = sub(A[b], A[a0])
    neg = [n // gcd(i, n) in orders and sym[i] == -1 for i in range(n)]
    pos = [n // gcd(i, n) in orders and sym[i] == 1 for i in range(n)]
    P_U = project(U, neg)
    bank = dot(compress(D), P_U)
    # Independent Gram residual evaluated on the original compressed adjoint.
    spatial = dot(sub(compress(D), state["minus"](D)), P_U)
    lag = dot(project(D, neg), sub(U, sub(*windows)))
    twin = dot(project(D, pos), sub(*windows))
    class_main = [Z, Z]
    cov_main = [Z, Z]
    heavy_cov = Z
    bins = []
    omitted = Z
    for e in orders:
        classes = [range(c, n, e) for c in range(e)]
        signed_symbol = [sym[(n // e) * l] if gcd(l, e) == 1 else 0 for l in range(e)]
        sigma = [z.real for z in acb.dft(signed_symbol)]
        masses = [[sum((w[i] for i in row), Z) for row in classes] for w in windows]
        for c, row in enumerate(classes):
            mean = sum((mask[i] for i in row), Z) / len(row)
            variance = sum(((mask[i] - mean)**2 for i in row), Z) / len(row)
            load = sum((Ktau[i] * Ktau[i] for i in row), Z)
            omega = sum(((mask[i] - mean) * Ktau[i] for i in row), Z)
            total = sum((D[i] for i in row), Z)
            for i in row:
                weight[i] += variance
            kernel_fields = [sum((sigma[(c-d) % e] * mass[d] for d in range(e)), Z) / n
                             for mass in masses]
            for j in (0, 1):
                class_main[j] += total * kernel_fields[j]
                cov_main[j] += omega * kernel_fields[j]
            cut = 1 / (len(orders) * G**2)
            if above(variance, cut) and above(load, cut):
                heavy_cov += omega * (kernel_fields[1] - kernel_fields[0])
            else:
                omitted += variance * load
            bins.append(variance * load)
    check_zero(bank - spatial - lag - twin + class_main[0] - class_main[1])
    direct = dot(weight, [v * v for v in Ktau])
    check_zero(direct - sum(bins, Z))
    mean_w = sum(weight, Z) / n
    zero_rotation = mean_w * dot(Ktau, Ktau)
    angles = acb.dft(weight)
    kappas = sorted({l * (n // e) for e in orders for l in range(1, e)})
    rows = {k: acb.dft([sym[j] * sym[(j+k) % n] for j in range(n)]) for k in kappas}
    divisor_count = sum(n % j == 0 for j in range(1, n+1))
    cutoff_order = (arb(state["T"]).sqrt() / (len(orders) * divisor_count * G)).floor()
    assert cutoff_order == 0  # In these small controls H_> = H.
    weight_var = dot(sub(weight, [mean_w]*n), sub(weight, [mean_w]*n)) / n
    flat_sq = n * max(abs(v).upper() for v in state["ker"])**2
    site_energy = [Z for _ in range(n)]
    for h in range(n):
        spectrum = [acb(0) for _ in range(n)]
        for k in kappas:
            spectrum[k] = angles[k] * rows[k][h] / n**2
        line = [n * z for z in acb.dft(spectrum, inverse=True)]
        for q, z in enumerate(line):
            check_zero(z.imag)
            site_energy[q] += z.real * z.real
        mean_square = sum((z.real*z.real for z in line), Z) / n
        check_zero(mean_square - sum((abs(spectrum[k])**2 for k in kappas), Z))
        assert (4 * state["p"] * weight_var / n**2 - mean_square).lower() > -TOL
    for energy in site_energy:
        assert (flat_sq * weight_var - energy).lower() > -TOL
    columns = {q: K([arb(i == q) for i in range(n)]) for q in shallow}
    diagonal, off, exc = Z, Z, Z
    count = 0
    for q in shallow:
        for r in shallow:
            coef = sum((angles[k] * phase(k, q, n) *
                        rows[k][(r-q) % n] for k in kappas), acb(0)) / n**2
            physical = sum(((w - mean_w) * u * v for w, u, v in
                            zip(weight, columns[q], columns[r], strict=True)), Z)
            check_zero(coef.imag)
            check_zero(coef.real - physical)
            term = tau[q] * tau[r] * coef.real
            if q == r:
                diagonal += term
            else:
                off += term
                if above(abs(coef.real), 1 / (G * arb(n).sqrt())):
                    exc += term
                    count += 1
    check_zero(direct - zero_rotation - diagonal - off)
    centered = cov_main[1] - cov_main[0]
    small = centered - heavy_cov
    delta = sub(*windows)
    assert (dot(delta, delta) * omitted - small * small).lower() > -TOL
    print(json.dumps(dict(p=state["p"], bank=label, orders=orders, shallow=len(shallow),
                          load=display(direct), zero_rotation=display(zero_rotation),
                          coincident=display(diagonal), distinct=display(off),
                          exceptional_pairs=count, exceptional=display(exc),
                          minus_b=display(-class_main[0]), plus_a=display(class_main[1]),
                          centered_windows=display(centered), heavy_windows=display(heavy_cov),
                          lag=display(lag), twin=display(twin), spatial=display(spatial),
                          compressed=display(bank)), sort_keys=True))


def main():
    checks = {"round-290-acceptance.json": "0da0352a7832110801afadcff035244938d24d64f273d955e7ed446727887457",
              "round-289-acceptance.json": "8794a6cb6b05bd790ffcfb6878a7540954da2bc11a140a932fde579ccb5972f7"}
    for name, digest in checks.items():
        record = HERE / name
        assert sha256(record.read_bytes()).hexdigest() == digest
        for path, ref in json.loads(record.read_bytes())["proof_and_code_sha256"].items():
            assert sha256((HERE.parent / path).read_bytes()).hexdigest() == ref, path
    r279, r280, r281, r282, r283, r284, r285 = map(module, range(279, 286))
    r285["bind"]()
    r284["bind"]()
    build = r279["setup"]()
    r289 = run_path(str(HERE / "paley-289-bad-bank-simultaneous-window-verify.py"))
    timings = (next(HERE.glob("paley-284-*-interval.jsonl"))).read_text().splitlines()
    selected = {(53, "119/1000", 4), (97, "1/200", 2), (181, "119/1000", 2)}
    for raw, timing_row in zip(r283["bind"]().splitlines(), timings, strict=True):
        control, timing = map(json.loads, (raw, timing_row))
        key = tuple(control[x] for x in ("p", "eta", "M"))
        assert key == tuple(timing[x] for x in ("p", "eta", "M"))
        if key not in selected:
            continue
        selected.remove(key)
        p, eta, M = key
        n = (p-1)//2
        T = next(t for t in range(1, p) if t**3 >= n)
        state = build(dict(p=p, eta=eta, T=T))
        fields = r281["returned_fields"](r283["control"], ["mask", "nu"], state, M,
                                         control, r282, r281, r279["stages"], r280)
        a0, b, K = state["a"], state["b"], state["K"]
        assert timing["prefix_time"] == a0
        early = timing["lags"][0]
        mask = fields["mask"]
        f = [a*sum((state["x"][a0-j][i]-state["x"][b-j][i] for j in early), Z)/len(early)
             for i, a in enumerate(mask)]
        receiver = [v*t for v, t in zip(fields["nu"], K(f))]
        full_D = [a*t for a, t in zip(mask, K(receiver))]
        J = timing["tests"]["bounded_W"]["J"]
        prior = r285["compression"](state["minus"], J, n)(full_D)
        Jprime = sorted(set(J) | {i for i,x in enumerate(prior)
                                  if above(abs(x), state["G"]/arb(T).sqrt())})
        compress = r285["compression"](state["minus"], Jprime, n)
        ds = r289["divisors"](n)
        assert [d for d in ds if 2 <= d <= max(2,isqrt(T))] == [2]
        assert state["G"]**4 * len(ds)**2 > arb(T).sqrt()  # Gamma_d >= 0
        assert 1 > arb(T).sqrt() / (len(ds)*state["G"]**4)  # M^-_2 = 1
        margin = min((abs(state["x"][a0][i]) + state["omega"][i] +
                      (1 - 1 / state["G"]) * state["x"][b][i]).lower()
                     for i in range(1, n))
        assert margin > 0
        print(json.dumps(dict(p=p, test="all-thresholds-k1",
                              minimum_margin_lower=display(margin))))
        windows = [mean_window(state["neg"], end, a0) for end in (b, a0)]
        run_bank(state, mask, receiver, compress, [2], "prescribed", windows, r289["project"])
        if p == 181:
            run_bank(state, mask, receiver, compress, [2,6,10], "wide-finite-only",
                     windows, r289["project"])
    assert not selected


if __name__ == "__main__":
    main()
