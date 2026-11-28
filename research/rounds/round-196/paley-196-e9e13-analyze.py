"""Tables for research/native-claude-l-criteria-e9-e13-196.md from the raw rows.

Benchmarks (read, never recomputed):
  squares q = r^2:       theta_+ = r - 1, theta_- = (r + 1)/2 (exact);
  non-square orders:     research/paley-194-nsuniv-table.csv, certified enclosure
                         [theta_*_lower, theta_*_upper] (all orders in the table);
  primes, class P:       research/paley-194-pscan-paley.csv rows with range le5000
                         (floating; every prime p = 1 mod 4, p <= 5000);
  primes, class Pc:      data/theta-certified.csv (20 primes, p <= 1997), interval
                         [complement_lower, complement_upper] for theta_+ and
                         [local_lower, local_upper] for theta_-.
A row is reported 'pass' if the prescribed mark is below the lower end of the
benchmark interval, 'fail' if above the upper end, 'tie' otherwise.
"""

import csv
import json
import sys
from collections import defaultdict
from fractions import Fraction
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def frac(x):
    return float(Fraction(x))


def load_bench():
    ns = {}
    for r in csv.DictReader(open(ROOT / "research/paley-194-nsuniv-table.csv")):
        ns[int(r["q"])] = (float(r["theta_plus_lower"]), float(r["theta_plus_upper"]),
                           float(r["theta_minus_lower"]), float(r["theta_minus_upper"]))
    ps = {}
    for r in csv.DictReader(open(ROOT / "research/paley-194-pscan-paley.csv")):
        if r["range"] == "le5000":
            tp, tm = float(r["theta_plus"]), float(r["theta_minus"])
            ps[int(r["p"])] = (tp, tp, tm, tm)
    ce = {}
    for r in csv.DictReader(open(ROOT / "data/theta-certified.csv")):
        ce[int(r["p"])] = (frac(r["complement_lower"]), frac(r["complement_upper"]),
                           frac(r["local_lower"]), frac(r["local_upper"]))
    return ns, ps, ce


NS, PS, CE = load_bench()


def bench(row):
    q, p, k, cls = row["q"], row["p"], row["k"], row["cls"]
    if k == 2:
        return (p - 1, p - 1, (p + 1) / 2, (p + 1) / 2), "exact"
    if k > 2:
        return (NS[q], "nsuniv-table") if q in NS else (None, "none")
    if cls == "Pc":
        return (CE[p], "theta-certified") if p in CE else (None, "none")
    if p in PS:
        return PS[p], "pscan<=5000"
    return None, "none"


def verdict(z, lo, hi):
    return "pass" if z < lo else ("fail" if z > hi else "tie")


def read(path):
    return [json.loads(l) for l in open(path) if l.strip()]


CLASSES = ["Sq1", "Sq3", "NS", "P", "Pc"]


def e9_tables(rows, out, title):
    av = [r for r in rows if r["kind"] == "e9_averaged"]
    out.append(f"\n### {title}: per order, averaged rows (L test: z+(0) vs theta+; U control: z-(0) vs theta-)\n")
    out.append("| class | order | n | tau | T | v0(T) | eq.(8) avg | X+(0) | sqrt(n) M_T | z+(0)/sqrt n | z+(0)/theta+ | L | z-(0)/theta- | U ctrl | min z+ |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    summ = defaultdict(lambda: dict(N=0, Lfail=0, Ltie=0, Ufail=0, Utie=0, rhoP=[], rhoM=[], v0=[], eq8=[],
                                     zs=[], nobench=0, orders=set()))
    checks = dict(eq6=0.0, sector=0.0, mean=0.0, E1=0.0)
    for r in sorted(av, key=lambda r: (CLASSES.index(r["cls"]), r["q"], -r["tau"], r["T"])):
        checks["eq6"] = max(checks["eq6"], r["eq6_diff_resid"])
        checks["sector"] = max(checks["sector"], r["z_plus_sector_resid"], r["z_minus_sector_resid"])
        checks["mean"] = max(checks["mean"], abs(r["z_plus_mean"] - 1), abs(r["z_minus_mean"] - 1))
        checks["E1"] = max(checks["E1"], abs(r["E1"] - r["E1_formula"]))
        b, src = bench(r)
        key = (r["cls"], r["tau"], r["T"])
        s = summ[key]
        s["orders"].add(r["order"])
        s["v0"].append(r["v0_t"]); s["eq8"].append(r["eq8_avg_v0sq"]); s["zs"].append(r["z_plus_0_over_sqrtn"])
        if b is None:
            s["nobench"] += 1
            L = U = "n/a"; rp = rm = None
        else:
            tpl, tpu, tml, tmu = b
            rp, rm = r["z_plus_0"] / tpu, r["z_minus_0"] / tmu
            L = verdict(r["z_plus_0"], tpl, tpu)
            U = verdict(r["z_minus_0"], tml, tmu)
            assert r["z_plus_0"] >= 1 and r["z_minus_0"] >= 1   # marks are near sqrt(n) >> 1
            s["N"] += 1
            s["Lfail"] += L.startswith("fail"); s["Ltie"] += L == "tie"
            s["Ufail"] += U == "fail"; s["Utie"] += U == "tie"
            s["rhoP"].append(r["z_plus_0"] / tpl); s["rhoM"].append(r["z_minus_0"] / tml)
        out.append("| {cls} | {o} | {n} | {tau:g} | {T} | {v0:.4f} | {e8:.4f} | {X:.4f} | {M:.4f} | {zs:.4f} | {rp} | {L} | {rm} | {U} | {mn:.3f} |".format(
            cls=r["cls"], o=r["order"], n=r["n"], tau=r["tau"], T=r["T"], v0=r["v0_t"], e8=r["eq8_avg_v0sq"],
            X=r["X_plus_0"], M=r["sqrtn_M_T"], zs=r["z_plus_0_over_sqrtn"],
            rp=f"{rp:.4f}" if rp else "-", L=L, rm=f"{rm:.4f}" if rm else "-", U=U, mn=r["z_plus_min"]))
    return summ, checks


