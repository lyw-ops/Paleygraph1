"""Round 194 audit: independent recomputation of the statistics that carry the verdict of
the prime-fluctuation scan, from its saved CSVs (own code; does not import the scan's
analysis script).  Floating statistics; evidence only.

Usage:  .venv/bin/python -B research/paley-194-audit-pscan.py > research/paley-194-audit-pscan.json
"""

import csv
import json
from math import log, sqrt
from pathlib import Path

import numpy as np
from scipy import stats

R = Path(__file__).resolve().parent
ROOT = R.parent


def rows(name):
    with open(R / name) as fh:
        return list(csv.DictReader(fh))


def divisors(m):
    return [d for d in range(1, m + 1) if m % d == 0]


def prime_factors(m):
    out, d = [], 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def partial_spearman(y, x, z):
    ry, rx, rz = (stats.rankdata(v) for v in (y, x, z))
    A = np.c_[np.ones(len(rz)), rz]
    ey = ry - A @ np.linalg.lstsq(A, ry, rcond=None)[0]
    ex = rx - A @ np.linalg.lstsq(A, rx, rcond=None)[0]
    r = float(np.corrcoef(ey, ex)[0, 1])
    # t-test for a partial correlation with one control (not the report's permutation test)
    dof = len(y) - 3
    t = r * sqrt(dof / (1 - r * r))
    return r, float(2 * stats.t.sf(abs(t), dof))


