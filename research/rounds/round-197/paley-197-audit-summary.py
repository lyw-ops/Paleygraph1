"""Round 197 audit: tables for research/native-claude-audit-197.md.

Reads research/paley-197-audit-*.jsonl (written by paley-197-audit-run.sh) and,
for comparison only, the reviewed rows research/paley-197-parity-*.jsonl and the
Round 196 rows research/paley-196-l2nec-parity-*.jsonl.  Prints plain text.

    .venv/bin/python -B research/paley-197-audit-summary.py > research/paley-197-audit-summary.txt
"""

import glob
import json
import math

import numpy as np


def rows(pattern):
    out = []
    for name in sorted(glob.glob(pattern)):
        with open(name, encoding="utf-8") as handle:
            out.extend(json.loads(line) for line in handle if line.strip())
    return out


def kind_of(r):
    if r["k"] == 1:
        return "primes"
    return "squares" if r["k"] % 2 == 0 else "others"


def slope(xs, ys):
    return float(np.polyfit(np.log(xs), np.log(ys), 1)[0])


def main():
    marks = [r for r in rows("research/paley-197-audit-marks-*.jsonl")]
    m05 = {}
    for r in marks:
        if r["tau"] == 0.05:
            m05[r["order"]] = r
    m01 = {r["order"]: r for r in marks if r["tau"] == 0.01}
    words = {r["order"]: r for r in rows("research/paley-197-audit-words-*.jsonl")}
    allrows = list(m05.values()) + list(m01.values()) + list(words.values())
    ok = all(r["check_s0_zero"] and r["check_pm_one"] and r["check_sum_minus_one"] and r["check_even"] for r in allrows)
    sq = [r for r in allrows if r["k"] % 2 == 0]
    print("sign-array checks pass on all rows:", ok, "| rows:", len(allrows))
    print("squares: +1 on subfield:", all(r.get("plus_one_on_subfield") for r in sq),
          "| norm formula agrees (k = 2):", all(r.get("norm_formula_agrees", True) for r in sq),
          "| max|lambda|/sqrt q at squares:", min(r["max_abs_lambda_over_sqrt_q"] for r in sq), max(r["max_abs_lambda_over_sqrt_q"] for r in sq))
    print("max|lambda|/sqrt q overall max:", max(r["max_abs_lambda_over_sqrt_q"] for r in allrows))
    print("closed forms: max |v1 - closed|, |v2 - closed|, bulk recurrence error:",
          max(abs(r["v1_minus_closed_form"]) for r in marks), max(abs(r["v2_minus_closed_form"]) for r in marks),
          max(r["bulk_recurrence_max_abs_error"] for r in marks))

    print("\n== Picard marks, tau = 0.05: sqrt(n) * max_{t<=8} |v_t,0|")
    for cls in ("primes", "squares", "others"):
        R = sorted((r for r in m05.values() if kind_of(r) == cls), key=lambda r: r["n"])
        vals = [r["max_sqrt_n_abs_v_t_0"] for r in R]
        big = [r for r in R if r["n"] > 200]
        print(f"{cls}: {len(R)} orders, n {R[0]['n']} .. {R[-1]['n']}; range {min(vals):.2f} .. {max(vals):.2f};",
              "slope in n of max|v_t,0| (n > 200):", round(slope([r["n"] for r in big], [r["max_sqrt_n_abs_v_t_0"] / math.sqrt(r["n"]) for r in big]), 3),
              "| slope of ||V_8 - W_8||:", round(slope([r["n"] for r in big], [r["dist_V_W_l2n"][7] for r in big]), 3),
              "| slope of ||V_2 - W_2||:", round(slope([r["n"] for r in big], [r["dist_V_W_l2n"][1] for r in big]), 3))
        # decade means of sqrt(n)|v_t,0| over t = 2..8
        for lo, hi in ((10, 10**3), (10**3, 10**4), (10**4, 10**5), (10**5, 10**7)):
            sel = [abs(v) for r in R if lo <= r["n"] < hi for v in r["sqrt_n_v_t_0"][1:]]
            if sel:
                print(f"   n in [{lo}, {hi}): rms of sqrt(n) v_t,0 over t = 2..8: {math.sqrt(sum(v * v for v in sel) / len(sel)):.2f}  ({len(sel) // 7} orders)")

    print("\n== averaged marks, tau = 0.05: sqrt(n) * z_T,0")
    for cls in ("primes", "squares", "others"):
        R = sorted((r for r in m05.values() if kind_of(r) == cls), key=lambda r: r["n"])
        if cls == "squares":
            R = [r for r in R if r["n"] >= 20000]
        line = []
        for T in ("2", "8", "32", "128", "512"):
            v = [r["sqrt_n_z_T_0"][T] for r in R]
            line.append(f"T={T}: [{min(v):+.2f}, {max(v):+.2f}]")
        print(f"{cls} ({len(R)} orders{', n >= 20000' if cls == 'squares' else ''}):", "; ".join(line))
    for o in ("97^2", "701^2", "691^2", "1019^2", "5^9", "17^5", "113^3", "1953157"):
        if o in m05:
            r = m05[o]
            print(f"   {o}:", " ".join(f"{r['sqrt_n_z_T_0'][T]:+.2f}" for T in ("2", "8", "32", "128", "512")),
                  "| sqrt(n) Hbar_512 =", f"{r['sqrt_n_Hbar_T']['512']:+.2f}", "| Picard max =", f"{r['max_sqrt_n_abs_v_t_0']:.2f}")

    print("\n== odd statistics of the scaled bulk, tau = 0.05: sqrt(n) * mean, Picard t = 8 and averaged T = 8, 512")
    for cls in ("primes", "squares", "others"):
        R = [r for r in m05.values() if kind_of(r) == cls and r["n"] > 200]
        def rng(get):
            v = [get(r) for r in R]
            return f"[{min(v):+.2f}, {max(v):+.2f}]"
        st8 = lambda r, key: [d for d in r["picard_bulk_odd_stats_sqrt_n"] if d["t"] == 8][0][key]
        print(f"{cls} ({len(R)} orders, n > 200): Picard t=8  arsinh {rng(lambda r: st8(r, 'arsinh'))} tanh {rng(lambda r: st8(r, 'tanh'))} clip {rng(lambda r: st8(r, 'clip1'))} cube {rng(lambda r: st8(r, 'cube'))} max|V| {rng(lambda r: st8(r, 'max_abs'))}")
        for T in ("8", "512"):
            print(f"      averaged T={T}: arsinh {rng(lambda r: r['averaged_bulk_odd_stats_sqrt_n'][T]['arsinh'])} cube {rng(lambda r: r['averaged_bulk_odd_stats_sqrt_n'][T]['cube'])} max|Z| {rng(lambda r: r['averaged_bulk_odd_stats_sqrt_n'][T]['max_abs'])}")

    print("\n== tau = 0.01")
    for r in sorted(m01.values(), key=lambda r: (kind_of(r), r["n"])):
        print(f"   {r['order']:>8} n={r['n']:>7} max sqrt(n)|v_t,0| = {r['max_sqrt_n_abs_v_t_0']:.2f}; sqrt(n) z_T,0:",
              " ".join(f"{r['sqrt_n_z_T_0'][T]:+.2f}" for T in ("2", "8", "32", "128", "512")))

    print("\n== words: max over 27 odd words of |mean| * sqrt(q); explicit bound for x^3, x^5, x^7")
    for cls in ("primes", "squares", "others"):
        R = sorted((r for r in words.values() if kind_of(r) == cls), key=lambda r: r["q"])
        vals = [r["max_odd_abs_mean_times_sqrt_q"] for r in R]
        big = [r for r in R if r["q"] > 500]
        ratio = max(r["explicit_bound_x_powers"][d]["ratio"] for r in R for d in ("3", "5", "7"))
        ev = lambda key: f"[{min(r['even_mean'][key] for r in big):.3f}, {max(r['even_mean'][key] for r in big):.3f}]"
        print(f"{cls}: {len(R)} orders, q {R[0]['q']} .. {R[-1]['q']}; max odd range {min(vals):.2f} .. {max(vals):.2f};",
              "slope in q of the max odd mean (q > 500):", round(slope([r["q"] for r in big], [r["max_odd_abs_mean_times_sqrt_q"] / math.sqrt(r["q"]) for r in big]), 3),
              f"| largest |mean x^d| / bound: {ratio:.3f}")
        print(f"      even words at q > 500: xx {ev('xx')} xxxx {ev('xxxx')} AA {ev('AA')} BB {ev('BB')} CC {ev('CC')} PP {ev('PP')} RR {ev('RR')} xxAA {ev('xxAA')}")
        ex = [abs(r["exact_xxx"]["float_minus_exact_mean_xxx"]) for r in R if r["exact_xxx"]]
        if ex:
            print(f"      exact integer triple sum vs float mean of xxx: {len(ex)} orders, max abs difference {max(ex):.1e}")

    # comparison with the reviewed rows and with Round 196
    rev_l = {r["order"]: r for r in rows("research/paley-197-parity-ladder-*.jsonl")}
    rev_w = {r["order"]: r for r in rows("research/paley-197-parity-words-*.jsonl")}
    worst, shared = 0.0, []
    for o, m in m05.items():
        if o in rev_l:
            r = rev_l[o]
            shared.append(o)
            worst = max(worst,
                        max(abs(a - b) for a, b in zip(m["sqrt_n_v_t_0"], r["sqrt_n_times_v_t_0"])),
                        max(abs(m["sqrt_n_z_T_0"][k] - r["sqrt_n_times_z_T_0"][k]) for k in m["sqrt_n_z_T_0"]),
                        max(abs(a - b) for a, b in zip(m["dist_V_W_l2n"], r["dist_V_W_normalized_l2"])),
                        max(abs(a - b) for a, b in zip(m["sqrt_n_mean_x_phi_W"], r["sqrt_n_times_mean_x_phi_W_t"])))
    print(f"\n== review ladder rows: {len(shared)} shared orders, max abs difference (scaled quantities) {worst:.1e}:", " ".join(sorted(shared)))
    worst, count, shared = 0.0, 0, []
    for o, m in words.items():
        if o in rev_w:
            r = rev_w[o]
            shared.append(o)
            for wd, val in m["odd_mean_times_sqrt_q"].items():
                if wd in r["odd"]:
                    count += 1
                    worst = max(worst, abs(val - r["odd"][wd]["mean_times_sqrt_q"]))
            for wd, val in m["even_mean"].items():
                if wd in r["even"] and "mean" in r["even"][wd]:
                    count += 1
                    worst = max(worst, abs(val - r["even"][wd]["mean"]))
    print(f"== review word rows: {len(shared)} shared orders, {count} values, max abs difference {worst:.1e}")
    r196 = {}
    for r in rows("research/paley-196-l2nec-parity-*.jsonl"):
        if r.get("tau") not in (0.05, 0.01):
            continue
        key = (r["order"], r["tau"])
        r196.setdefault(key, {})
        if r["kind"] == "picard_marks":
            r196[key]["v"] = r["v_t_0_t1_to_8"]
        if r["kind"] == "averaged":
            r196[key].setdefault("z", {})[str(r["T"])] = r["z_T_0"]
    worst, shared, count = 0.0, [], 0
    for tau, table in ((0.05, m05), (0.01, m01)):
        for o, m in table.items():
            ref = r196.get((o, tau))
            if not ref:
                continue
            shared.append(f"{o}@{tau}")
            root = math.sqrt(m["n"])
            if "v" in ref:
                count += 8
                worst = max(worst, max(abs(a / root - b) for a, b in zip(m["sqrt_n_v_t_0"], ref["v"])))
            for T, val in ref.get("z", {}).items():
                if T in m["sqrt_n_z_T_0"]:
                    count += 1
                    worst = max(worst, abs(m["sqrt_n_z_T_0"][T] / root - val))
    print(f"== Round 196 rows: {len(shared)} shared (order, tau) pairs, {count} values, max abs difference (unscaled) {worst:.1e}:", " ".join(sorted(shared)))
    for r in rows("research/paley-197-audit-deep.jsonl"):
        print(f"== deep {r['order']}: z_1024,0 = {r['z_T_0']:.5f}, residual {r['residual_l2']:.3e}, sqrt(n) max bulk {r['sqrt_n_max_abs_bulk']:.1f}; z_t,0 along the run {r['z_t_0_along_the_run']}")


if __name__ == "__main__":
    main()
