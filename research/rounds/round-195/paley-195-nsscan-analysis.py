"""Round 195 (ns-regime-scan): the pre-registered tests of research/paley-195-nsscan-prereg.md.

  --design   uses only the prime benchmark research/paley-194-pscan-paley.csv: benchmark
             summaries, the power of T1a/T1b by simulation (10^4 replicates, seed 1950)
             for n1 = 19 (and 15..18), and the design MDE of the slope test.  No
             non-square value is read.
  (default)  reads the Round 194 table research/paley-194-nsuniv-table.csv (8 old orders,
             exact fractions) and the Round 195 run CSVs given on the command line
             (intersection of all certified enclosures per order), forms the delta
             enclosures with rational sqrt(n) bounds, and evaluates T1a, T1b, S1, the
             slope tests z_b, z_c with the interval-robustness rule, and the descriptive
             statistics.  Output: one JSON document on stdout.

All test statistics are floating computations on the enclosure midpoints / endpoints;
the enclosures themselves are exact rationals.
"""

import argparse
import csv
import json
import sys
from fractions import Fraction
from math import isqrt, log, sqrt
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
BENCH = ROOT / "research" / "paley-194-pscan-paley.csv"
OLD = ROOT / "research" / "paley-194-nsuniv-table.csv"
OLD_ORDERS = ["5^3", "13^3", "5^5", "17^3", "29^3", "37^3", "41^3", "5^7"]
NEW_ORDERS = ["53^3", "61^3", "73^3", "89^3", "97^3", "101^3", "109^3", "113^3", "13^5", "17^5", "5^9"]
ALPHA = 0.025
Z_CRIT = 2.241402727604947  # two-sided 0.025
Z_POW = 0.8416212335729143  # 80% power


def benchmark():
    rows = list(csv.DictReader(open(BENCH)))
    p438 = np.array([float(r["delta"]) for r in rows if int(r["p"]) >= 101])
    p120 = np.array([float(r["delta"]) for r in rows if r["range"] == "gt5000"])
    assert len(p438) == 438 and len(p120) == 120
    return p438, p120


def mwu(x, y):
    return float(stats.mannwhitneyu(x, y, alternative="two-sided", method="asymptotic",
                                    use_continuity=True).pvalue)


def power(p438, n1, transform, on_abs, reps=10000, seed=1950):
    rng = np.random.default_rng(seed)
    ref = np.abs(p438) if on_abs else p438
    hits = 0
    for _ in range(reps):
        draw = rng.choice(p438, size=n1, replace=True)
        draw = transform(np.abs(draw) if on_abs else draw)
        hits += mwu(draw, ref) < ALPHA
    return hits / reps


def design():
    p438, p120 = benchmark()
    sd_d = float(np.std(p438, ddof=1))
    sd_a = float(np.std(np.abs(p438), ddof=1))
    out = {
        "benchmark": {"P438": {"N": 438, "mean": float(p438.mean()), "sd": sd_d,
                               "rms": float(np.sqrt(np.mean(p438 ** 2))),
                               "median_abs": float(np.median(np.abs(p438))), "sd_abs": sd_a,
                               "q05": float(np.quantile(p438, 0.05)), "q95": float(np.quantile(p438, 0.95)),
                               "min": float(p438.min()), "max": float(p438.max())},
                      "P120": {"N": 120, "mean": float(p120.mean()), "sd": float(np.std(p120, ddof=1)),
                               "rms": float(np.sqrt(np.mean(p120 ** 2))),
                               "median_abs": float(np.median(np.abs(p120)))}},
        "power_T1": {},
    }
    for n1 in (19, 18, 17, 16, 15):
        out["power_T1"][str(n1)] = {
            "T1a_scale_1.3": power(p438, n1, lambda a: 1.3 * a, True),
            "T1a_scale_1.5": power(p438, n1, lambda a: 1.5 * a, True),
            "T1a_scale_2": power(p438, n1, lambda a: 2.0 * a, True),
            "T1b_shift_0.18": power(p438, n1, lambda d: d + 0.18, False),
            "T1b_shift_0.36": power(p438, n1, lambda d: d + 0.36, False),
            "size_check_T1a_null": power(p438, n1, lambda a: a, True),
        }
    sxx = 24.0
    mde_b = (Z_CRIT + Z_POW) * sd_d / sqrt(sxx)
    mde_c = (Z_CRIT + Z_POW) * sd_a / sqrt(sxx)
    rng_full = float(p438.max() - p438.min())
    out["design_T2"] = {"Sxx_all_8_points": sxx, "sigma_delta": sd_d, "sigma_abs_delta": sd_a,
                        "MDE_b_per_k": mde_b, "MDE_b_over_k_span_6": 6 * mde_b,
                        "MDE_c_per_k": mde_c, "MDE_c_over_k_span_6": 6 * mde_c,
                        "P438_full_range": rng_full, "adequate": bool(6 * mde_b <= rng_full)}
    return out


