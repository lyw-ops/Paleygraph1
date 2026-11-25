"""Round 195, call weighted-hp-feasibility: exact-shape candidates against saved values.

Reads only saved certified enclosures (no LP is solved here):
  data/theta-certified.csv
  research/paley-194-pscan-certified.csv   (rows kind == paley)
  research/paley-194-nsuniv-table.csv

Candidates (N -> 1 + theta_plus in the clique statements of Hanson-Petridis and Yip):
  K1  theta(theta + 1) <= n                       (HP Cor. 1.5; primes)
  K2  theta * m <= n, m the largest Lucas-admissible integer <= floor(theta) + 1
      (Yip Thm 1.6 with N - 1 -> theta, n -> m; every odd q)
  K2c same with m <= ceil(theta) + 1
  K3  1 + theta <= Yip Thm 1.7 bound              (q = p^(2s+1))
A candidate is recorded as falsified only if the certified LOWER end of theta_plus
violates it in exact rational arithmetic, and as holding only if the certified UPPER
end satisfies it.

Usage: .venv/bin/python -B research/paley-195-whp-candidates.py
Writes research/paley-195-whp-candidates.csv and prints a summary (JSON lines).
"""

import csv
import json
from fractions import Fraction
from math import ceil, floor, isqrt, sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "research" / "paley-195-whp-candidates.csv"


def digits(m, p):
    out = []
    while m:
        out.append(m % p)
        m //= p
    return out


