"""Round 218: tables and descriptive log-log fits from the tail-scaling CSVs.

Reads the saved CSVs next to this file and prints Markdown.  The fitted
exponents are least-squares slopes of log(quantity) against log(n) on the
listed sample; they describe that sample and prove no limit.
"""

import argparse
import csv
from math import exp, log, sqrt
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ETAS = ("0.005", "0.02", "0.05", "0.1")


def load(name):
    path = HERE / name
    if not path.exists():
        return []
    rows = []
    with open(path, newline="") as handle:
        for row in csv.DictReader(handle):
            parsed = {}
            for key, value in row.items():
                if value == "":
                    parsed[key] = None
                else:
                    try:
                        parsed[key] = float(value) if any(c in value for c in ".einf") else int(value)
                    except ValueError:
                        parsed[key] = value
            rows.append(parsed)
    return rows


def fmt(value, digits=3):
    if value is None:
        return "—"
    if isinstance(value, str):
        return value
    if value == 0:
        return "0"
    if isinstance(value, int):
        return str(value)
    if abs(value) >= 1e4 or abs(value) < 1e-3:
        return f"{value:.{digits - 1}e}"
    return f"{value:.{digits}g}"


def table(header, rows):
    print("| " + " | ".join(header) + " |")
    print("|" + "|".join("---:" for _ in header) + "|")
    for row in rows:
        print("| " + " | ".join(fmt(v) if not isinstance(v, str) else v for v in row) + " |")
    print()


def fit(points):
    """Least-squares slope of log y on log x with its standard error."""
    points = [(log(x), log(y)) for x, y in points if y and y > 0]
    k = len(points)
    if k < 3:
        return None
    mx = sum(p[0] for p in points) / k
    my = sum(p[1] for p in points) / k
    sxx = sum((p[0] - mx) ** 2 for p in points)
    slope = sum((p[0] - mx) * (p[1] - my) for p in points) / sxx
    intercept = my - slope * mx
    rss = sum((p[1] - intercept - slope * p[0]) ** 2 for p in points)
    return slope, sqrt(rss / (k - 2) / sxx), exp(intercept), sqrt(rss / (k - 2)), k


