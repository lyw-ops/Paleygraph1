"""Round 195 audit of the call weighted-hp-feasibility: independent recomputation.

 A. K1, K2, K2c, K3 tallies from the saved enclosures (data/theta-certified.csv,
    research/paley-194-pscan-certified.csv rows kind == paley,
    research/paley-194-nsuniv-table.csv), own code, exact rational arithmetic.
      K1  theta (theta + 1) <= n            (Hanson-Petridis Cor. 1.5: |A|(|A|-1) <= d,
                                             |A| = omega(P_p) -> 1 + theta_+)
      K2  theta * m <= n, m = largest m <= floor(theta)+1 with every base-p digit of
          m-1 at most (p-1)/2               (Yip Thm 1.6: (N-1) n <= (q-1)/2)
      K2c same with ceil
      K3  1 + theta <= min(p^s ceil(sqrt(p/2)), sqrt(q/2) + (p^s+1)/4 + sqrt(2p)/32 p^(s-1))
    "falsified" = violated by the certified lower end; "holds" = satisfied by the upper end.
 B. The same K1/K2/K2c/K3 at the 19 non-square orders of the sibling call ns-regime-scan
    (Round 194 table + research/paley-195-nsscan-run-*.csv, intersection of enclosures).
 C. Proposition 3 (multiplicities of the auxiliary polynomial at primes): exhaustive over
    all n-subsets containing 0 for p in {13, 17, 29}, n in {2, 3, 4}; own polynomial code.
 D. Proposition 4: (1) Lucas criterion against direct binomials for several (p, k);
    (3) at q = p^2, p in {5, 7, 11, 13}: the auxiliary polynomial of an (p+1)/2-subset
    of F_p equals lambda * prod_{a in A}(x-a)^(m-1) prod_{b not in A}(x-b)^m.
 E. Proposition 6: least eigenvalue and 1^T X 1 / tr X for X = I + 2/(sqrt q + 1) A_Paley,
    q in {13, 29, 25, 49} (floating; F_25, F_49 by own arithmetic).
 F. The 16-clique of H claimed at p = 2161.

Usage: .venv/bin/python -B research/paley-195-audit-whp.py > research/paley-195-audit-whp.json
"""

import csv
import glob
import itertools
import json
import random
from fractions import Fraction
from math import comb, isqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def factor_pp(q):
    p = 2
    while q % p:
        p += 1
    k, m = 0, q
    while m % p == 0:
        m //= p
        k += 1
    assert m == 1
    return p, k


def admissible(m, p):
    x = m - 1
    while x:
        if x % p > (p - 1) // 2:
            return False
        x //= p
    return True


def largest_adm(top, p):
    m = top
    while not admissible(m, p):
        m -= 1
    return m


def floor_fr(x):
    return x.numerator // x.denominator


