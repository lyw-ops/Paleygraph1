"""Round 194 audit: cross-checks between the audit's recomputations and the saved files of
the four calls.  Reads only; prints one JSON object.

Usage:  .venv/bin/python -B research/paley-194-audit-cross.py > research/paley-194-audit-cross.json
(run after the paley-194-audit-theta*.jsonl and paley-194-audit-bracket*.jsonl files exist)
"""

import csv
import importlib.util
import json
import sys
from fractions import Fraction
from math import ceil, isqrt, sqrt
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parent
ROOT = R.parent


def rows(name):
    with open(R / name) as fh:
        return list(csv.DictReader(fh))


def jl(name):
    p = R / name
    if not p.exists():
        return []
    out = []
    for line in open(p):
        line = line.strip()
        if line.startswith("{"):
            out.append(json.loads(line))
    return out


def is_prime(m):
    return m >= 2 and all(m % d for d in range(2, isqrt(m) + 1))


def main():
    out = {}
    # --- C1 enclosures (exact fractions, intersected over all saved rows) ---------------
    enc = {}
    for name in ("paley-194-nsuniv-lp-small.csv", "paley-194-nsuniv-lp-primes.csv",
                 "paley-194-nsuniv-lp-29_3-ipm.csv", "paley-194-nsuniv-smooth.csv",
                 "paley-194-nsuniv-smooth-primes.csv"):
        for r in rows(name):
            pl, pu = Fraction(r["plus_lower"]), Fraction(r["plus_upper"])
            ml, mu = Fraction(r["minus_lower"]), Fraction(r["minus_upper"])
            n = int(r["n"])
            ok = (pl <= pu and ml <= mu and pu == Fraction(n) / ml and mu == Fraction(n) / pl)
            e = enc.setdefault(r["order"], {"n": n, "pl": pl, "pu": pu, "ml": ml, "mu": mu, "ok": True, "rows": 0})
            e["pl"], e["pu"] = max(e["pl"], pl), min(e["pu"], pu)
            e["ml"], e["mu"] = max(e["ml"], ml), min(e["mu"], mu)
            e["ok"] = e["ok"] and ok and e["pl"] <= e["pu"]
            e["rows"] += 1
    out["c1_enclosures_internally_consistent"] = all(e["ok"] for e in enc.values())
    out["c1_orders"] = len(enc)
    # square controls: exact value inside
    sq = {}
    for o, r in (("7^2", 7), ("13^2", 13), ("3^6", 27)):
        e = enc[o]
        sq[o] = {"plus_contains_r_minus_1": bool(e["pl"] <= r - 1 <= e["pu"]),
                 "minus_contains_(r+1)/2": bool(e["ml"] <= Fraction(r + 1, 2) <= e["mu"]),
                 "width": float(e["pu"] - e["pl"])}
    out["c1_square_controls"] = sq
    # product: lower_plus * lower_minus <= n (necessary for both to be valid)
    out["c1_lower_product_le_n"] = all(e["pl"] * e["ml"] <= e["n"] for e in enc.values())
    out["c1_widths"] = {o: float(e["pu"] - e["pl"]) for o, e in enc.items() if "^" in o}
    # --- audit recomputations against C1 --------------------------------------------------
    mine = {}
    for name in ("paley-194-audit-theta-small.jsonl", "paley-194-audit-theta-mid.jsonl",
                 "paley-194-audit-theta-primes.jsonl"):
        for r in jl(name):
            mine[r["order"]] = r
    cmp1 = {}
    for o, r in mine.items():
        if o in enc:
            e = enc[o]
            d = {"audit_dual_plus": r["theta_plus_dual"], "audit_dual_minus": r["theta_minus_dual"],
                 "c1_plus": [float(e["pl"]), float(e["pu"])],
                 "dual_plus_inside_c1": bool(float(e["pl"]) - 1e-7 <= r["theta_plus_dual"] <= float(e["pu"]) + 1e-7),
                 "dual_minus_inside_c1": bool(float(e["ml"]) - 1e-7 <= r["theta_minus_dual"] <= float(e["mu"]) + 1e-7),
                 "audit_product_minus_n": r["product_minus_n"]}
            if "plus_lower" in r:
                apl, apu = Fraction(r["plus_lower"]), Fraction(r["plus_upper"])
                d["rigorous_intervals_intersect"] = bool(max(apl, e["pl"]) <= min(apu, e["pu"]))
                d["audit_plus"] = [float(apl), float(apu)]
            cmp1[o] = d
    out["audit_vs_c1"] = cmp1
    br = {}
    for name in ("paley-194-audit-bracket-29_3.jsonl", "paley-194-audit-bracket-smooth.jsonl"):
        for r in jl(name):
            e = enc[r["order"]]
            apl, apu = Fraction(r["plus_lower_exact"]), Fraction(r["plus_upper_exact"])
            br[r["order"]] = {"mode": r["mode"], "tau": r["tau"], "audit_plus": [r["plus_lower"], r["plus_upper"]],
                              "c1_plus": [float(e["pl"]), float(e["pu"])],
                              "intersect": bool(max(apl, e["pl"]) <= min(apu, e["pu"])),
                              "c1_inside_audit": bool(apl <= e["pl"] and e["pu"] <= apu),
                              "audit_width": r["width_plus"], "theta_tau": r["theta_tau"]}
    out["audit_brackets_vs_c1"] = br
    # --- comparison primes of C1: rule and summary -----------------------------------------
    tab = rows("paley-194-nsuniv-table.csv")
    pr = [(int(r["q"]), (float(r["diff_lower"]) + float(r["diff_upper"])) / 2) for r in tab if r["k"] == "1"]
    v = np.array([x[1] for x in pr])
    ns = np.array([(float(r["diff_lower"]) + float(r["diff_upper"])) / 2 for r in tab
                   if int(r["k"]) >= 3 and int(r["k"]) % 2 == 1])
    big = np.array([x[1] for x in pr if x[0] > 20000])
    out["c1_primes"] = {"count": len(pr), "mean": float(v.mean()), "rms": float(sqrt(np.mean(v ** 2))),
                        "min": float(v.min()), "max": float(v.max()),
                        "count_gt_20000": len(big), "mean_gt_20000": float(big.mean()),
                        "se_gt_20000": float(big.std(ddof=1) / sqrt(len(big))),
                        "nonsquare_mean": float(ns.mean()), "nonsquare_rms": float(sqrt(np.mean(ns ** 2)))}
    nearest = {}
    for q in (125, 2197, 3125, 4913, 24389, 50653, 68921, 78125):
        below = next(p for p in range(q - 1, 4, -1) if p % 4 == 1 and is_prime(p))
        above = next(p for p in range(q + 1, 2 * q) if p % 4 == 1 and is_prime(p))
        used = sorted(x[0] for x in pr)
        nearest[q] = {"nearest_below": below, "nearest_above": above,
                      "both_used": below in used and above in used}
    out["c1_nearest_primes_rule"] = nearest
    extra = sorted(x[0] for x in pr if x[0] > 20000 and not any(x[0] in (d["nearest_below"], d["nearest_above"]) for d in nearest.values()))
    firsts = {}
    for base in (24000, 50000, 70000, 78300):
        firsts[base] = [p for p in range(base, base + 400) if p % 4 == 1 and is_prime(p)][:3]
    out["c1_extra_primes"] = {"used": extra, "first_three_1mod4_primes_from_round_bases": firsts}
    # --- audit primes against C2 and the saved tables ---------------------------------------
    pal = {int(r["p"]): r for r in rows("paley-194-pscan-paley.csv")}
    saved = {}
    for name in ("theta-certified.csv", "theta-large.csv"):
        with open(ROOT / "data" / name) as fh:
            for r in csv.DictReader(fh):
                saved[int(r["p"])] = (float(r["theta_complement"]), float(r["theta_local"]))
    d2, worst, worst_saved, worst_minus = {}, 0.0, 0.0, 0.0
    for o, r in mine.items():
        if "^" in o:
            continue
        p = int(o)
        if p in pal:
            diff = abs(r["theta_plus_dual"] - float(pal[p]["theta_plus"]))
            worst = max(worst, diff)
            if pal[p]["theta_minus"]:
                worst_minus = max(worst_minus, abs(r["theta_minus_dual"] - float(pal[p]["theta_minus"])))
            d2[p] = round(r["delta"], 6)
        if p in saved:
            worst_saved = max(worst_saved, abs(r["theta_plus_dual"] - saved[p][0]), abs(r["theta_minus_dual"] - saved[p][1]))
    out["audit_vs_c2"] = {"primes_compared": len(d2), "max_abs_diff_theta_plus": worst,
                          "max_abs_diff_theta_minus": worst_minus,
                          "max_abs_diff_vs_saved_tables": worst_saved, "delta_by_prime": d2}
    b = jl("paley-194-audit-bracket-19661.jsonl")
    if b:
        b = b[0]
        out["audit_19661"] = {"audit_plus": [b["plus_lower"], b["plus_upper"]], "scan_theta_plus": float(pal[19661]["theta_plus"]),
                              "inside": bool(b["plus_lower"] <= float(pal[19661]["theta_plus"]) <= b["plus_upper"]),
                              "delta": [b["delta_lower"], b["delta_upper"]]}
    # --- reproduce some random draws of C2 with the audit LP ---------------------------------
    spec = importlib.util.spec_from_file_location("scan", R / "paley-194-pscan-scan.py")
    sys.path.insert(0, str(ROOT))
    scan = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(scan)
    spec2 = importlib.util.spec_from_file_location("audit_theta", R / "paley-194-audit-theta.py")
    AT = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(AT)
    rnd = {(int(r["p_ref"]), int(r["draw"])): r for r in rows("paley-194-pscan-random.csv")}
    mt = {(int(r["p_ref"]), int(r["draw"])): r for r in rows("paley-194-pscan-random-matched.csv")}
    rep = {}
    for key in ((101, 0), (1009, 0), (1009, 7), (2017, 3), (2861, 0), (4001, 11)):
        p, i = key
        eps = scan.random_sign((p - 1) // 2, p, i).astype(int)
        val = AT.lp_dual(eps, 1)
        rep[f"random_{p}_{i}"] = {"audit": val, "saved": float(rnd[key]["theta_plus"]),
                                  "abs_diff": abs(val - float(rnd[key]["theta_plus"])),
                                  "half_bit_ok": int(eps[len(eps) // 2]) == int(rnd[key]["half_bit"])}
    for key in ((1009, 0), (2017, 5), (4001, 0)):
        p, i = key
        eps = scan.matched_sign(p, i).astype(int)
        val = AT.lp_dual(eps, 1)
        rep[f"matched_{p}_{i}"] = {"audit": val, "saved": float(mt[key]["theta_plus"]),
                                   "abs_diff": abs(val - float(mt[key]["theta_plus"]))}
    out["c2_random_draws_reproduced"] = rep
    # fairness of the independent-bit model over the paired draws
    plus = tot = half_plus = 0
    for (p, i), r in rnd.items():
        if i == 0 and p >= 101:
            n = (p - 1) // 2
            plus += int(r["support_plus"]) - (r["half_bit"] == "1")
            tot += n // 2 - 1
            half_plus += r["half_bit"] == "1"
    out["c2_random_fairness"] = {"plus_pair_fraction": plus / tot, "pairs": tot,
                                 "half_bit_plus": half_plus}
    # --- Yip Theorem 1.7 arithmetic quoted in C4 ----------------------------------------------
    yip = {}
    for p, s in ((5, 1), (5, 2), (5, 3), (13, 1), (17, 1), (29, 1), (37, 1), (41, 1)):
        q = p ** (2 * s + 1)
        b1 = p ** s * ceil(sqrt(p / 2))
        b2 = sqrt(q / 2) + (p ** s + 1) / 4 + sqrt(2 * p) / 32 * p ** (s - 1)
        e = enc.get(f"{p}^{2 * s + 1}")
        yip[f"{p}^{2 * s + 1}"] = {"yip_bound": min(b1, b2), "ratio_to_sqrt_q_over_2": min(b1, b2) / sqrt(q / 2),
                                   "one_plus_theta_plus_upper": None if e is None else float(1 + e["pu"]),
                                   "theta_minus_upper": None if e is None else float(e["mu"]),
                                   "sqrt_q_over_2": sqrt(q / 2)}
    out["yip_thm_1_7_vs_theta"] = yip
    # Gaar-Pucher table value at q = 125
    e = enc["5^3"]
    out["gaar_pucher_125"] = {"published_b_M": 8.57, "c1_one_plus_theta_plus": [float(1 + e["pl"]), float(1 + e["pu"])],
                              "agree_to_4_decimals": bool(round(float(1 + e["pl"]), 4) == 8.57 == round(float(1 + e["pu"]), 4))}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
