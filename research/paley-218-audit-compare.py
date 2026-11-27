"""Round 218 audit: compare the audit recomputation with the saved scaling rows,
and recheck the summary statements of the scaling report from its CSV files.

Reads research/paley-218-audit-*.jsonl (audit output) and the worker's
research/paley-218-tail-scaling-*.csv (read only).  Prints to stdout.
"""

import csv
import glob
import json
from math import log, sqrt

import numpy as np

R = "research/"
ETAS = ("0.005", "0.02", "0.05", "0.1")


def load(name):
    with open(R + name, newline="") as handle:
        return list(csv.DictReader(handle))


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


saved = {}
for name, kind in (("paley-218-tail-scaling-primes.csv", "prime"), ("paley-218-tail-scaling-primes-ext.csv", "prime"),
                   ("paley-218-tail-scaling-primes-minus.csv", "prime"), ("paley-218-tail-scaling-squares.csv", "square")):
    for row in load(name):
        saved[(kind, int(row["q"]), int(row["side"]))] = row
walsh = {int(row["m_side"]): row for row in load("paley-218-tail-scaling-walsh.csv")}

PAIRS = [("tail_0", "tail_0.0")] + [(f"tail_{e}", f"tail_{e}") for e in ETAS] + [
    ("max_deficit", "max_deficit"), ("W_l2_ratio", "W_l2_ratio"), ("S_frac", "S_frac"),
    ("rq_W", "rq_W"), ("y0_l2", "y0_l2"), ("y0_neg_max_over_d", "y0_neg_max_over_d"),
    ("g", "g"), ("m", "m"), ("rho_l2_ratio", "rho_l2_ratio"), ("rho_linf", "rho_linf"),
] + [(f"xc_tail_{e}", f"xc_tail_{e}") for e in ETAS]

print("== 1. audit recomputation against saved rows ==")
print("kind,q_or_m,side,n,columns_compared,max_abs_diff,max_rel_diff,worst_column,tail_0.005(audit),tail_0.005(saved)")
worst_all = 0.0
count = 0
for path in sorted(glob.glob(R + "paley-218-audit-*.jsonl")):
    for line in open(path):
        mine = json.loads(line)
        kind = mine["kind"]
        if kind in ("prime", "prime-dense"):
            ref = saved.get(("prime", mine["q"], mine["side"]))
            key = mine["q"]
        elif kind == "square":
            ref = saved.get(("square", mine["q"], mine["side"]))
            key = mine["q"]
        else:
            ref = walsh.get(mine["m_side"])
            key = mine["m_side"]
        if ref is None:
            print(f"{kind},{key},{mine['side']},{mine['n']},no saved row")
            continue
        max_abs, max_rel, worst, used = 0.0, 0.0, "", 0
        for theirs, ours in PAIRS:
            a, b = num(ref.get(theirs)), mine.get(ours)
            if b is None or a != a:
                continue
            used += 1
            diff = abs(a - b)
            rel = diff / max(abs(a), 1e-300) if a != 0 else (0.0 if b == 0 else float("inf"))
            # a tail of the order of rounding in F cannot be compared relatively
            if theirs.startswith(("tail", "xc_tail")) and max(abs(a), abs(b)) < 1e-12:
                rel = 0.0
            if diff > max_abs:
                max_abs = diff
            if rel > max_rel:
                max_rel, worst = rel, theirs
        worst_all = max(worst_all, max_rel)
        count += 1
        print(f"{kind},{key},{mine['side']},{mine['n']},{used},{max_abs:.3e},{max_rel:.3e},{worst},"
              f"{mine['tail_0.005']:.6e},{num(ref['tail_0.005']):.6e}")
print(f"rows compared: {count}; largest relative difference over all compared columns: {worst_all:.3e}")

print()
print("== 2. statements of the scaling report rechecked from its CSV files ==")
ladder = load("paley-218-tail-scaling-primes.csv") + load("paley-218-tail-scaling-primes-ext.csv")
smooth = load("paley-218-tail-scaling-primes-smooth.csv")
minus = load("paley-218-tail-scaling-primes-minus.csv")
squares = load("paley-218-tail-scaling-squares.csv")
wal = load("paley-218-tail-scaling-walsh.csv")
print("ladder rows", len(ladder), "classes", sorted({r["q_mod8"] for r in ladder}),
      "per class", [sum(r["q_mod8"] == c for r in ladder) for c in ("1", "5")],
      "range", min(int(r["q"]) for r in ladder), max(int(r["q"]) for r in ladder))
print("smooth rows", len(smooth), "max", max(int(r["q"]) for r in smooth),
      "reverse rows", len(minus), "square rows", len(squares), "walsh rows", len(wal))
for label, rows in (("ladder", ladder), ("smooth", smooth), ("reverse", minus)):
    for e in ETAS:
        nz = [r for r in rows if num(r[f"tail_{e}"]) > 0]
        if nz:
            top = max(nz, key=lambda r: int(r["q"]))
            above = sum(int(r["q"]) > int(top["q"]) for r in rows)
            print(f"{label} eta={e}: largest order with nonzero tail {top['q']} tail {num(top[f'tail_{e}']):.3g}; orders above {above}")
        else:
            print(f"{label} eta={e}: none nonzero; rows {len(rows)}")


def fit(rows, col, lo, transform=lambda r, v: v):
    pts = [(log(int(r["n"])), log(transform(r, num(r[col])))) for r in rows if int(r["q"]) >= lo and transform(r, num(r[col])) > 0]
    x, y = np.array(pts).T
    A = np.vstack([x, np.ones_like(x)]).T
    coef, res, *_ = np.linalg.lstsq(A, y, rcond=None)
    resid = y - A @ coef
    s2 = float(resid @ resid) / (len(x) - 2)
    se = sqrt(s2 / float(np.sum((x - x.mean()) ** 2)))
    return len(x), coef[0], se, np.exp(coef[1]), sqrt(float(np.mean(resid ** 2)))