def ceil_fr(x):
    return -((-x.numerator) // x.denominator)


def sqrt_bounds(x, scale=10**18):
    lo = Fraction(isqrt(x.numerator * scale * scale // x.denominator), scale)
    return lo, lo + Fraction(1, scale)


def judge(q, lo, hi):
    p, k = factor_pp(q)
    n = (q - 1) // 2
    rec = {"q": q, "p": p, "k": k, "n": n, "lo": float(lo), "hi": float(hi)}

    def verdict(viol_lo, sat_hi):
        return "falsified" if viol_lo else ("holds" if sat_hi else "undecided")

    rec["K1"] = verdict(lo * (lo + 1) > n, hi * (hi + 1) <= n)
    s_lo, s_hi = sqrt_bounds(Fraction(4 * n + 1))
    rec["K1_excess_lower"] = float(lo - (s_hi - 1) / 2)
    for name, f in (("K2", floor_fr), ("K2c", ceil_fr)):
        m_lo, m_hi = largest_adm(f(lo) + 1, p), largest_adm(f(hi) + 1, p)
        rec[name + "_m"] = [m_lo, m_hi]
        rec[name] = verdict(lo * m_lo > n and lo * m_hi > n, hi * m_hi <= n and hi * m_lo <= n)
        rec[name + "_slack"] = float(1 - lo * m_lo / n)
    if k % 2 == 1:
        s = (k - 1) // 2
        c = isqrt(p // 2)
        while 2 * c * c < p:
            c += 1  # c = ceil(sqrt(p/2)): least c with c^2 >= p/2
        first = p ** s * c
        a_lo, a_hi = sqrt_bounds(Fraction(q, 2))
        b_lo, b_hi = sqrt_bounds(Fraction(2 * p))
        sec_lo = a_lo + Fraction(p ** s + 1, 4) + b_lo / 32 * Fraction(p ** s, p)
        sec_hi = a_hi + Fraction(p ** s + 1, 4) + b_hi / 32 * Fraction(p ** s, p)
        rec["yip"] = float(min(Fraction(first), sec_hi))
        rec["K3"] = verdict(1 + lo > min(Fraction(first), sec_hi), 1 + hi <= min(Fraction(first), sec_lo))
    return rec


def load_saved():
    rows = {}

    def put(q, lo, hi):
        lo, hi = Fraction(lo), Fraction(hi)
        if q in rows:
            lo, hi = max(lo, rows[q][0]), min(hi, rows[q][1])
            assert lo <= hi
        rows[q] = (lo, hi)

    for r in csv.DictReader(open(ROOT / "data" / "theta-certified.csv")):
        put(int(r["p"]), r["complement_lower"], r["complement_upper"])
    for r in csv.DictReader(open(ROOT / "research" / "paley-194-pscan-certified.csv")):
        if r["kind"] == "paley":
            put(int(r["p"]), r["plus_lower"], r["plus_upper"])
    for r in csv.DictReader(open(ROOT / "research" / "paley-194-nsuniv-table.csv")):
        put(int(r["q"]), r["theta_plus_lower_exact"], r["theta_plus_upper_exact"])
    return rows


def tally(recs, key):
    out = {"falsified": 0, "holds": 0, "undecided": 0}
    for r in recs:
        if key in r:
            out[r[key]] += 1
    return out


def part_a():
    rows = load_saved()
    recs = [judge(q, *rows[q]) for q in sorted(rows)]
    out = {}
    for cls, sel in (("primes", [r for r in recs if r["k"] == 1]),
                     ("odd_powers", [r for r in recs if r["k"] > 1 and r["k"] % 2 == 1]),
                     ("squares", [r for r in recs if r["k"] % 2 == 0])):
        out[cls] = {"orders": len(sel), **{key: tally(sel, key) for key in ("K1", "K2", "K2c", "K3")}}
    pr = [r for r in recs if r["k"] == 1]
    worst = max(pr, key=lambda r: r["K1_excess_lower"])
    out["primes"]["first_K1_falsified"] = [r["q"] for r in pr if r["K1"] == "falsified"][:5]
    out["primes"]["first_K2_falsified"] = [r["q"] for r in pr if r["K2"] == "falsified"][:3]
    out["primes"]["max_K1_excess"] = [worst["q"], worst["K1_excess_lower"]]
    ex = [r["K1_excess_lower"] for r in pr]
    out["primes"]["mean_min_K1_excess"] = [float(np.mean(ex)), float(np.min(ex))]
    big = [r for r in pr if r["q"] > 24000]
    out["primes"]["above_24000"] = [len(big), sum(r["K1"] == "falsified" for r in big)]
    out["primes"]["K1_undecided"] = [r["q"] for r in pr if r["K1"] == "undecided"]
    out["primes"]["max_p"] = max(r["q"] for r in pr)
    out["odd_power_rows"] = [{k: r[k] for k in ("q", "p", "k", "lo", "K1", "K2", "K2_m", "K2_slack", "K2c",
                                                 "K2c_m", "K2c_slack", "K3", "yip")}
                             for r in recs if r["k"] > 1 and r["k"] % 2 == 1]
    out["square_rows"] = [{k: r[k] for k in ("q", "lo", "hi", "K1", "K2", "K2_m", "K2_slack")}
                          for r in recs if r["k"] % 2 == 0]
    return out


def part_b():
    rows = {}
    for r in csv.DictReader(open(ROOT / "research" / "paley-194-nsuniv-table.csv")):
        p, k = int(r["p"]), int(r["k"])
        if k >= 3 and k % 2 == 1:
            rows[int(r["q"])] = [Fraction(r["theta_plus_lower_exact"]), Fraction(r["theta_plus_upper_exact"])]
    for f in sorted(glob.glob(str(ROOT / "research" / "paley-195-nsscan-run-*.csv"))):
        for r in csv.DictReader(open(f)):
            k = int(r["k"])
            if k % 2 == 0:
                continue
            q = int(r["q"])
            lo, hi = Fraction(r["plus_lower"]), Fraction(r["plus_upper"])
            if q in rows:
                rows[q] = [max(rows[q][0], lo), min(rows[q][1], hi)]
            else:
                rows[q] = [lo, hi]
    recs = [judge(q, *rows[q]) for q in sorted(rows)]
    return {"orders": len(recs), **{key: tally(recs, key) for key in ("K1", "K2", "K2c", "K3")},
            "rows": [{k: r[k] for k in ("q", "p", "k", "n", "lo", "hi", "K1", "K2", "K2_m", "K2_slack",
                                        "K2c", "K3", "yip")} for r in recs]}


# ---------------------------------------------------------------- polynomials over F_p

def padd(a, b, p):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
    while out and out[-1] == 0:
        out.pop()
    return out


def pmulp(a, b, p):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % p
    return out


def ppow_lin(a, e, p):
    """(x - a)^e over F_p by binomial coefficients mod p (computed exactly)."""
    return [comb(e, i) % p * pow(-a, e - i, p) % p for i in range(e + 1)]


def aux_poly(A, d, p):
    n = len(A)
    c = []
    for i, ai in enumerate(A):
        den = 1
        for j, aj in enumerate(A):
            if j != i:
                den = den * (aj - ai) % p
        c.append(pow(den, p - 2, p))
    # check (S0)
    for l in range(n):
        assert sum(ci * pow(-ai, l, p) for ci, ai in zip(c, A)) % p == (1 if l == n - 1 else 0)
    D = n - 1 + d
    f = []
    for ci, ai in zip(c, A):
        f = padd(f, [ci * t % p for t in ppow_lin(ai, D, p)], p)
    f = padd(f, [p - 1], p)
    return f


def mult_at(f, b, p):
    """Multiplicity of the root b of f (f nonzero) by repeated synthetic division."""
    m = 0
    cur = f[:]
    while True:
        # divide cur by (x - b)
        q = [0] * (len(cur) - 1)
        rem = 0
        for i in range(len(cur) - 1, -1, -1):
            rem = (rem * b + cur[i]) % p
            if i > 0:
                q[i - 1] = rem
        if rem != 0 or len(cur) <= 1:
            return m
        m += 1
        cur = q


def part_c():
    out = {"subsets": 0, "points": 0, "violations": 0, "roots_with_z_eq_1": 0, "max_mult_with_z_ge_1": 0,
           "deg_ok": True}
    for p in (13, 17, 29):
        d = (p - 1) // 2
        qr = {x * x % p for x in range(1, p)}
        for n in (2, 3, 4):
            for rest in itertools.combinations(range(1, p), n - 1):
                A = (0,) + rest
                f = aux_poly(A, d, p)
                out["deg_ok"] = out["deg_ok"] and (len(f) - 1 == d)
                out["subsets"] += 1
                for b in range(p):
                    z = sum(1 for a in A if (b - a) % p != 0 and (b - a) % p not in qr)
                    mu = mult_at(f, b, p)
                    out["points"] += 1
                    if z == 0:
                        ok = (mu == n - 1) if b in A else (mu >= n)
                    else:
                        ok = mu <= z - 1
                        out["max_mult_with_z_ge_1"] = max(out["max_mult_with_z_ge_1"], mu)
                        if z == 1 and mu > 0:
                            out["roots_with_z_eq_1"] += 1
                    if not ok:
                        out["violations"] += 1
    return out


def part_d():
    out = {"lucas_mismatches": 0, "lucas_cases": 0, "product_formula": {}}
    for p, k in ((3, 2), (3, 3), (5, 2), (5, 3), (7, 2), (13, 2), (3, 4)):
        q = p ** k
        d = (q - 1) // 2
        for m in range(1, min(q, 400) + 1):
            out["lucas_cases"] += 1
            if (comb(m - 1 + d, d) % p != 0) != admissible(m, p):
                out["lucas_mismatches"] += 1
    rng = random.Random(4)
    for p in (5, 7, 11, 13):
        q = p * p
        d = (q - 1) // 2
        m = (p + 1) // 2
        adm = [mm for mm in range(1, p + 1) if admissible(mm, p)]
        A = tuple(sorted(rng.sample(range(p), m)))
        f = aux_poly(A, d, p)
        prod = [1]
        for a in range(p):
            e = m - 1 if a in A else m
            prod = pmulp(prod, ppow_lin(a, e, p), p)
        lam = f[-1] * pow(prod[-1], p - 2, p) % p
        same = f == [lam * t % p for t in prod]
        out["product_formula"][str(q)] = {"A": A, "admissible_m_le_p": adm, "deg_f": len(f) - 1, "d": d,
                                           "f_equals_lambda_product": bool(same)}
    return out


def gf_p2_tables(p):
    """F_{p^2} = F_p[t]/(t^2 - g), g a non-residue; returns the set of nonzero squares as codes a + b p."""
    qr = {x * x % p for x in range(1, p)}
    g = next(x for x in range(2, p) if x not in qr)
    sq = set()
    for a in range(p):
        for b in range(p):
            if a or b:
                sq.add(((a * a + g * b * b) % p) + ((2 * a * b) % p) * p)
    return sq


def part_e():
    out = {}
    for q in (13, 29, 25, 49):
        p, k = factor_pp(q)
        if k == 1:
            sq = {x * x % q for x in range(1, q)}
            diff = lambda x, y: (x - y) % q
        else:
            sq = gf_p2_tables(p)
            diff = lambda x, y: ((x % p - y % p) % p) + ((x // p - y // p) % p) * p
        A = np.array([[1.0 if diff(x, y) in sq else 0.0 for y in range(q)] for x in range(q)])
        assert np.allclose(A, A.T) and np.allclose(A.sum(axis=1), (q - 1) / 2)
        X = np.eye(q) + 2 / (np.sqrt(q) + 1) * A
        ev = np.linalg.eigvalsh(X)
        out[str(q)] = {"min_eig": float(ev[0]), "ratio": float(X.sum() / np.trace(X)), "sqrt_q": float(np.sqrt(q))}
    return out


def part_f():
    p = 2161
    C = [1, 2, 67, 132, 520, 538, 540, 605, 1018, 1145, 1558, 1623, 1625, 1643, 2031, 2096]
    qr = {x * x % p for x in range(1, p)}
    return {"p": p, "size": len(set(C)), "all_in_Q": all(c in qr for c in C),
            "all_differences_in_Q": all((a - b) % p in qr for a in C for b in C if a != b)}


if __name__ == "__main__":
    print(json.dumps({"A_saved_values": part_a(), "B_sibling_call_orders": part_b(),
                      "C_prop3": part_c(), "D_prop4": part_d(), "E_prop6": part_e(),
                      "F_clique_2161": part_f()}, indent=1))