# ---------------------------------------------------------------- data

def sqrt_bounds(n):
    s = isqrt(n * 10**40)
    return Fraction(s, 10**20), Fraction(s + 1, 10**20)


def old_enclosures():
    rows = {r["order"]: r for r in csv.DictReader(open(OLD))}
    out = {}
    for o in OLD_ORDERS:
        r = rows[o]
        out[o] = {"n": int(r["n"]), "p": int(r["p"]), "k": int(r["k"]),
                  "lo": Fraction(r["theta_plus_lower_exact"]), "hi": Fraction(r["theta_plus_upper_exact"]),
                  "source": "R194 table (" + r["tightest_method"] + ")"}
    return out


def new_enclosures(files):
    out = {}
    for f in files:
        for r in csv.DictReader(open(f)):
            o = r["order"]
            n = int(r["n"])
            lo, hi = Fraction(r["plus_lower"]), Fraction(r["plus_upper"])
            lom, him = Fraction(r["minus_lower"]), Fraction(r["minus_upper"])
            e = out.setdefault(o, {"n": n, "p": int(r["p"]), "k": int(r["k"]), "lo": lo, "hi": hi,
                                   "lom": lom, "him": him, "source": []})
            e["lo"], e["hi"] = max(e["lo"], lo), min(e["hi"], hi)
            e["lom"], e["him"] = max(e["lom"], lom), min(e["him"], him)
            e["source"].append(f"{Path(f).name}:tau={r['tau']}")
            assert e["lo"] <= e["hi"] and e["lom"] <= e["him"], f"empty intersection at {o}"
    return out


def delta_interval(e):
    sl, su = sqrt_bounds(e["n"])
    return e["lo"] - su, e["hi"] - sl


def abs_interval(a, b):
    if a >= 0:
        return a, b
    if b <= 0:
        return -b, -a
    return 0.0, max(-a, b)


def classify(ps):
    sig = [p < ALPHA for p in ps]
    return "significant" if all(sig) else ("not significant" if not any(sig) else "mixed")


def t1(ns, ref):
    """ns: list of (lo, hi) delta intervals (floats). ref: benchmark deltas."""
    lo = np.array([a for a, _ in ns])
    hi = np.array([b for _, b in ns])
    mid = (lo + hi) / 2
    ab = [abs_interval(a, b) for a, b in ns]
    amin = np.array([a for a, _ in ab])
    amax = np.array([b for _, b in ab])
    aref = np.abs(ref)
    t1a = [mwu(np.abs(mid), aref), mwu(amin, aref), mwu(amax, aref)]
    t1b = [mwu(mid, ref), mwu(lo, ref), mwu(hi, ref)]
    return {"n1": len(ns), "n2": len(ref),
            "T1a_p_mid_min_max": t1a, "T1a": classify(t1a),
            "T1b_p_mid_lo_hi": t1b, "T1b": classify(t1b)}


def slope_test(points, sigma, use_abs):
    """points: list of (p, k, lo, hi).  Common slope, separate intercepts per p."""
    groups = {}
    for p, k, lo, hi in points:
        if use_abs:
            lo, hi = abs_interval(lo, hi)
        groups.setdefault(p, []).append((k, lo, hi))
    sxx = 0.0
    coef = []
    for p, g in groups.items():
        kbar = np.mean([k for k, _, _ in g])
        for k, lo, hi in g:
            c = k - kbar
            sxx += c * c
            coef.append((c, lo, hi))
    mid = sum(c * (lo + hi) / 2 for c, lo, hi in coef) / sxx
    bmax = sum(c * (hi if c > 0 else lo) for c, lo, hi in coef) / sxx
    bmin = sum(c * (lo if c > 0 else hi) for c, lo, hi in coef) / sxx
    zs = [b * sqrt(sxx) / sigma for b in (mid, bmin, bmax)]
    sig = [abs(z) > Z_CRIT for z in zs]
    cls = "significant" if all(sig) else ("not significant" if not any(sig) else "mixed")
    mde = (Z_CRIT + Z_POW) * sigma / sqrt(sxx)
    return {"Sxx": sxx, "slope_mid_min_max": [mid, bmin, bmax], "z_mid_min_max": zs,
            "class": cls, "MDE_per_k": mde, "groups": {str(p): len(g) for p, g in groups.items()}}