print("quantity,sample,points,exponent,stderr,prefactor,rms")
for col, name, tr in (
    ("max_deficit", "max deficit", None), ("tail_0", "tail eta=0", None),
    ("tail_0.005", "tail eta=0.005 nonzero", None), ("W_l2_ratio", "W_l2/(d n^1/4)", None),
    ("W_l1_ratio", "W_l1/(d sqrt n)", None), ("support_ratio", "S sqrt p/n", None),
    ("gap", "gap", None), ("gap_logT", "gap log", None),
    ("rq_W", "1+RQ", lambda r, v: 1 + v), ("y0_l2", "y0_l2/sqrt n", None),
    ("y0_neg_max_over_d", "max(-y0)/d", None), ("rminus_ratio", "(I+K)W/(d n^1/4)", None),
    ("rho_l2_ratio", "rho_l2/n^1/4", None), ("rho_linf", "rho_inf", None),
):
    for lo in (1000, 100000):
        k, slope, se, pre, rms = fit(ladder, col, lo, tr or (lambda r, v: v))
        print(f"{name},p>={lo},{k},{slope:+.3f},{se:.3f},{pre:.3g},{rms:.3g}")

big = [r for r in ladder if int(r["q"]) >= 100000]
dm = [num(r["max_deficit"]) * int(r["d"]) for r in ladder]
dmb = [num(r["max_deficit"]) * int(r["d"]) for r in big]
print(f"d*max(E-U): all {min(dm):.2f}..{max(dm):.2f}; p>=1e5 {min(dmb):.2f}..{max(dmb):.2f}")
w2 = [(num(r["W_l2_ratio"]) * int(r["d"])) ** 2 * sqrt(int(r["n"])) / int(r["n"]) for r in big]
print(f"||W_-||^2/n for p>=1e5: {min(w2):.3f}..{max(w2):.3f}")
ng = [num(r["y0_neg_max_over_d"]) * int(r["d"]) for r in ladder]
print(f"max(-y_b^0) over the ladder: {min(ng):.2f}..{max(ng):.2f}")
y2 = [num(r["y0_l2"]) ** 2 for r in big]
print(f"||y_b^0||^2/n for p>=1e5: {min(y2):.4f}..{max(y2):.4f}; 4*sqrt(2) = {4 * sqrt(2):.4f}")
sf_ = [num(r["S_frac"]) for r in ladder]
print(f"|S|/n over the ladder: {min(sf_):.3f}..{max(sf_):.3f}")
gf = [num(r["gap"]) / num(r["gap_free"]) for r in big]
print(f"gap/free gap for p>=1e5: {min(gf):.3f}..{max(gf):.3f}")
gl = [num(r["gap_logT"]) for r in ladder]
print(f"gap*log(2+T) over the ladder: {min(gl):.4f}..{max(gl):.4f}")
rq = [1 + num(r["rq_W"]) for r in big]
print(f"1+RQ for p>=1e5: {min(rq):.3f}..{max(rq):.3f}")
fl = [(num(r["W_l1_ratio"]) * int(r["d"]) * sqrt(int(r["n"]))) ** 2 / (int(r["n"]) * (num(r["W_l2_ratio"]) * int(r["d"]) * int(r["n"]) ** 0.25) ** 2) for r in big]
print(f"flatness ||W||_1^2/(n||W||_2^2) for p>=1e5: {min(fl):.3f}..{max(fl):.3f}")

# Section 4.2 inequality on every saved row where B <= eta d
cases, worst, viol = 0, 0.0, 0
for rows in (ladder, smooth, minus, squares, wal):
    for r in rows:
        for e in ETAS:
            if num(r["B"]) <= float(e) * int(r["d"]):
                cases += 1
                lhs = sqrt(num(r[f"tail_{e}"]))
                rhs = num(r["W_l2_ratio"]) + num(r["rho_l2_ratio"])
                viol += lhs > rhs * (1 + 1e-12)
                if rhs > 0:
                    worst = max(worst, lhs / rhs)
print(f"Section 4.2 inequality: cases {cases}, violations {viol}, largest lhs/rhs {worst:.3f}")
res = {}
for rows in (ladder, smooth, minus, squares):
    for r in rows:
        for c in ("res_UE", "res_terminal", "res_sector", "res_K2", "res_Kpad", "lanczos_resid"):
            res[c] = max(res.get(c, 0.0), num(r[c]))
print("max residuals over prime and square rows:", {k: f"{v:.3g}" for k, v in res.items()})
sq = [r for r in squares if r["side"] == "-1"]
print("square reverse side: tail_0.005", f"{min(num(r['tail_0.005']) for r in sq):.3f}..{max(num(r['tail_0.005']) for r in sq):.3f}",
      "W ratio", f"{min(num(r['W_l2_ratio']) for r in sq):.3f}..{max(num(r['W_l2_ratio']) for r in sq):.3f}",
      "W^2/(d^2 sqrt n)", f"{min(num(r['W_l2_ratio'])**2 for r in sq):.3f}..{max(num(r['W_l2_ratio'])**2 for r in sq):.3f}")
print("walsh: tail_0.005", f"{min(num(r['tail_0.005']) for r in wal):.4f}..{max(num(r['tail_0.005']) for r in wal):.4f}",
      "limit", f"{(sqrt(2) - 1 - 0.005) ** 2 / sqrt(2):.4f}", "tail_0.1 last", wal[-1]["tail_0.1"][:8],
      "limit", f"{(sqrt(2) - 1 - 0.1) ** 2 / sqrt(2):.4f}")