def ladder_index(q):
    return round(4 * (log(q, 10) - 3))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", default="paley-218-tail-scaling-primes.csv")
    parser.add_argument("--squares", default="paley-218-tail-scaling-squares.csv")
    parser.add_argument("--walsh", default="paley-218-tail-scaling-walsh.csv")
    parser.add_argument("--minus", default="paley-218-tail-scaling-primes-minus.csv")
    parser.add_argument("--ext", default="paley-218-tail-scaling-primes-ext.csv")
    parser.add_argument("--smooth", default="paley-218-tail-scaling-primes-smooth.csv")
    args = parser.parse_args()
    primes = sorted(load(args.primes) + load(args.ext), key=lambda r: r["q"])
    smooth = sorted(load(args.smooth), key=lambda r: r["q"])
    squares = sorted(load(args.squares), key=lambda r: (r["side"], r["q"]))
    walsh = load(args.walsh)
    minus = sorted(load(args.minus), key=lambda r: r["q"])

    for row in primes + minus + smooth + squares:
        row["one_plus_rq"] = None if row["rq_W"] is None else 1 + row["rq_W"]
    for title, sample in (("Primes, side +1 (the stated estimate)", primes),
                          ("Primes with 5-smooth n, side +1 (special family)", smooth),
                          ("Primes, reverse side −1 (supplementary)", minus)):
        if not sample:
            continue
        print(f"### {title}: every order\n")
        table(
            ["p", "mod 8", "T", "max deficit", "tail η=0", *[f"tail {e}" for e in ETAS],
             "#>0.005", "|S|/n", "|S|√p/n", "gap", "gap·log(2+T)", "free gap",
             "‖W₋‖₂/(d n^¼)", "1+RQ(W₋)", "‖y⁰_b‖₂/√n", "max(−y⁰_b)/d"],
            [[r["q"], r["q_mod8"], r["T"], r["max_deficit"], r["tail_0"],
              *[r[f"tail_{e}"] for e in ETAS], r["count_0.005"], r["S_frac"],
              r["support_ratio"], r["gap"], r["gap_logT"], r["gap_free"],
              r["W_l2_ratio"], r["one_plus_rq"], r["y0_l2"], r["y0_neg_max_over_d"]] for r in sample],
        )
        print(f"### {title}: by ladder point (range over neighbouring primes)\n")
        groups = {}
        for r in sample:
            groups.setdefault(ladder_index(r["q"]), []).append(r)
        rows = []
        for k in sorted(groups):
            g = groups[k]

            def span(key):
                values = [r[key] for r in g if r[key] is not None]
                return f"{fmt(min(values))} – {fmt(max(values))}"

            rows.append([f"10^{3 + k / 4:.2f}", len(g), span("max_deficit"), span("tail_0"),
                         span("tail_0.005"), span("tail_0.02"), span("W_l2_ratio"),
                         span("gap_logT"), span("y0_l2")])
        table(["p ≈", "#", "max deficit", "tail η=0", "tail 0.005", "tail 0.02",
               "‖W₋‖₂/(d n^¼)", "gap·log(2+T)", "‖y⁰_b‖₂/√n"], rows)

        print(f"### {title}: descriptive log–log fits against n\n")
        rows = []
        for label, key in (("max deficit", "max_deficit"), ("tail η=0", "tail_0"),
                           ("tail η=0.005 (nonzero rows)", "tail_0.005"),
                           ("‖W₋‖₂/(d n^¼)", "W_l2_ratio"), ("‖W₋‖₁/(d √n)", "W_l1_ratio"),
                           ("|S|√p/n", "support_ratio"), ("gap", "gap"),
                           ("gap·log(2+T)", "gap_logT"), ("1+RQ(W₋)", "one_plus_rq"),
                           ("‖y⁰_b‖₂/√n", "y0_l2"),
                           ("max(−y⁰_b)/d", "y0_neg_max_over_d"),
                           ("‖(I+K)W₋‖₂/(d n^¼)", "rminus_ratio"),
                           ("‖ρ‖₂/n^¼", "rho_l2_ratio"), ("‖ρ‖∞", "rho_linf")):
            for low in (1e3, 1e5):
                result = fit([(r["n"], r[key]) for r in sample if r["q"] >= low and r[key] is not None])
                if result:
                    slope, err, pref, scatter, count = result
                    rows.append([label, f"p ≥ {low:.0e}", count, f"{slope:+.3f} ± {err:.3f}",
                                 pref, scatter])
        table(["quantity", "sample", "points", "exponent of n", "prefactor", "rms log-residual"], rows)

        print(f"### {title}: neighbour fluctuation\n")
        rows = []
        for k in sorted(groups):
            g = groups[k]
            row = [f"10^{3 + k / 4:.2f}"]
            for key in ("max_deficit", "tail_0", "W_l2_ratio", "gap", "y0_l2"):
                values = [r[key] for r in g if r[key]]
                row.append(max(values) / min(values) if values and min(values) > 0 else None)
            rows.append(row)
        table(["p ≈", "max deficit", "tail η=0", "‖W₋‖₂/(d n^¼)", "gap", "‖y⁰_b‖₂/√n"], rows)

        print(f"### {title}: residue classes mod 8 (geometric mean ratio class 1 / class 5 per ladder point)\n")
        rows = []
        for k in sorted(groups):
            g = groups[k]
            row = [f"10^{3 + k / 4:.2f}"]
            for key in ("max_deficit", "tail_0", "W_l2_ratio"):
                means = []
                for residue in (1, 5):
                    values = [r[key] for r in g if r["q_mod8"] == residue and r[key] and r[key] > 0]
                    means.append(exp(sum(log(v) for v in values) / len(values)) if values else None)
                row.append(means[0] / means[1] if all(means) else None)
            rows.append(row)
        table(["p ≈", "max deficit", "tail η=0", "‖W₋‖₂/(d n^¼)"], rows)

        print(f"### {title}: identity residuals (maximum over the sample)\n")
        table(["residual", "max"], [[key, max(r[key] for r in sample if r[key] is not None)]
                                   for key in ("res_UE", "res_terminal", "res_sector", "res_K2",
                                               "res_Kpad", "lanczos_resid")])

    if squares:
        print("### Square orders q = r²\n")
        table(
            ["r", "q", "side", "T", "max deficit", "tail η=0", *[f"tail {e}" for e in ETAS],
             "|S|/n", "|S|√q/n", "gap", "gap·log(2+T)", "free gap", "‖W₋‖₂/(d n^¼)",
             "1+RQ(W₋)", "‖y⁰_b‖₂/√n", "max(−y⁰_b)/d"],
            [[r["char"], r["q"], f"{r['side']:+d}", r["T"], r["max_deficit"], r["tail_0"],
              *[r[f"tail_{e}"] for e in ETAS], r["S_frac"], r["support_ratio"], r["gap"],
              r["gap_logT"], r["gap_free"], r["W_l2_ratio"], r["one_plus_rq"], r["y0_l2"],
              r["y0_neg_max_over_d"]] for r in squares],
        )
        rows = []
        for side in (1, -1):
            sample = [r for r in squares if r["side"] == side]
            for label, key in (("max deficit", "max_deficit"), ("tail η=0", "tail_0"),
                               ("tail η=0.005 (nonzero rows)", "tail_0.005"),
                               ("‖W₋‖₂/(d n^¼)", "W_l2_ratio"), ("gap", "gap"),
                               ("1+RQ(W₋)", "one_plus_rq"),
                               ("‖y⁰_b‖₂/√n", "y0_l2"), ("max(−y⁰_b)/d", "y0_neg_max_over_d")):
                result = fit([(r["n"], r[key]) for r in sample if r[key] is not None])
                if result:
                    slope, err, pref, scatter, count = result
                    rows.append([f"{side:+d}", label, count, f"{slope:+.3f} ± {err:.3f}", pref, scatter])
        print("Descriptive log–log fits against n, square orders:\n")
        table(["side", "quantity", "points", "exponent of n", "prefactor", "rms log-residual"], rows)
        print("Identity residuals (maximum over the square-order sample):\n")
        table(["residual", "max"], [[key, max(r[key] for r in squares if r[key] is not None)]
                                   for key in ("res_UE", "res_terminal", "res_sector", "res_K2",
                                               "res_Kpad", "lanczos_resid")])

    if walsh:
        print("### Walsh five-cell comparison\n")
        table(
            ["m", "n", "T", "row on A₀∖r₀", "tail η=0", *[f"tail {e}" for e in ETAS],
             "S cells", "|S|/n", "|S|√(2n+1)/n", "gap (cells)", "gap (full)",
             "‖W₋‖₂/(d n^¼)", "1+RQ(W₋)", "‖y⁰_b‖₂/√n", "max(−y⁰_b)/d"],
            [[r["m_side"], r["n"], r["T"], r["row_small_block"], r["tail_0"],
              *[r[f"tail_{e}"] for e in ETAS], f"`{int(r['S_cells']):05d}`", r["S_frac"],
              r["support_ratio"], r["gap_cells"], r["gap_full"], r["W_l2_ratio"],
              None if r["rq_W"] is None else 1 + r["rq_W"], r["y0_l2"],
              r["y0_neg_max_over_d"]] for r in walsh],
        )
        print("Identity residuals (maximum over the Walsh sample):\n")
        table(["residual", "max"], [[key, max(r[key] for r in walsh if r[key] is not None)]
                                   for key in ("res_UE", "res_terminal", "res_sector",
                                               "res_K2_reduced", "res_K2_full",
                                               "res_reduced_vs_full", "res_orbit_vs_full",
                                               "max_entry_sqrt_n")])


if __name__ == "__main__":
    main()
