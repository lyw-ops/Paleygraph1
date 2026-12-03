"""Exact sharpness and optional bounded Arb tests for R296."""
import argparse
from fractions import Fraction
from pathlib import Path
from runpy import run_path


def model():
    # K=-P on a cyclic four-site model. Test strict success and a closed tie.
    for amplitude, expected in [(2, Fraction(1, 2)), (1, Fraction(1))]:
        sender = [Fraction(amplitude * (-1)**i) for i in range(4)]
        receiver = [Fraction(1, 2)]*4
        H, delta, price = 2, Fraction(1, 2), Fraction(1, 2)
        field = [value-sum(sender)/4 for value in sender]
        mass = sum(v*v for v, y in zip(receiver, field) if y <= price+(1-delta)*H*v)
        overlap = sum(v*v for v in receiver)
        translated = [sender[i]+sender[(i+1) % 4] for i in range(4)]
        cost = sum((value-sum(translated)/4)**2 for value in translated)
        lower = (overlap-cost/(4*(1-delta)**2*H**2))/2
        assert lower == Fraction(1, 2) and mass == expected
    print("rational four-site model: half-mass equality and closed-threshold tie passed")


def donor_cases():
    from itertools import product

    Q = Fraction
    M, G, t0, t1, q0 = 2, 8, Q(1, 32), 1, Q(1, 4096)
    count = rectangle_hits = 0
    seen = set()
    for end, prefix, level in product([Q(1, 64), Q(1, 2), Q(2), Q(3)],
                                      [Q(0), Q(1, 256), Q(1, 2), Q(4)],
                                      [Q(1, 8192), Q(1, 8), Q(2)]):
        u0, u2 = (end if end <= t0 else 0), (end if end > t1 else 0)
        u1, U = end-u0-u2, end-prefix
        B = max(prefix-u1-level, 0)
        F = u1-prefix+B
        gamma = F/(u1-prefix) if u1 != prefix else 0
        m = gamma if abs(F) > q0 else 0
        for W, h, in_band, in_list, small_row in product(
                [Q(0), Q(3), Q(10000)], [q0, Q(1, 64), Q(4)],
                (False, True), (False, True), (False, True)):
            pool = W <= M**3*abs(U)
            E = pool and in_band
            a = m if E else 0
            keep = a if in_list else 0
            passed_time = W <= G**3*abs(F)
            gate = m if passed_time and abs(F) <= h else 0
            X = (pool and abs(F) > q0 and not passed_time and gamma > Q(1, G) and U > 0
                 and 0 < u2 <= M*t1 and prefix <= Q(M**3, G**2)*u2)
            rect = m if X and small_row else 0
            coeff = m-gate-rect
            assert 0 <= coeff <= m
            lhs = -keep*U+B-(1-gate)*u2+rect*u2
            rhs = (-U+(1-m)*u0+(F if abs(F) <= q0 else 0)
                   +(0 if E else m*U)+(a-keep)*U-coeff*u2)
            assert lhs == rhs
            if small_row and pool and not passed_time and m > Q(1, G) and 0 < u2 <= M*t1:
                assert X and coeff == 0
                rectangle_hits += 1
            if coeff*u2:
                seen.add("depth" if passed_time else "inside" if pool else "outside")
            count += 1
    assert rectangle_hits and seen == {"depth", "inside", "outside"}
    print(f"exact donor model: {count} identities, {rectangle_hits} forced rectangle cancellations")


def intervals():
    from flint import arb, ctx

    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    research = Path(__file__).resolve().parent
    def module(name):
        return run_path(str(research / name))
    build = module("paley-279-signed-retention-rate-gap-check.py")["setup"]()
    observe = module("paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    calculation = module("paley-280-signed-common-mask-payment-check.py")["calculate"]
    for p, T, eta, M in [(53, 3, "119/1000", 4), (97, 4, "1/200", 2), (181, 5, "119/1000", 2)]:
        s = build(dict(p=p, T=T, eta=eta))
        n, K, U, v, gt, H = (s[k] for k in ("n", "K", "U", "v", "gt", "H"))
        phys = observe(calculation, ["KB", "correction", "rejected", "m0", "E"], s, M, None)
        support = set(phys["E"])-{0}
        # This is the off-mark R283 mask before choosing any R295 keep subset.
        source = [phys["m0"][j]*U[j] if j in support else zero for j in range(n)]
        output = [-x for x in K(source)]
        b_full, guaranteed = zero, zero
        # The common remainder in (B), including any mark removed from this control.
        exterior = [phys["m0"][j]*U[j]-source[j] for j in range(n)]
        lo = one/(M**3*T)
        remainder = K([(1-phys["m0"][j])*s["u0"][j]
                       +(zero if gt(abs(s["F"][j]), lo) else s["F"][j])+exterior[j]
                       for j in range(n)])
        KU = K(U)
        for power, sites in s["blocks"].items():
            R = 2**power*s["theta"]
            high = (one/(M**3*T)).max(M**2/(T*arb(T).sqrt()*R**2))
            gate = [m if not cut and not gt(abs(f), high) else zero
                    for m, cut, f in zip(phys["m0"], phys["rejected"], s["F"])]
            deep = K([(1-m)*x for m, x in zip(gate, s["u2"])])
            for i in sites:
                correction = zero if gt(-s["x"][s["b"]][i], M*s["theta"]) else phys["correction"][i]
                price = s["theta"]+s["beta"][i]-phys["KB"][i]+deep[i]-correction
                threshold = price+s["gap"][i]/2
                formal_deep = K([(m-mr)*u for m, mr, u in zip(phys["m0"], gate, s["u2"])])[i]-correction
                independent = (s["omega"][i]-s["beta"][i]+s["x"][s["a"]][i].max(zero)
                               -formal_deep-U[i]-KU[i]+remainder[i])
                s["close"](output[i]-s["gap"][i]-price, independent)
                if not gt(output[i], threshold):
                    b_full += v[i]**2
                # Evenness allows one submask coefficient for a whole reflection pair.
                group_sums = {}
                for j in support:
                    rep = min(j, (-j) % n)
                    term = -s["ker"][(i-j) % n]*source[j]
                    group_sums[rep] = group_sums.get(rep, zero)+term
                maximal = sum((val.max(zero) for val in group_sums.values()), zero)
                if not gt(maximal, threshold):
                    guaranteed += v[i]**2
        # Finite identity for every cyclic shift, independent of the receiver test.
        for d in range(1, n):
            paired = [source[i]+source[(i+d) % n] for i in range(n)]
            lhs = sum(((y+output[(i+d) % n])**2 for i, y in enumerate(output)), zero)
            mean = sum(paired, zero)/n
            rhs = sum(((val-mean)**2 for val in paired), zero)
            s["close"](lhs, rhs)
            overlap = sum((v[i].min(v[(i+d) % n])**2 for i in range(n)), zero)
            assert (overlap-rhs/H**2-2*b_full).upper() < arb("1e-50")
        print(f"p={p} receivers={len(s['S'])} H/N={(H/arb(T).sqrt().sqrt()).str(12)} "
              f"b_before_keep={b_full.str(12)} uniform_submask_lower={guaranteed.str(12)} "
              f"shift_identities={n-1}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--interval", action="store_true")
    args = parser.parse_args()
    model()
    donor_cases()
    if args.interval:
        intervals()