def admissible(m, p):
    """binom(m - 1 + d, d) != 0 mod p for d = (q-1)/2, any odd prime power q = p^k.

    d has every base-p digit equal to (p-1)/2, so by Kummer/Lucas the condition is
    that every base-p digit of m - 1 is <= (p-1)/2 (and m - 1 < q, true in all uses).
    """
    return all(dg <= (p - 1) // 2 for dg in digits(m - 1, p))


def largest_admissible(bound, p):
    m = bound
    while m >= 1 and not admissible(m, p):
        m -= 1
    return m


def binom_mod_p_nonzero(a, b, p):
    """Lucas test, used to cross-check `admissible`."""
    while a or b:
        if b % p > a % p:
            return False
        a //= p
        b //= p
    return True


def sqrt_floor_frac(x):
    """Rational lower and upper bounds for sqrt(x), x a positive Fraction."""
    scale = 10 ** 15
    lo = Fraction(isqrt(x.numerator * scale * scale // x.denominator), scale)
    return lo, lo + Fraction(1, scale)


def yip_bound(p, k):
    """Yip Thm 1.7 for q = p^(2s+1): (first term, second term upper rational bound)."""
    s = (k - 1) // 2
    q = p ** k
    first = p ** s * ceil(sqrt(p / 2) - 1e-12)
    assert (first // p ** s - 1) ** 2 * 2 < p <= (first // p ** s) ** 2 * 2 or p == 2 * (first // p ** s) ** 2
    lo1, hi1 = sqrt_floor_frac(Fraction(q, 2))
    lo2, hi2 = sqrt_floor_frac(Fraction(2 * p, 1))
    second_lo = lo1 + Fraction(p ** s + 1, 4) + lo2 / 32 * Fraction(p ** s, p)
    second_hi = hi1 + Fraction(p ** s + 1, 4) + hi2 / 32 * Fraction(p ** s, p)
    return first, second_lo, second_hi


def factor_prime_power(q):
    for p in range(2, isqrt(q) + 2):
        if q % p == 0:
            k = 0
            m = q
            while m % p == 0:
                m //= p
                k += 1
            assert m == 1, q
            return p, k
    return q, 1


def load():
    rows = {}

    def put(q, lo, hi, source):
        lo, hi = Fraction(lo), Fraction(hi)
        if q in rows:
            old = rows[q]
            lo2, hi2 = max(lo, old["lo"]), min(hi, old["hi"])
            assert lo2 <= hi2, (q, source, old["source"])
            rows[q] = {"lo": lo2, "hi": hi2, "source": old["source"] + "+" + source}
        else:
            rows[q] = {"lo": lo, "hi": hi, "source": source}

    with open(ROOT / "data" / "theta-certified.csv") as fh:
        for r in csv.DictReader(fh):
            put(int(r["p"]), r["complement_lower"], r["complement_upper"], "theta-certified")
    with open(ROOT / "research" / "paley-194-pscan-certified.csv") as fh:
        for r in csv.DictReader(fh):
            if r["kind"] == "paley":
                put(int(r["p"]), r["plus_lower"], r["plus_upper"], "pscan-certified")
    with open(ROOT / "research" / "paley-194-nsuniv-table.csv") as fh:
        for r in csv.DictReader(fh):
            lo = Fraction(r["theta_plus_lower_exact"])
            hi = Fraction(r["theta_plus_upper_exact"])
            put(int(r["q"]), lo, hi, "nsuniv-table")
    return rows


def verdict(lo_violates, hi_satisfies):
    if lo_violates:
        return "falsified"
    if hi_satisfies:
        return "holds"
    return "undecided"


def main():
    rows = load()
    out = []
    for q in sorted(rows):
        lo, hi = rows[q]["lo"], rows[q]["hi"]
        p, k = factor_prime_power(q)
        n = (q - 1) // 2
        cls = "prime" if k == 1 else ("square" if k % 2 == 0 else "nonsquare-power")
        # exact Stepanov bound for cliques of H at primes: M(M+1) <= n
        rec = {"q": q, "p": p, "k": k, "n": n, "class": cls, "source": rows[q]["source"],
               "theta_lo": float(lo), "theta_hi": float(hi),
               "sqrt_n": sqrt(n), "hp_clique_bound_H": (sqrt(4 * n + 1) - 1) / 2}
        rec["K1"] = verdict(lo * (lo + 1) > n, hi * (hi + 1) <= n)
        rec["K1_excess_lo"] = float(lo) - rec["hp_clique_bound_H"]
        # K2 / K2c
        for name, top_lo, top_hi in (("K2", floor(lo) + 1, floor(hi) + 1),
                                     ("K2c", ceil(lo) + 1, ceil(hi) + 1)):
            m_lo = largest_admissible(top_lo, p)
            m_hi = largest_admissible(top_hi, p)
            for m in {m_lo, m_hi}:
                assert binom_mod_p_nonzero(m - 1 + n, n, p)
            rec[name + "_m"] = m_lo if m_lo == m_hi else f"{m_lo}|{m_hi}"
            rec[name] = verdict(lo * m_lo > n and lo * m_hi > n, hi * m_hi <= n and hi * m_lo <= n)
            rec[name + "_slack"] = float(1 - lo * m_lo / n)
        if cls == "nonsquare-power" or cls == "prime":
            first, second_lo, second_hi = yip_bound(p, k)
            rec["yip_first"] = first
            rec["yip_second"] = float(second_hi)
            b_lo = min(Fraction(first), second_lo)
            b_hi = min(Fraction(first), second_hi)
            rec["yip_bound"] = float(b_hi)
            rec["K3"] = verdict(1 + lo > b_hi, 1 + hi <= b_lo)
            rec["yip_over_one_plus_theta"] = float(b_hi / (1 + lo))
            rec["yip_over_sqrt_half_q"] = float(b_hi) / sqrt(q / 2)
        else:
            r = isqrt(q)
            rec["square_r_minus_1"] = r - 1
            rec["square_theta_is_r_minus_1"] = bool(lo <= r - 1 <= hi)
            # control for a (U)-shaped inequality theta <= c * sqrt(q/2)
            rec["theta_over_sqrt_half_q"] = float(lo) / sqrt(q / 2)
        out.append(rec)

    fields = []
    for rec in out:
        for key in rec:
            if key not in fields:
                fields.append(key)
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        for rec in out:
            w.writerow(rec)

    def tally(cls, key):
        sel = [r for r in out if r["class"] == cls and key in r]
        return {v: sum(1 for r in sel if r[key] == v) for v in ("falsified", "holds", "undecided")}

    for cls in ("prime", "nonsquare-power", "square"):
        sel = [r for r in out if r["class"] == cls]
        summary = {"class": cls, "orders": len(sel)}
        for key in ("K1", "K2", "K2c", "K3"):
            summary[key] = tally(cls, key)
        if cls == "prime":
            worst = max(sel, key=lambda r: r["K1_excess_lo"])
            summary["max_K1_excess"] = {"p": worst["q"], "theta_lo": worst["theta_lo"],
                                        "hp_bound": worst["hp_clique_bound_H"],
                                        "excess": worst["K1_excess_lo"]}
            first = min((r for r in sel if r["K1"] == "falsified"), key=lambda r: r["q"])
            summary["first_K1_falsified"] = first["q"]
            summary["K1_falsified_primes_le_100"] = [r["q"] for r in sel
                                                     if r["K1"] == "falsified" and r["q"] <= 100]
            summary["K2_falsified_primes_le_200"] = [r["q"] for r in sel
                                                     if r["K2"] == "falsified" and r["q"] <= 200]
        print(json.dumps(summary))
    for r in out:
        if r["class"] != "prime":
            print(json.dumps({key: r[key] for key in r if key not in ("source",)}))


if __name__ == "__main__":
    main()
