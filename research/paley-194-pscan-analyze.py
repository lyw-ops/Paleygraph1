"""Round 194: pre-registered statistics for the prime-fluctuation scan (floating evidence only).

Reads research/paley-194-pscan-{paley,random,certified}.csv, writes the covariate table
research/paley-194-pscan-covariates.csv and the statistics research/paley-194-pscan-stats.jsonl.
"""

import csv
import json
import os
from math import atanh, isqrt, log, sqrt, tanh

import numpy as np
from scipy import stats

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
R = lambda name: os.path.join(ROOT, "research", name)  # noqa: E731
BINS = [(101, 999), (1000, 2499), (2500, 5000), (5001, 10000), (10001, 20000)]
SEED = 194
NPERM = 20000
NBOOT = 2000


def factor(m):
    f, d = {}, 2
    while d * d <= m:
        while m % d == 0:
            f[d] = f.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        f[m] = f.get(m, 0) + 1
    return f


def divisors(m):
    small = [d for d in range(1, isqrt(m) + 1) if m % d == 0]
    return sorted(set(small + [m // d for d in small]))


def tau(f):
    out = 1
    for e in f.values():
        out *= e + 1
    return out


def covariates(p):
    n = (p - 1) // 2
    m0 = n / sqrt(p)
    divs = divisors(n)
    fq, fn = factor(p + 1), factor(n)
    return {
        "p": p, "n": n, "m0": m0,
        "a1_window": int(any(m0 / 1.5 <= d <= 1.5 * m0 for d in divs)),
        "a2_logdist": min(abs(log(d / m0)) for d in divs),
        "b1_omega_p1": len(fq),
        "b2_lpf_p1": log(max(fq)) / log(p + 1),
        "s_count_2": sum(1 for d in divs if m0 / 2 <= d <= 2 * m0),
        "s_tau_p1": tau(fq),
        "s_omega_n": len(fn),
        "s_tau_n": tau(fn),
        "s_lpf_n": log(max(fn)) / log(n) if n > 1 else 0.0,
        "s_pmod8": p % 8,
    }


def load(name):
    with open(R(name)) as fh:
        return list(csv.DictReader(fh))


def rank_resid(y, z):
    ry, rz = stats.rankdata(y), stats.rankdata(z)
    A = np.c_[np.ones_like(rz), rz]
    return ry - A @ np.linalg.lstsq(A, ry, rcond=None)[0]


def partial_spearman(y, x, z, rng):
    ey, ex = rank_resid(y, z), rank_resid(x, z)
    if np.std(ex) == 0:
        return None
    r = float(np.corrcoef(ey, ex)[0, 1])
    perm = np.array([np.corrcoef(rng.permutation(ey), ex)[0, 1] for _ in range(NPERM)])
    pval = (1 + np.sum(np.abs(perm) >= abs(r))) / (NPERM + 1)
    nobs = len(y)
    se = 1 / sqrt(max(nobs - 4, 1))  # one controlled variable
    ci = (tanh(atanh(r) - 1.96 * se), tanh(atanh(r) + 1.96 * se))
    raw = stats.spearmanr(y, x)
    return {"rho_partial": r, "p_perm": float(pval), "ci95": ci, "rho_raw": float(raw.statistic),
            "p_raw": float(raw.pvalue), "N": nobs}


def perm_spearman(x, y, rng):
    r = stats.spearmanr(x, y).statistic
    ry, rx = stats.rankdata(y), stats.rankdata(x)
    perm = np.array([np.corrcoef(rng.permutation(ry), rx)[0, 1] for _ in range(NPERM)])
    return {"rho": float(r), "p_perm": float((1 + np.sum(np.abs(perm) >= abs(r))) / (NPERM + 1)),
            "p_one_sided_pos": float((1 + np.sum(perm >= r)) / (NPERM + 1)), "N": len(x)}


def summary(v):
    v = np.asarray(v, dtype=float)
    q = np.quantile(v, [0, 0.05, 0.25, 0.5, 0.75, 0.95, 1]) if len(v) else [np.nan] * 7
    return {"N": int(len(v)), "mean": float(np.mean(v)) if len(v) else None,
            "sd": float(np.std(v, ddof=1)) if len(v) > 1 else None,
            "q": [float(x) for x in q]}


def trend_rule(p, d, rng):
    t = perm_spearman(p, np.abs(d), rng)
    meds = {}
    for lo, hi in BINS:
        sel = (p >= lo) & (p <= hi)
        if sel.sum():
            meds[f"{lo}-{hi}"] = float(np.median(np.abs(d[sel])))
    last = [k for k in meds][-1]
    growth = t["rho"] > 0 and t["p_one_sided_pos"] < 0.01 and meds[last] > 1.5 * meds["1000-2499"]
    return {"spearman_p_absdelta": t, "median_absdelta_by_bin": meds, "growth_trend": bool(growth)}


def main():
    rng = np.random.default_rng(SEED)
    out = []
    emit = lambda key, val: out.append({"stat": key, **val} if isinstance(val, dict) else {"stat": key, "value": val})  # noqa: E731

    paley = load("paley-194-pscan-paley.csv")
    rand = load("paley-194-pscan-random.csv")
    cov = [covariates(int(r["p"])) for r in paley]
    with open(R("paley-194-pscan-covariates.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cov[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(sorted(cov, key=lambda c: c["p"]))
    cv = {c["p"]: c for c in cov}

    P = np.array([int(r["p"]) for r in paley])
    order = np.argsort(P)
    paley = [paley[i] for i in order]
    P = P[order]
    N = np.array([int(r["n"]) for r in paley])
    D = np.array([float(r["delta"]) for r in paley])
    L = np.array([float(r["ell"]) for r in paley])
    prod = np.array([abs(float(r["product_error"])) for r in paley if r["product_error"]])
    emit("coverage", {"paley_le5000": int(np.sum(P <= 5000)), "paley_gt5000": int(np.sum(P > 5000)),
                      "max_p": int(P.max()), "random_rows": len(rand),
                      "max_abs_product_error": float(prod.max()), "product_checked": int(len(prod))})

    prim = P >= 101
    emit("delta_all", summary(D))
    emit("delta_primary", summary(D[prim]))
    emit("ell_primary", summary(L[prim]))
    for lo, hi in BINS:
        sel = (P >= lo) & (P <= hi)
        emit(f"bin_{lo}_{hi}", {"delta": summary(D[sel]), "ell": summary(L[sel]),
                                "ratio": summary(1 + D[sel] / np.sqrt(N[sel]))})
    emit("frac_delta_positive_primary", float(np.mean(D[prim] > 0)))
    emit("trend_delta_signed", perm_spearman(P[prim], D[prim], rng))
    emit("trend_absell", perm_spearman(P[prim], np.abs(L[prim]), rng))
    emit("trend_rule_paley", trend_rule(P[prim], D[prim], rng))

    # covariates
    for label, sel in (("primary", prim), ("secondary_le5000", prim & (P <= 5000))):
        for name in ["a1_window", "a2_logdist", "b1_omega_p1", "b2_lpf_p1", "s_count_2", "s_tau_p1",
                     "s_omega_n", "s_tau_n", "s_lpf_n", "s_pmod8"]:
            X = np.array([cv[p][name] for p in P[sel]], dtype=float)
            for resp, Y in (("delta", D[sel]), ("absell", np.abs(L[sel]))):
                res = partial_spearman(Y, X, N[sel].astype(float), rng)
                if res:
                    res["family"] = "primary" if name[0] in "ab" else "secondary"
                    emit(f"cov_{label}_{name}_{resp}", res)
        if label == "primary":
            X = np.array([cv[p]["a1_window"] for p in P[sel]])
            emit("a1_window_split", {"with": summary(D[sel][X == 1]), "without": summary(D[sel][X == 0])})
            m8 = P[sel] % 8
            emit("pmod8_split", {"p1mod8": summary(D[sel][m8 == 1]), "p5mod8": summary(D[sel][m8 == 5])})

    # random model
    rmap = {}
    for r in rand:
        rmap.setdefault(int(r["p_ref"]), []).append(r)
    paired = [(p, d, float(next(x for x in rmap[p] if x["draw"] == "0")["delta"]))
              for p, d in zip(P, D) if p in rmap and any(x["draw"] == "0" for x in rmap[p])]
    pp = np.array([x[0] for x in paired])
    dp = np.array([x[1] for x in paired])
    dr = np.array([x[2] for x in paired])
    sel = pp >= 101
    pp, dp, dr = pp[sel], dp[sel], dr[sel]
    nn = (pp - 1) / 2
    emit("random_paired_delta", summary(dr))
    emit("random_paired_ell", summary(np.log(1 + dr / np.sqrt(nn))))
    ratio = float(np.median(np.abs(dp)) / np.median(np.abs(dr)))
    sdratio = float(np.std(dp, ddof=1) / np.std(dr, ddof=1))
    boot, bsd = [], []
    idx = np.arange(len(dp))
    for _ in range(NBOOT):
        b = rng.choice(idx, size=len(idx))
        boot.append(np.median(np.abs(dp[b])) / np.median(np.abs(dr[b])))
        bsd.append(np.std(dp[b], ddof=1) / np.std(dr[b], ddof=1))
    emit("scale_ratio", {"N": int(len(dp)), "median_abs_ratio": ratio,
                         "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))],
                         "sd_ratio": sdratio,
                         "sd_ci95": [float(np.quantile(bsd, 0.025)), float(np.quantile(bsd, 0.975))]})
    wil = stats.wilcoxon(dp - dr)
    emit("wilcoxon_paley_minus_random", {"N": int(len(dp)), "median_diff": float(np.median(dp - dr)),
                                         "statistic": float(wil.statistic), "pvalue": float(wil.pvalue)})
    emit("trend_rule_random", trend_rule(pp, dr, rng))
    for lo, hi in BINS:
        s = (pp >= lo) & (pp <= hi)
        if s.sum() >= 5:
            lp = np.log(1 + dp[s] / np.sqrt(nn[s]))
            lr = np.log(1 + dr[s] / np.sqrt(nn[s]))
            ks = stats.ks_2samp(lp, lr)
            emit(f"ks_ell_bin_{lo}_{hi}", {"N": int(s.sum()), "statistic": float(ks.statistic),
                                            "pvalue": float(ks.pvalue),
                                            "paley_median_ell": float(np.median(lp)),
                                            "random_median_ell": float(np.median(lr))})
    # half-bit stratification
    hb = []
    for p in pp:
        x = next(x for x in rmap[p] if x["draw"] == "0")
        hb.append(int(x["half_bit"]))
    hb = np.array(hb)
    emit("random_by_half_bit", {"plus": summary(dr[hb == 1]), "minus": summary(dr[hb == -1])})

    # deep samples
    deep = {}
    for p_ref, rows in rmap.items():
        if len(rows) >= 10:
            n = (p_ref - 1) // 2
            ell_r = np.array([float(x["ell"]) for x in rows])
            dl = np.array([float(x["delta"]) for x in rows])
            pal = [r for r in paley if int(r["p"]) == p_ref]
            pl = float(pal[0]["ell"]) if pal else None
            near = (np.abs(N - n) <= 0.15 * n) & prim
            deep[p_ref] = {"n": n, "draws": len(rows), "random_delta": summary(dl),
                           "random_ell": summary(ell_r), "paley_ell": pl,
                           "paley_percentile": None if pl is None else float(np.mean(ell_r < pl)),
                           "paley_population_sd_ell_within_15pct": float(np.std(L[near], ddof=1)),
                           "paley_population_N": int(near.sum()),
                           "sd_ratio_population_over_random": float(np.std(L[near], ddof=1) / np.std(ell_r, ddof=1)),
                           "random_half_bit_counts": {"+1": int(sum(x["half_bit"] == "1" for x in rows)),
                                                      "-1": int(sum(x["half_bit"] == "-1" for x in rows))}}
    emit("deep_samples", {str(k): v for k, v in sorted(deep.items())})

    # POST HOC supplementary analyses (not pre-registered; added after the p <= 5000 results)
    sup = np.array([int(next(x for x in rmap[p] if x["draw"] == "0")["support_plus"]) for p in pp])
    z = (sup - nn / 4) / np.sqrt(nn / 8)
    coef = np.polyfit(z, dr, 1)
    emit("posthoc_iid_degree_regression", {
        "N": int(len(dr)), "pearson_delta_vs_degree_z": float(np.corrcoef(z, dr)[0, 1]),
        "slope": float(coef[0]), "intercept": float(coef[1]),
        "resid_sd": float(np.std(dr - np.polyval(coef, z), ddof=2)),
        "raw_sd": float(np.std(dr, ddof=1)), "paley_sd": float(np.std(dp, ddof=1))})
    if os.path.exists(R("paley-194-pscan-random-matched.csv")):
        mt = load("paley-194-pscan-random-matched.csv")
        mmap = {}
        for r in mt:
            mmap.setdefault(int(r["p_ref"]), []).append(r)
        pairs = [(p, d, float(next(x for x in mmap[p] if x["draw"] == "0")["delta"]))
                 for p, d in zip(P, D) if p >= 101 and p in mmap and any(x["draw"] == "0" for x in mmap[p])]
        mp = np.array([x[0] for x in pairs])
        md = np.array([x[1] for x in pairs])
        mr = np.array([x[2] for x in pairs])
        boot, bsd = [], []
        idx = np.arange(len(md))
        for _ in range(NBOOT):
            b = rng.choice(idx, size=len(idx))
            boot.append(np.median(np.abs(md[b])) / np.median(np.abs(mr[b])))
            bsd.append(np.std(md[b], ddof=1) / np.std(mr[b], ddof=1))
        wil = stats.wilcoxon(md - mr)
        emit("posthoc_matched_paired", {
            "N": int(len(md)), "p_range": [int(mp.min()), int(mp.max())],
            "matched_delta": summary(mr), "paley_delta": summary(md),
            "median_abs_ratio": float(np.median(np.abs(md)) / np.median(np.abs(mr))),
            "ci95": [float(np.quantile(boot, 0.025)), float(np.quantile(boot, 0.975))],
            "sd_ratio": float(np.std(md, ddof=1) / np.std(mr, ddof=1)),
            "sd_ci95": [float(np.quantile(bsd, 0.025)), float(np.quantile(bsd, 0.975))],
            "wilcoxon_median_diff": float(np.median(md - mr)), "wilcoxon_p": float(wil.pvalue),
            "frac_matched_delta_positive": float(np.mean(mr > 0)),
            "trend_rule_matched": trend_rule(mp, mr, rng)})
        mdeep = {}
        for p_ref, rows in mmap.items():
            if len(rows) >= 10:
                n = (p_ref - 1) // 2
                ell_m = np.array([float(x["ell"]) for x in rows])
                pl = float([r for r in paley if int(r["p"]) == p_ref][0]["ell"])
                near = (np.abs(N - n) <= 0.15 * n) & prim
                mdeep[str(p_ref)] = {"n": n, "draws": len(rows), "matched_ell": summary(ell_m),
                                     "matched_delta": summary([float(x["delta"]) for x in rows]),
                                     "paley_ell": pl, "paley_percentile": float(np.mean(ell_m < pl)),
                                     "sd_ratio_population_over_matched": float(np.std(L[near], ddof=1) / np.std(ell_m, ddof=1))}
        emit("posthoc_matched_deep", mdeep)

    # certified subsample cross-check
    if os.path.exists(R("paley-194-pscan-certified.csv")):
        cert = load("paley-194-pscan-certified.csv")
        fl = {int(r["p"]): float(r["theta_plus"]) for r in paley}
        fr = {int(r["p_ref"]): float(r["theta_plus"]) for r in rand if r["draw"] == "0"}
        bad, widths, sign_certified = [], [], 0
        for c in cert:
            p = int(c["p"])
            f = (fl if c["kind"] == "paley" else fr).get(p)
            lo, hi = float(c["plus_lower_float"]), float(c["plus_upper_float"])
            widths.append(float(c["width"]))
            if f is not None and not (lo - 1e-8 <= f <= hi + 1e-8):
                bad.append((c["kind"], p))
            r_ = sqrt((p - 1) / 2)
            if lo > r_ or hi < r_:
                sign_certified += 1
        emit("certified_check", {"N": len(cert), "paley": sum(c["kind"] == "paley" for c in cert),
                                 "random": sum(c["kind"] == "random" for c in cert),
                                 "float_outside_enclosure": bad, "max_width": max(widths),
                                 "sign_of_delta_certified": sign_certified})

    with open(R("paley-194-pscan-stats.jsonl"), "w") as fh:
        for o in out:
            fh.write(json.dumps(o, default=float) + "\n")
    print(f"wrote {len(out)} statistics")


if __name__ == "__main__":
    main()