def evaluate(files):
    p438, p120 = benchmark()
    encl = old_enclosures()
    new = new_enclosures(files)
    table = []
    for o in OLD_ORDERS + NEW_ORDERS:
        if o in new and o in encl:  # re-certified old order: intersect
            e = dict(encl[o])
            e["lo"], e["hi"] = max(e["lo"], new[o]["lo"]), min(e["hi"], new[o]["hi"])
            assert e["lo"] <= e["hi"]
            e["source"] = e["source"] + " + " + ";".join(new[o]["source"])
        elif o in encl:
            e = encl[o]
        elif o in new:
            e = new[o]
            e = dict(e, source=";".join(e["source"]))
        else:
            table.append({"order": o, "certified": False})
            continue
        dl, du = delta_interval(e)
        row = {"order": o, "certified": True, "p": e["p"], "k": e["k"], "n": e["n"],
               "theta_plus": [str(e["lo"]), str(e["hi"])],
               "theta_plus_dec": [float(e["lo"]), float(e["hi"])],
               "delta_enclosure_dec": [float(dl), float(du)], "delta_mid": float((dl + du) / 2),
               "width": float(du - dl), "ratio_dec": [float(e["lo"]) / sqrt(e["n"]), float(e["hi"]) / sqrt(e["n"])],
               "source": e["source"]}
        if "lom" in e:
            row["theta_minus_dec"] = [float(e["lom"]), float(e["him"])]
        table.append(row)
    cert = [r for r in table if r["certified"]]
    ns = [tuple(r["delta_enclosure_dec"]) for r in cert]
    out = {"table": table, "n_certified": len(cert)}
    out["T1_primary"] = t1(ns, p438)
    big = [tuple(r["delta_enclosure_dec"]) for r in cert if r["n"] > 2500]
    out["S1"] = t1(big, p120)
    sd_d = float(np.std(p438, ddof=1))
    sd_a = float(np.std(np.abs(p438), ddof=1))
    pts = [(r["p"], r["k"], *r["delta_enclosure_dec"]) for r in cert if r["p"] in (5, 13, 17)]
    out["T2_delta"] = slope_test(pts, sd_d, False)
    out["T2_abs_delta"] = slope_test(pts, sd_a, True)
    out["T2_points"] = [{"order": r["order"], "k": r["k"], "delta_mid": r["delta_mid"]}
                        for r in cert if r["p"] in (5, 13, 17)]
    five = sorted([r for r in cert if r["p"] == 5], key=lambda r: r["k"])
    if len(five) >= 3:
        out["desc_5k_spearman_delta"] = list(map(float, stats.spearmanr([r["k"] for r in five],
                                                                        [r["delta_mid"] for r in five])))
        out["desc_5k_spearman_abs"] = list(map(float, stats.spearmanr([r["k"] for r in five],
                                                                      [abs(r["delta_mid"]) for r in five])))
    # descriptive
    mid = np.array([r["delta_mid"] for r in cert])
    rng = np.random.default_rng(195)
    boots = []
    for _ in range(10000):
        a = rng.choice(mid, size=len(mid), replace=True)
        b = rng.choice(p438, size=len(p438), replace=True)
        boots.append(np.sqrt(np.mean(a ** 2)) / np.sqrt(np.mean(b ** 2)))
    q05, q95 = np.quantile(p438, [0.05, 0.95])
    outside = int(((mid < q05) | (mid > q95)).sum())
    out["descriptive"] = {
        "NS_mean": float(mid.mean()), "NS_sd": float(np.std(mid, ddof=1)),
        "NS_rms": float(np.sqrt(np.mean(mid ** 2))), "NS_median_abs": float(np.median(np.abs(mid))),
        "NS_min": float(mid.min()), "NS_max": float(mid.max()),
        "P438_rms": float(np.sqrt(np.mean(p438 ** 2))), "P438_mean": float(p438.mean()),
        "P438_median_abs": float(np.median(np.abs(p438))),
        "rms_ratio": float(np.sqrt(np.mean(mid ** 2)) / np.sqrt(np.mean(p438 ** 2))),
        "rms_ratio_boot95": [float(x) for x in np.quantile(boots, [0.025, 0.975])],
        "KS_delta": [float(v) for v in stats.ks_2samp(mid, p438)[:2]],
        "outside_P438_5_95_band": outside, "band": [float(q05), float(q95)],
        "outside_binomial_two_sided_p": float(stats.binomtest(outside, len(mid), 0.10).pvalue),
        "spearman_delta_vs_logn": [float(v) for v in stats.spearmanr([log(r["n"]) for r in cert], mid)],
        "spearman_absdelta_vs_logn": [float(v) for v in stats.spearmanr([log(r["n"]) for r in cert], np.abs(mid))],
    }
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("runs", nargs="*")
    ap.add_argument("--design", action="store_true")
    args = ap.parse_args()
    res = design() if args.design else evaluate(args.runs)
    json.dump(res, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