def main():
    out = {}
    pal = sorted(rows("paley-194-pscan-paley.csv"), key=lambda r: int(r["p"]))
    P = np.array([int(r["p"]) for r in pal])
    N = np.array([int(r["n"]) for r in pal])
    TH = np.array([float(r["theta_plus"]) for r in pal])
    D = TH - np.sqrt(N)
    out["rows"] = {"all": len(P), "le5000": int((P <= 5000).sum()), "gt5000": int((P > 5000).sum()),
                   "all_1mod4": bool(np.all(P % 4 == 1)), "n_ok": bool(np.all(N == (P - 1) // 2)),
                   "max_abs_delta_column_error": float(np.max(np.abs(D - np.array([float(r["delta"]) for r in pal]))))}
    # completeness of the full range
    expect = [p for p in range(5, 5001) if p % 4 == 1 and all(p % d for d in range(2, int(p ** .5) + 1))]
    out["rows"]["le5000_complete"] = sorted(P[P <= 5000].tolist()) == expect
    pool = [p for p in range(5001, 20001) if p % 4 == 1 and all(p % d for d in range(2, int(p ** .5) + 1))]
    perm = np.random.default_rng(194).permutation(len(pool))
    out["rows"]["gt5000_is_first_120_of_seeded_permutation"] = sorted(pool[i] for i in perm[:120]) == sorted(P[P > 5000].tolist())
    out["rows"]["eligible_gt5000"] = len(pool)

    prim = P >= 101
    d = D[prim]
    out["delta_primary"] = {"N": int(prim.sum()), "mean": float(d.mean()), "se": float(d.std(ddof=1) / sqrt(len(d))),
                            "sd": float(d.std(ddof=1)), "rms": float(sqrt(np.mean(d ** 2))),
                            "quantiles_5_25_50_75_95": [float(x) for x in np.quantile(d, [.05, .25, .5, .75, .95])],
                            "min": [float(d.min()), int(P[prim][d.argmin()])],
                            "max": [float(d.max()), int(P[prim][d.argmax()])],
                            "frac_positive": float((d > 0).mean()),
                            "median_abs": float(np.median(np.abs(d))), "mean_abs": float(np.mean(np.abs(d))),
                            "t_test_mean_zero_p": float(stats.ttest_1samp(d, 0).pvalue),
                            "sign_test_p": float(stats.binomtest(int((d > 0).sum()), len(d), 0.5).pvalue)}
    bins = [(101, 999), (1000, 2499), (2500, 5000), (5001, 10000), (10001, 20000)]
    out["bins"] = {}
    for lo, hi in bins:
        s = (P >= lo) & (P <= hi)
        x = D[s]
        out["bins"][f"{lo}-{hi}"] = {"N": int(s.sum()), "mean": float(x.mean()), "se": float(x.std(ddof=1) / sqrt(len(x))),
                                     "sd": float(x.std(ddof=1)), "median_abs": float(np.median(np.abs(x))),
                                     "mean_times_sqrt_n": float(np.mean(x * np.sqrt(N[s])))}
    out["trend"] = {"spearman_p_absdelta": [float(v) for v in stats.spearmanr(P[prim], np.abs(d))],
                    "spearman_p_delta": [float(v) for v in stats.spearmanr(P[prim], d)]}

    # covariates, own computation
    m0 = N / np.sqrt(P)
    a1, a2, b1, b2 = [], [], [], []
    for p, n, m in zip(P, N, m0):
        dv = divisors(int(n))
        a1.append(int(any(m / 1.5 <= x <= 1.5 * m for x in dv)))
        a2.append(min(abs(log(x / m)) for x in dv))
        pf = prime_factors(int(p) + 1)
        b1.append(len(pf))
        b2.append(log(max(pf)) / log(p + 1))
    ell = np.log(TH / np.sqrt(N))
    out["covariates"] = {}
    for name, x in (("a1", a1), ("a2", a2), ("b1", b1), ("b2", b2)):
        x = np.array(x, dtype=float)[prim]
        for resp, y in (("delta", d), ("absell", np.abs(ell[prim]))):
            r, pv = partial_spearman(y, x, N[prim].astype(float))
            out["covariates"][f"{name}_{resp}"] = {"partial_rho": r, "p_t": pv}
    out["covariates"]["a1_share"] = float(np.mean(np.array(a1)[prim]))

    # random model, paired draw 0
    rnd = rows("paley-194-pscan-random.csv")
    r0 = {int(r["p_ref"]): r for r in rnd if r["draw"] == "0"}
    pp = np.array([p for p in P[prim] if p in r0])
    dp = np.array([D[list(P).index(p)] for p in pp])
    dr = np.array([float(r0[p]["theta_plus"]) - sqrt((p - 1) // 2) for p in pp])
    rng = np.random.default_rng(20261124)
    boot, bsd = [], []
    for _ in range(4000):
        b = rng.integers(0, len(pp), len(pp))
        boot.append(np.median(np.abs(dp[b])) / np.median(np.abs(dr[b])))
        bsd.append(dp[b].std(ddof=1) / dr[b].std(ddof=1))
    out["random_paired"] = {"N": len(pp), "median_abs_paley": float(np.median(np.abs(dp))),
                            "median_abs_random": float(np.median(np.abs(dr))),
                            "ratio": float(np.median(np.abs(dp)) / np.median(np.abs(dr))),
                            "ratio_ci95": [float(np.quantile(boot, .025)), float(np.quantile(boot, .975))],
                            "sd_random": float(dr.std(ddof=1)), "sd_ratio": float(dp.std(ddof=1) / dr.std(ddof=1)),
                            "sd_ratio_ci95": [float(np.quantile(bsd, .025)), float(np.quantile(bsd, .975))],
                            "mean_random": float(dr.mean()), "median_random": float(np.median(dr)),
                            "random_rows_total": len(rnd)}
    # degree regression in the independent-bit model, in units of ELEMENTS of D_+
    nn = (pp - 1) // 2
    sup = np.array([int(r0[p]["support_plus"]) for p in pp])  # j in 1..n/2 with eps = +1
    hb = np.array([int(r0[p]["half_bit"]) for p in pp])
    elements = 2 * sup - (hb == 1)  # number of +1 elements in Z/n minus {0}
    x = (elements - (nn - 1) / 2) / np.sqrt(nn)
    slope, icpt = np.polyfit(x, dr, 1)
    resid = dr - (slope * x + icpt)
    out["degree_regression"] = {"pearson": float(np.corrcoef(x, dr)[0, 1]), "slope_per_element_over_sqrt_n": float(slope),
                                "intercept": float(icpt), "resid_sd": float(resid.std(ddof=2)),
                                "note": "Paley has (n-2)/2 plus elements: 1/2 element below the model mean",
                                "predicted_paley_mean_shift_times_sqrt_n": float(-0.5 * slope)}
    pred = -0.5 * slope / np.sqrt(N[prim])
    out["degree_regression"]["predicted_mean_delta_primary"] = float(pred.mean())
    out["degree_regression"]["observed_minus_predicted_mean"] = float((d - pred).mean())
    out["degree_regression"]["predicted_by_bin"] = {
        f"{lo}-{hi}": float((-0.5 * slope / np.sqrt(N[(P >= lo) & (P <= hi)])).mean()) for lo, hi in bins}

    # post hoc matched model
    mt = rows("paley-194-pscan-random-matched.csv")
    m0r = {int(r["p_ref"]): r for r in mt if r["draw"] == "0"}
    mp = np.array([p for p in P[prim] if p in m0r])
    md = np.array([D[list(P).index(p)] for p in mp])
    mr = np.array([float(m0r[p]["theta_plus"]) - sqrt((p - 1) // 2) for p in mp])
    boot = []
    for _ in range(4000):
        b = rng.integers(0, len(mp), len(mp))
        boot.append(np.median(np.abs(md[b])) / np.median(np.abs(mr[b])))
    out["matched"] = {"N": len(mp), "rows_total": len(mt), "p_range": [int(mp.min()), int(mp.max())],
                      "ratio": float(np.median(np.abs(md)) / np.median(np.abs(mr))),
                      "ratio_ci95": [float(np.quantile(boot, .025)), float(np.quantile(boot, .975))],
                      "sd_matched": float(mr.std(ddof=1)), "mean_matched": float(mr.mean()),
                      "se_mean_matched": float(mr.std(ddof=1) / sqrt(len(mr))),
                      "mean_paley_same_primes": float(md.mean()),
                      "frac_matched_positive": float((mr > 0).mean()),
                      "welch_p_means": float(stats.ttest_ind(md, mr, equal_var=False).pvalue)}
    for pref in (2017, 4001):
        v = np.array([float(r["delta"]) for r in mt if int(r["p_ref"]) == pref])
        out["matched"][f"deep_{pref}"] = {"draws": len(v), "mean": float(v.mean()), "se": float(v.std(ddof=1) / sqrt(len(v))),
                                          "sd": float(v.std(ddof=1))}
    for pref in (1009, 2017, 4001, 10009):
        v = np.array([float(r["delta"]) for r in rnd if int(r["p_ref"]) == pref])
        out["random_paired"][f"deep_{pref}"] = {"draws": len(v), "mean": float(v.mean()), "sd": float(v.std(ddof=1))}

    # cross-checks against saved tables and the other call's primes
    saved = {}
    for name in ("theta-certified.csv", "theta-large.csv"):
        with open(ROOT / "data" / name) as fh:
            for r in csv.DictReader(fh):
                saved[int(r["p"])] = float(r["theta_complement"])
    common = [p for p in saved if p in set(P.tolist())]
    out["vs_saved_tables"] = {"common": len(common),
                              "max_abs_diff": float(max(abs(saved[p] - TH[list(P).index(p)]) for p in common)),
                              "saved_not_in_scan": sorted(p for p in saved if p not in set(P.tolist()))}
    ns = {}
    for name in ("paley-194-nsuniv-lp-primes.csv", "paley-194-nsuniv-lp-small.csv"):
        for r in rows(name):
            if r["k"] == "1":
                ns[int(r["p"])] = (float(r["plus_lower_dec"]), float(r["plus_upper_dec"]), float(r["float_plus"]))
    out["vs_nsuniv_primes"] = {str(p): {"scan": float(TH[list(P).index(p)]), "nsuniv_enclosure": ns[p][:2],
                                        "inside": bool(ns[p][0] - 1e-9 <= TH[list(P).index(p)] <= ns[p][1] + 1e-9)}
                               for p in sorted(ns) if p in set(P.tolist())}
    # certified subsample
    cert = rows("paley-194-pscan-certified.csv")
    bad, widths, signs = [], [], 0
    from fractions import Fraction
    for c in cert:
        lo, hi = Fraction(c["plus_lower"]), Fraction(c["plus_upper"])
        ml = Fraction(c["minus_lower"])
        n = int(c["n"])
        assert lo <= hi and hi == Fraction(n) / ml
        widths.append(float(hi - lo))
        if c["kind"] == "paley":
            v = TH[list(P).index(int(c["p"]))]
        else:
            v = float(r0[int(c["p"])]["theta_plus"])
        if not (float(lo) - 1e-8 <= v <= float(hi) + 1e-8):
            bad.append((c["kind"], c["p"]))
        if lo * lo > n or hi * hi < n:
            signs += 1
    out["certified"] = {"N": len(cert), "paley": sum(c["kind"] == "paley" for c in cert),
                        "max_width": max(widths), "float_outside": bad, "sign_certified_exact": signs}

    # non-square prime powers (other call) against the prime distribution of |delta|
    ns_delta = []
    for r in rows("paley-194-nsuniv-table.csv"):
        if int(r["k"]) >= 3 and int(r["k"]) % 2 == 1:
            ns_delta.append((r["order"], (float(r["diff_lower"]) + float(r["diff_upper"])) / 2))
    v = np.array([x[1] for x in ns_delta])
    big = P >= 1000
    out["nonsquare_vs_primes"] = {"orders": ns_delta, "rms_nonsquare": float(sqrt(np.mean(v ** 2))),
                                  "median_abs_nonsquare": float(np.median(np.abs(v))),
                                  "mean_nonsquare": float(v.mean()),
                                  "rms_primes_p_ge_1000": float(sqrt(np.mean(D[big] ** 2))),
                                  "median_abs_primes_p_ge_1000": float(np.median(np.abs(D[big]))),
                                  "mannwhitney_abs_p_two_sided": float(stats.mannwhitneyu(np.abs(v), np.abs(D[big]), alternative="two-sided").pvalue),
                                  "ks_signed_p": float(stats.ks_2samp(v, D[big]).pvalue),
                                  "prime_quantile_of_each_abs": [float(np.mean(np.abs(D[big]) < abs(x))) for x in v],
                                  "outside_prime_5_95_band": int(np.sum((v < np.quantile(D[big], .05)) | (v > np.quantile(D[big], .95))))}
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
