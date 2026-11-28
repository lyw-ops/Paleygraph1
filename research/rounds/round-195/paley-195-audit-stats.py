"""Round 195 audit of the call ns-regime-scan: recomputation of the statistics, and the
comparison with primes of matched size computed by the audit.

Reads (nothing is recomputed about theta here):
  research/paley-194-nsuniv-table.csv           8 old non-square orders (+ R194 comparison primes)
  research/paley-195-nsscan-run-*.csv           call 1 run files (both tau)
  research/paley-194-pscan-paley.csv            prime benchmark (P438: p >= 101; P120: range gt5000)
  research/paley-195-audit-primes.csv           audit primes, tau = 1e-4 brackets (if present)

Parts:
  1  the 19 delta enclosures rebuilt with own code; compared with the call's analysis.json
  2  T1a, T1b, S1 (scipy Mann-Whitney asymptotic as pre-registered) + a Monte Carlo
     permutation p-value as a second computation of the same test
  3  slope tests z_b, z_c as pre-registered; then audit variants: exact within-p
     permutation test, z with the noise scale taken from the non-square sample itself,
     leave-one-out
  4  descriptive statistics of the call; power of T1 at n1 = 19 (same seed)
  5  subsets of the non-square sample against P438
  6  audit primes: A1 (large primes vs P438), A2 (11 new non-squares vs large primes),
     RMS by group, trend of |delta| with n over all primes

Usage: .venv/bin/python -B research/paley-195-audit-stats.py [--power] > research/paley-195-audit-stats.json
"""

import csv
import glob
import itertools
import json
import sys
from fractions import Fraction
from math import isqrt, log, sqrt
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
R = ROOT / "research"
OLD = ["5^3", "13^3", "5^5", "17^3", "29^3", "37^3", "41^3", "5^7"]
NEW = ["53^3", "61^3", "13^5", "73^3", "89^3", "97^3", "101^3", "109^3", "17^5", "113^3", "5^9"]


def sq(n):
    s = isqrt(n * 10**40)
    return Fraction(s, 10**20), Fraction(s + 1, 10**20)


def mw(x, y):
    return float(stats.mannwhitneyu(x, y, alternative="two-sided", method="asymptotic", use_continuity=True).pvalue)


def mw_perm(x, y, reps=100000, seed=3):
    """Monte Carlo permutation p-value of the rank-sum statistic (two-sided, centred)."""
    rng = np.random.default_rng(seed)
    z = np.concatenate([x, y])
    ranks = stats.rankdata(z)
    n1 = len(x)
    obs = abs(ranks[:n1].sum() - n1 * (len(z) + 1) / 2)
    hits = 0
    for _ in range(reps):
        s = rng.choice(ranks, size=n1, replace=False).sum()
        hits += abs(s - n1 * (len(z) + 1) / 2) >= obs - 1e-9
    return (hits + 1) / (reps + 1)


def rms(x):
    return float(np.sqrt(np.mean(np.asarray(x) ** 2)))


def absint(a, b):
    if a >= 0:
        return a, b
    if b <= 0:
        return -b, -a
    return 0.0, max(-a, b)


def build_table():
    enc = {}
    for r in csv.DictReader(open(R / "paley-194-nsuniv-table.csv")):
        if r["order"] in OLD:
            enc[r["order"]] = {"p": int(r["p"]), "k": int(r["k"]), "n": int(r["n"]),
                               "lo": Fraction(r["theta_plus_lower_exact"]), "hi": Fraction(r["theta_plus_upper_exact"])}
    for f in sorted(glob.glob(str(R / "paley-195-nsscan-run-*.csv"))):
        for r in csv.DictReader(open(f)):
            o = r["order"]
            if o not in OLD + NEW:
                continue
            lo, hi = Fraction(r["plus_lower"]), Fraction(r["plus_upper"])
            # consistency of the row itself: upper = n / minus_lower
            assert hi == Fraction(int(r["n"])) / Fraction(r["minus_lower"])
            if o in enc:
                enc[o]["lo"], enc[o]["hi"] = max(enc[o]["lo"], lo), min(enc[o]["hi"], hi)
            else:
                enc[o] = {"p": int(r["p"]), "k": int(r["k"]), "n": int(r["n"]), "lo": lo, "hi": hi}
            assert enc[o]["lo"] <= enc[o]["hi"]
    rows = []
    for o in OLD + NEW:
        e = enc[o]
        s_lo, s_hi = sq(e["n"])
        d_lo, d_hi = float(e["lo"] - s_hi), float(e["hi"] - s_lo)
        rows.append({"order": o, "p": e["p"], "k": e["k"], "n": e["n"], "d_lo": d_lo, "d_hi": d_hi,
                     "d_mid": (d_lo + d_hi) / 2, "ratio_lo": float(e["lo"]) / sqrt(e["n"]),
                     "ratio_hi": float(e["hi"]) / sqrt(e["n"])})
    return rows