def e9_summary(summ, out, title):
    out.append(f"\n### {title}: summary per class, floor and depth\n")
    out.append("| class | tau | T | orders (with benchmark) | L fails | L ties | max z+(0)/theta+_lower | U-control fails | min z-(0)/theta-_lower | max z-(0)/theta-_lower | v0(T) range | eq.(8) max | z+(0)/sqrt n range |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for key in sorted(summ, key=lambda k: (CLASSES.index(k[0]), -k[1], k[2])):
        s = summ[key]
        cls, tau, T = key
        out.append("| {c} | {t:g} | {T} | {no} ({N}) | {lf} | {lt} | {mp} | {uf} | {mnm} | {mxm} | {v0a:.4f} … {v0b:.4f} | {e8:.4f} | {za:.4f} … {zb:.4f} |".format(
            c=cls, t=tau, T=T, no=len(s["orders"]), N=s["N"], lf=s["Lfail"], lt=s["Ltie"],
            mp=f"{max(s['rhoP']):.4f}" if s["rhoP"] else "-", uf=s["Ufail"],
            mnm=f"{min(s['rhoM']):.4f}" if s["rhoM"] else "-",
            mxm=f"{max(s['rhoM']):.4f}" if s["rhoM"] else "-",
            v0a=min(s["v0"]), v0b=max(s["v0"]), e8=max(s["eq8"]), za=min(s["zs"]), zb=max(s["zs"])))


def single_time(rows, out):
    st = [r for r in rows if r["kind"] == "e9_single_time"]
    out.append("\n### Single-time round-34 rows at t = 48 (z = 1 + P_sigma A_{sigma,48}/mu_48), squares and NS\n")
    out.append("| class | order | tau | z+(0)/theta+ | z-(0)/theta- |")
    out.append("|---|---|---|---|---|")
    by = defaultdict(dict)
    for r in st:
        by[(r["cls"], r["q"], r["order"], r["tau"])][r["sigma"]] = r
    for key in sorted(by, key=lambda k: (CLASSES.index(k[0]), k[1], -k[3])):
        cls, q, o, tau = key
        if cls not in ("Sq1", "Sq3", "NS"):
            continue
        b, _ = bench(dict(by[key][1], q=q))
        if b is None:
            continue
        out.append(f"| {cls} | {o} | {tau:g} | {by[key][1]['mark']/b[1]:.4f} | {by[key][-1]['mark']/b[3]:.4f} |")


def e13_tables(rows, out, force):
    out.append("\n### E13: slice status per order and floor (sign of the nonempty slice; mark LP)\n")
    out.append("| class | order | n | theta-/sqrt n (benchmark) | lp max mark minus | a at tau = 0.25 / 0.05 / 0.01 / 0.001 | minus slice nonempty at tau | plus slice nonempty at tau |")
    out.append("|---|---|---|---|---|---|---|---|")
    by = defaultdict(list)
    for r in rows:
        by[(r["cls"], r["q"], r["order"], r["n"])].append(r)
    maxdev = 0.0
    for key in sorted(by, key=lambda k: (CLASSES.index(k[0]), k[1])):
        cls, q, o, n = key
        rs = by[key]
        b, src = bench(rs[0])
        tm = (b[2] + b[3]) / 2 / sqrt(n) if b else None
        lpm = [r for r in rs if r["sigma"] == -1][0]["lp_max_mark_over_sqrtn"]
        lpp = [r for r in rs if r["sigma"] == 1][0]["lp_max_mark_over_sqrtn"]
        if b:
            maxdev = max(maxdev, abs(lpm - tm), abs(lpp - (b[0] + b[1]) / 2 / sqrt(n)))
        a = {r["tau"]: r["a"] for r in rs}
        mn = sorted({r["tau"] for r in rs if r["sigma"] == -1 and not r["empty_by_mark"]}, reverse=True)
        pl = sorted({r["tau"] for r in rs if r["sigma"] == 1 and not r["empty_by_mark"]}, reverse=True)
        out.append(f"| {cls} | {o} | {n} | {tm:.5f} | {lpm:.5f} | " if tm else f"| {cls} | {o} | {n} | - | {lpm:.5f} | ")
        out[-1] += " / ".join(f"{a[t]:.5f}" for t in sorted(a, reverse=True)) + " | " + \
            (", ".join(f"{t:g}" for t in mn) or "none") + " | " + (", ".join(f"{t:g}" for t in pl) or "none") + " |"
    out.append(f"\nMax |mark LP − benchmark midpoint|/sqrt n over orders with a benchmark (consistency only): {maxdev:.2e}.\n")

    out.append("\n### E13: minus scores where the minus slice is nonempty (L side)\n")
    out.append("| class | order | n | tau | T | S-,T | S/T | aB_T | F_T | D = S + aB_T | 2CT | bound (3) on A- | A- benchmark | status |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in sorted([r for r in rows if r["sigma"] == -1 and not r["empty_by_mark"]],
                    key=lambda r: (CLASSES.index(r["cls"]), r["q"], -r["tau"], r["T"])):
        b, _ = bench(r)
        tm = (b[2] + b[3]) / 2 / sqrt(r["n"]) if b else None
        S = r.get("S")
        out.append("| {c} | {o} | {n} | {t:g} | {T} | {S} | {ST} | {aB:.4f} | {F:.4f} | {D} | {tc:.3f} | {b3} | {tm} | {st} |".format(
            c=r["cls"], o=r["order"], n=r["n"], t=r["tau"], T=r["T"],
            S=f"{S:.5f}" if S is not None else "-", ST=f"{S/r['T']:.5f}" if S is not None else "-",
            aB=r["aB_T"], F=r["F_T"], D=f"{r['D']:.4f}" if S is not None else "-", tc=2 * r["C"] * r["T"],
            b3=f"{r['bound3']:.5f}" if r.get("bound3") else "-", tm=f"{tm:.5f}" if tm else "-", st=r["status"]))

    out.append("\n### E13 control: plus scores at squares (U side; eq. (4) predicts S+/T bounded below through the marked window)\n")
    out.append("| class | order | n | tau | T=7 S/T | 16 | 32 | 64 | 128 | 256 | eq.(4) constant 2 sqrt(1+tau)(1 - sqrt((1+tau)/2)) |")
    out.append("|---|---|---|---|---|---|---|---|---|---|---|")
    pb = defaultdict(dict)
    for r in rows:
        if r["sigma"] == 1 and r["cls"] in ("Sq1", "Sq3") and r.get("S") is not None:
            pb[(r["cls"], r["q"], r["order"], r["n"], r["tau"])][r["T"]] = r["S"] / r["T"]
    for key in sorted(pb, key=lambda k: (CLASSES.index(k[0]), k[1], -k[4])):
        cls, q, o, n, tau = key
        c4 = 2 * sqrt(1 + tau) * (1 - sqrt((1 + tau) / 2))
        out.append(f"| {cls} | {o} | {n} | {tau:g} | " + " | ".join(
            f"{pb[key].get(T, float('nan')):.4f}" for T in (7, 16, 32, 64, 128, 256)) + f" | {c4:.4f} |")

    out.append("\n### E13: slice LP solved directly at the squares (tau = 0.05, T = 16)\n")
    out.append("| order | minus status | minus mark LP | a | plus status | plus S |")
    out.append("|---|---|---|---|---|---|")
    fb = defaultdict(dict)
    for r in force:
        fb[(r["q"], r["order"])][r["sigma"]] = r
    for key in sorted(fb):
        m, p = fb[key][-1], fb[key][1]
        out.append(f"| {key[1]} | {m['status']} | {m['lp_max_mark_over_sqrtn']:.5f} | {m['a']:.5f} | {p['status']} | {p.get('S', float('nan')):.4f} |")


def main():
    out = ["# Round 196 E9/E13 tables (generated by research/paley-196-e9e13-analyze.py)"]
    e9 = read(ROOT / "research/paley-196-e9e13-raw-e9.jsonl")
    summ, checks = e9_tables(e9, out, "E9 main grid")
    e9_summary(summ, out, "E9 main grid")
    single_time(e9, out)
    ext = read(ROOT / "research/paley-196-e9e13-raw-e9-ext.jsonl")
    summx, checksx = e9_tables(ext, out, "E9 extension (squares and NS only)")
    e9_summary(summx, out, "E9 extension")
    out.append(f"\nE9 internal checks (max over all rows): eq.(6) difference identity {max(checks['eq6'], checksx['eq6']):.1e}; "
               f"sector residual of z {max(checks['sector'], checksx['sector']):.1e}; |mean z − 1| {max(checks['mean'], checksx['mean']):.1e}; "
               f"|E_1 − 4(1−sqrt c)^2(1−1/n)| {max(checks['E1'], checksx['E1']):.1e}.\n")
    e13 = read(ROOT / "research/paley-196-e9e13-raw-e13.jsonl")
    force = read(ROOT / "research/paley-196-e9e13-raw-e13-forcelp.jsonl")
    e13_tables(e13, out, force)
    print("\n".join(out))


if __name__ == "__main__":
    main()