def t1(rows, ref):
    lo = np.array([r["d_lo"] for r in rows])
    hi = np.array([r["d_hi"] for r in rows])
    mid = (lo + hi) / 2
    ab = [absint(a, b) for a, b in zip(lo, hi)]
    return {"n1": len(rows), "n2": len(ref),
            "T1a_p_mid_min_max": [mw(np.abs(mid), np.abs(ref)), mw(np.array([a for a, _ in ab]), np.abs(ref)),
                                  mw(np.array([b for _, b in ab]), np.abs(ref))],
            "T1b_p_mid_lo_hi": [mw(mid, ref), mw(lo, ref), mw(hi, ref)]}


def slope(rows, sigma, use_abs, key="d_mid"):
    groups = {}
    for r in rows:
        v = abs(r[key]) if use_abs else r[key]
        groups.setdefault(r["p"], []).append((r["k"], v))
    sxx = num = 0.0
    for g in groups.values():
        kb = np.mean([k for k, _ in g])
        for k, v in g:
            sxx += (k - kb) ** 2
            num += (k - kb) * v
    b = num / sxx
    return {"slope": b, "Sxx": sxx, "z": b * sqrt(sxx) / sigma}


def slope_perm(rows, use_abs):
    """Exact permutation test: values permuted among k within each p (4! * 2 * 2 = 96)."""
    groups = {}
    for r in rows:
        groups.setdefault(r["p"], []).append((r["k"], abs(r["d_mid"]) if use_abs else r["d_mid"]))
    ks = {p: [k for k, _ in sorted(g)] for p, g in groups.items()}
    vs = {p: [v for _, v in sorted(g)] for p, g in groups.items()}

    def stat(assign):
        num = 0.0
        for p in ks:
            kb = np.mean(ks[p])
            num += sum((k - kb) * v for k, v in zip(ks[p], assign[p]))
        return num

    obs = stat(vs)
    ps = sorted(ks)
    allstats = []
    for combo in itertools.product(*[itertools.permutations(vs[p]) for p in ps]):
        allstats.append(stat(dict(zip(ps, combo))))
    allstats = np.array(allstats)
    return {"n_perm": len(allstats), "p_one_sided": float(np.mean(allstats >= obs - 1e-12)),
            "p_two_sided": float(np.mean(np.abs(allstats) >= abs(obs) - 1e-12))}


def power(p438, n1, transform, on_abs, reps=10000, seed=1950):
    rng = np.random.default_rng(seed)
    ref = np.abs(p438) if on_abs else p438
    hits = 0
    for _ in range(reps):
        draw = rng.choice(p438, size=n1, replace=True)
        draw = transform(np.abs(draw) if on_abs else draw)
        hits += mw(draw, ref) < 0.025
    return hits / reps


def main():
    out = {}
    bench = list(csv.DictReader(open(R / "paley-194-pscan-paley.csv")))
    p438 = np.array([float(r["delta"]) for r in bench if int(r["p"]) >= 101])
    p438_n = np.array([int(r["n"]) for r in bench if int(r["p"]) >= 101])
    p120 = np.array([float(r["delta"]) for r in bench if r["range"] == "gt5000"])
    out["benchmark"] = {"rows": len(bench), "max_p": max(int(r["p"]) for r in bench), "P438_N": len(p438),
                        "P438_n_range": [int(p438_n.min()), int(p438_n.max())], "P120_N": len(p120),
                        "P438_mean": float(p438.mean()), "P438_sd": float(np.std(p438, ddof=1)),
                        "P438_rms": rms(p438), "P438_median_abs": float(np.median(np.abs(p438))),
                        "P438_sd_abs": float(np.std(np.abs(p438), ddof=1)),
                        "P438_min_max": [float(p438.min()), float(p438.max())],
                        "P438_q05_q95": [float(x) for x in np.quantile(p438, [0.05, 0.95])],
                        "methods": sorted({r["method"] for r in bench})}
    # benchmark internal trend
    edges = [50, 500, 2000, 5000, 10000]
    out["benchmark"]["rms_by_n_bin"] = [
        {"n_from": a, "n_to": b, "N": int(((p438_n >= a) & (p438_n < b)).sum()),
         "rms": rms(p438[(p438_n >= a) & (p438_n < b)]),
         "median_abs": float(np.median(np.abs(p438[(p438_n >= a) & (p438_n < b)]))),
         "max_abs": float(np.max(np.abs(p438[(p438_n >= a) & (p438_n < b)])))}
        for a, b in zip(edges[:-1], edges[1:])]
    out["benchmark"]["spearman_abs_vs_n"] = [float(v) for v in stats.spearmanr(p438_n, np.abs(p438))]

    rows = build_table()
    out["table"] = rows
    call = json.load(open(R / "paley-195-nsscan-analysis.json"))
    ct = {r["order"]: r for r in call["table"]}
    out["table_max_abs_diff_vs_call"] = max(
        max(abs(r["d_lo"] - ct[r["order"]]["delta_enclosure_dec"][0]), abs(r["d_hi"] - ct[r["order"]]["delta_enclosure_dec"][1]))
        for r in rows)
    mid = np.array([r["d_mid"] for r in rows])

    out["T1_primary"] = t1(rows, p438)
    out["T1_primary"]["T1a_perm_mc_p_mid"] = mw_perm(np.abs(mid), np.abs(p438))
    out["T1_primary"]["T1b_perm_mc_p_mid"] = mw_perm(mid, p438)
    out["S1"] = t1([r for r in rows if r["n"] > 2500], p120)
    sd_d, sd_a = float(np.std(p438, ddof=1)), float(np.std(np.abs(p438), ddof=1))
    pts = [r for r in rows if r["p"] in (5, 13, 17)]
    out["T2"] = {"delta": slope(pts, sd_d, False), "abs_delta": slope(pts, sd_a, True),
                 "points": [[r["order"], r["k"], r["n"], r["d_mid"]] for r in pts]}
    # audit variants of the slope test
    ns_sd_abs = float(np.std(np.abs(mid), ddof=1))
    big = [r for r in rows if r["n"] > 40000]
    big_sd_abs = float(np.std([abs(r["d_mid"]) for r in big], ddof=1))
    out["T2_audit"] = {
        "exact_within_p_permutation_abs": slope_perm(pts, True),
        "exact_within_p_permutation_delta": slope_perm(pts, False),
        "z_abs_with_sigma_from_19_NS": slope(pts, ns_sd_abs, True)["z"], "sigma_abs_19_NS": ns_sd_abs,
        "z_abs_with_sigma_from_NS_n_gt_4e4": slope(pts, big_sd_abs, True)["z"], "sigma_abs_NS_n_gt_4e4": big_sd_abs,
        "z_abs_without_5^9": slope([r for r in pts if r["order"] != "5^9"], sd_a, True),
        "z_abs_without_17^5": slope([r for r in pts if r["order"] != "17^5"], sd_a, True),
        "z_abs_p5_only": slope([r for r in pts if r["p"] == 5], sd_a, True),
        "z_abs_without_p5": slope([r for r in pts if r["p"] != 5], sd_a, True),
    }
    # descriptive of the call
    rng = np.random.default_rng(195)
    boots = [rms(rng.choice(mid, size=len(mid), replace=True)) / rms(rng.choice(p438, size=len(p438), replace=True))
             for _ in range(10000)]
    q05, q95 = np.quantile(p438, [0.05, 0.95])
    outside = int(((mid < q05) | (mid > q95)).sum())
    out["descriptive"] = {
        "NS_mean": float(mid.mean()), "NS_sd": float(np.std(mid, ddof=1)), "NS_rms": rms(mid),
        "NS_median_abs": float(np.median(np.abs(mid))), "rms_ratio": rms(mid) / rms(p438),
        "rms_ratio_boot95": [float(x) for x in np.quantile(boots, [0.025, 0.975])],
        "KS": [float(v) for v in stats.ks_2samp(mid, p438)[:2]], "outside_band": outside,
        "binom_p": float(stats.binomtest(outside, len(mid), 0.10).pvalue),
        "spearman_delta_logn": [float(v) for v in stats.spearmanr([log(r["n"]) for r in rows], mid)],
        "spearman_abs_logn": [float(v) for v in stats.spearmanr([log(r["n"]) for r in rows], np.abs(mid))],
        "above_P438_max": [r["order"] for r in rows if r["d_lo"] > p438.max()],
        "ratio_range_new": [min(r["ratio_lo"] for r in rows if r["order"] in NEW),
                            max(r["ratio_hi"] for r in rows if r["order"] in NEW)],
        "max_abs_delta_upper": max(max(abs(r["d_lo"]), abs(r["d_hi"])) for r in rows)}
    if "--power" in sys.argv:
        out["power_n1_19"] = {"T1a_x2": power(p438, 19, lambda a: 2.0 * a, True),
                              "T1b_+0.36": power(p438, 19, lambda d: d + 0.36, False)}
    # subsets
    subsets = {"old_8": [r for r in rows if r["order"] in OLD], "new_11": [r for r in rows if r["order"] in NEW],
               "cubes_14": [r for r in rows if r["k"] == 3], "k_ge_5": [r for r in rows if r["k"] >= 5],
               "cubes_n_gt_4e4": [r for r in rows if r["k"] == 3 and r["n"] > 40000],
               "n_le_9996": [r for r in rows if r["n"] <= 9996], "n_gt_9996": [r for r in rows if r["n"] > 9996]}
    out["subsets_vs_P438"] = {
        name: {"N": len(sel), "rms": rms([r["d_mid"] for r in sel]),
               "median_abs": float(np.median([abs(r["d_mid"]) for r in sel])),
               "mw_abs_p": mw(np.abs([r["d_mid"] for r in sel]), np.abs(p438))}
        for name, sel in subsets.items()}
    cubes = [r for r in rows if r["k"] == 3]
    out["cubes_spearman_abs_vs_n"] = [float(v) for v in stats.spearmanr([r["n"] for r in cubes],
                                                                         [abs(r["d_mid"]) for r in cubes])]
    # Round 194 comparison primes with rational enclosures (selected ad hoc in Round 194)
    r194 = []
    for r in csv.DictReader(open(R / "paley-194-nsuniv-table.csv")):
        if int(r["k"]) == 1:
            n_ = int(r["n"])
            lo_, hi_ = Fraction(r["theta_plus_lower_exact"]), Fraction(r["theta_plus_upper_exact"])
            r194.append((n_, float((lo_ + hi_) / 2) - sqrt(n_)))
    r194_big = np.array([d for n_, d in r194 if n_ > 9996])
    out["R194_comparison_primes_n_gt_9996"] = {"N": len(r194_big), "n_range": [min(n_ for n_, _ in r194 if n_ > 9996),
                                                                              max(n_ for n_, _ in r194)],
                                               "rms": rms(r194_big), "median_abs": float(np.median(np.abs(r194_big))),
                                               "max_abs": float(np.max(np.abs(r194_big)))}
    loo = [mw(np.abs(np.delete(mid, i)), np.abs(p438)) for i in range(len(mid))]
    out["T1a_leave_one_out_p_max"] = [float(max(loo)), rows[int(np.argmax(loo))]["order"]]

    # POST HOC audit hypothesis H_F (formed after seeing all values; not a test): at q = p^k the
    # sign array is invariant under j -> p j (Frobenius), so the spectrum has n/(2k) free
    # values of multiplicity 2k instead of n/2 of multiplicity 2; if delta is a sum of
    # weakly dependent contributions of the distinct values, its scale is sqrt(k) times
    # the prime scale.  Check: delta / sqrt(k) against P438.
    kk = np.array([r["k"] for r in rows], dtype=float)
    norm = mid / np.sqrt(kk)
    sig_p = rms(p438)

    def ll(sig):
        sig = np.broadcast_to(np.asarray(sig, dtype=float), mid.shape)
        return float(np.sum(-0.5 * np.log(2 * np.pi * sig ** 2) - mid ** 2 / (2 * sig ** 2)))

    out["posthoc_frobenius_scaling"] = {
        "rms_delta_over_sqrt_k": rms(norm), "median_abs_delta_over_sqrt_k": float(np.median(np.abs(norm))),
        "P438_rms": sig_p,
        "mw_abs_normalised_vs_P438_p": mw(np.abs(norm), np.abs(p438)),
        "mw_normalised_vs_P438_p": mw(norm, p438),
        "rms_by_k": {str(int(k)): [int((kk == k).sum()), rms(mid[kk == k]), sig_p * sqrt(k)] for k in sorted(set(kk))},
        "slope_abs_normalised_z": slope([dict(r, d_mid=r["d_mid"] / sqrt(r["k"])) for r in pts], sd_a, True),
        "spearman_abs_normalised_vs_n": [float(v) for v in stats.spearmanr([r["n"] for r in rows], np.abs(norm))],
        "gauss_loglik_zero_mean": {"scale_P438": ll(sig_p), "scale_P438_times_sqrt_k": ll(sig_p * np.sqrt(kk)),
                                   "free_common_scale": ll(rms(mid))},
        "outside_scaled_5_95_band": int(np.sum((norm < q05x) | (norm > q95x))) if (q05x := float(np.quantile(p438, 0.05))) is not None and (q95x := float(np.quantile(p438, 0.95))) is not None else None,
    }
    # audit primes
    path = R / "paley-195-audit-primes.csv"
    if path.exists():
        pr = [r for r in csv.DictReader(open(path)) if r.get("delta_mid")]
        if pr:
            pm = np.array([float(r["delta_mid"]) for r in pr])
            plo = np.array([float(r["delta_lower"]) for r in pr])
            phi = np.array([float(r["delta_upper"]) for r in pr])
            pn = np.array([int(r["n"]) for r in pr])
            new = [r for r in rows if r["order"] in NEW]
            nm = np.array([r["d_mid"] for r in new])
            pab = [absint(a, b) for a, b in zip(plo, phi)]
            pamin, pamax = np.array([a for a, _ in pab]), np.array([b for _, b in pab])
            nab = [absint(r["d_lo"], r["d_hi"]) for r in new]
            A = {"N_primes": len(pr), "phases_done": sorted({int(r["phase"]) for r in pr}),
                 "all_signs_equal_theta_paley_sign": all(r["sign_equals_theta_paley_sign"] == "1" for r in pr),
                 "n_range": [int(pn.min()), int(pn.max())],
                 "max_enclosure_width": float(np.max(phi - plo)),
                 "primes_mean": float(pm.mean()), "primes_sd": float(np.std(pm, ddof=1)), "primes_rms": rms(pm),
                 "primes_rms_at_extremes": [float(np.sqrt(np.mean(pamin ** 2))), float(np.sqrt(np.mean(pamax ** 2)))],
                 "primes_median_abs": float(np.median(np.abs(pm))),
                 "primes_min_max": [float(pm.min()), float(pm.max())],
                 "primes_outside_P438_range": int(((pm > p438.max()) | (pm < p438.min())).sum()),
                 "primes_outside_P438_5_95_band": int(((pm < q05) | (pm > q95)).sum()),
                 "new11_rms": rms(nm), "new11_median_abs": float(np.median(np.abs(nm))),
                 "A1_large_primes_vs_P438_abs_p_mid_min_max": [mw(np.abs(pm), np.abs(p438)), mw(pamin, np.abs(p438)),
                                                              mw(pamax, np.abs(p438))],
                 "A1_large_primes_vs_P438_delta_p": mw(pm, p438),
                 "A2_new11_vs_large_primes_abs_p_mid": mw(np.abs(nm), np.abs(pm)),
                 "A2_extremes_p": [mw(np.array([a for a, _ in nab]), pamax), mw(np.array([b for _, b in nab]), pamin)],
                 "A2_new11_vs_large_primes_delta_p": mw(nm, pm),
                 "A2_perm_mc_p": mw_perm(np.abs(nm), np.abs(pm)),
                 "rms_ratio_new11_over_large_primes": rms(nm) / rms(pm),
                 "rms_ratio_large_primes_over_P438": rms(pm) / rms(p438)}
            rng = np.random.default_rng(1951)
            b1 = [rms(rng.choice(nm, len(nm))) / rms(rng.choice(pm, len(pm))) for _ in range(10000)]
            b2 = [rms(rng.choice(pm, len(pm))) / rms(rng.choice(p438, len(p438))) for _ in range(10000)]
            A["rms_ratio_new11_over_large_primes_boot95"] = [float(x) for x in np.quantile(b1, [0.025, 0.975])]
            A["rms_ratio_large_primes_over_P438_boot95"] = [float(x) for x in np.quantile(b2, [0.025, 0.975])]
            # F-type comparison of second moments (descriptive)
            # trend over all primes: P438 + audit primes
            alln = np.concatenate([p438_n, pn])
            alld = np.concatenate([p438, pm])
            A["all_primes_spearman_abs_vs_n"] = [float(v) for v in stats.spearmanr(alln, np.abs(alld))]
            A["audit_primes_spearman_abs_vs_n"] = [float(v) for v in stats.spearmanr(pn, np.abs(pm))]
            A["rms_by_matched_order"] = {}
            for name in NEW:
                sel = [float(r["delta_mid"]) for r in pr if r["matched_order"] == name]
                nsv = [r["d_mid"] for r in new if r["order"] == name][0]
                A["rms_by_matched_order"][name] = {"primes": [round(v, 4) for v in sel], "nonsquare": round(nsv, 4)}
            # fit |delta| scale ~ n^beta over all primes: regression of log|delta| on log n (descriptive)
            sl = stats.linregress(np.log(alln), np.log(np.abs(alld) + 1e-12))
            A["loglog_abs_delta_vs_n_all_primes"] = {"slope": float(sl.slope), "stderr": float(sl.stderr), "p": float(sl.pvalue)}
            # all 19 NS vs all primes (P438 + audit), and NS n>9996 (15) vs audit primes
            A["NS19_vs_all_primes_abs_p"] = mw(np.abs(mid), np.abs(alld))
            big15 = np.array([r["d_mid"] for r in rows if r["n"] > 9996])
            A["NS_n_gt_9996_vs_large_primes_abs_p"] = mw(np.abs(big15), np.abs(pm))
            A["NS_n_gt_9996_vs_R194big_plus_large_primes_abs_p"] = mw(np.abs(big15), np.abs(np.concatenate([r194_big, pm])))
            A["large_primes_incl_R194big_rms"] = rms(np.concatenate([r194_big, pm]))
            # power of A2 by simulation: n1 = 11 draws from the audit primes scaled by s, against the audit primes
            rngp = np.random.default_rng(1952)
            def pw(scale, reps=4000):
                hits = 0
                for _ in range(reps):
                    hits += mw(scale * np.abs(rngp.choice(pm, size=11, replace=True)), np.abs(pm)) < 0.025
                return hits / reps
            A["A2_power_scale_1.5_2_2.5"] = [pw(1.5), pw(2.0), pw(2.5)]
            # variance-ratio permutation test (difference of mean squares), two-sided
            rngv = np.random.default_rng(1953)
            pool = np.concatenate([nm, pm])
            obs = abs(np.mean(nm ** 2) - np.mean(pm ** 2))
            cnt = 0
            for _ in range(100000):
                perm = rngv.permutation(pool)
                cnt += abs(np.mean(perm[:len(nm)] ** 2) - np.mean(perm[len(nm):] ** 2)) >= obs
            A["A2_mean_square_permutation_p"] = (cnt + 1) / 100001
            # matched design (added by the audit after the plan; controls n exactly): for each new
            # order, the number of its matched primes with smaller |delta|; under exchangeability
            # this is uniform on {0..m}; exact null distribution of the sum by convolution.
            ranks, dist = {}, np.array([1.0])
            for r in new:
                sel = [abs(float(x["delta_mid"])) for x in pr if x["matched_order"] == r["order"]]
                if sel:
                    ranks[r["order"]] = [int(sum(v < abs(r["d_mid"]) for v in sel)), len(sel)]
                    dist = np.convolve(dist, np.full(len(sel) + 1, 1.0 / (len(sel) + 1)))
            S_obs = sum(v[0] for v in ranks.values())
            mean_null = float(np.dot(np.arange(len(dist)), dist))
            A["matched_rank_test"] = {"ranks_[below,of]": ranks, "sum": S_obs, "null_mean": mean_null,
                                      "p_upper": float(dist[S_obs:].sum()),
                                      "p_two_sided": float(sum(pv for i, pv in enumerate(dist)
                                                               if abs(i - mean_null) >= abs(S_obs - mean_null) - 1e-9))}
            # H_F on the matched sample: |delta_NS| / sqrt(k) against the matched primes
            nk = np.array([r["k"] for r in new], dtype=float)
            A["A2_normalised_by_sqrt_k_abs_p"] = mw(np.abs(nm) / np.sqrt(nk), np.abs(pm))
            A["new11_rms_normalised_by_sqrt_k"] = rms(nm / np.sqrt(nk))
            A["predicted_new11_rms_under_H_F"] = float(np.sqrt(np.mean(nk)) * rms(pm))
            A["values"] = [[r["matched_order"], int(r["p"]), int(r["n"]), round(float(r["delta_lower"]), 4),
                            round(float(r["delta_upper"]), 4)] for r in sorted(pr, key=lambda r: int(r["p"]))]
            out["audit_primes"] = A
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
