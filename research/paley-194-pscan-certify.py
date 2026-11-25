"""Round 194: rational enclosures for a pre-registered subsample (theta.certify, scale 1e10).

Subsample: every p = 1 mod 4 with p <= 1000, every 10th prime of the list in (1000, 5000],
and the paired random circulant draw (draw 0) for every p <= 1000.
Each enclosure is [lower(theta_+), n / lower(theta_-)], proved with exact rational arithmetic
from a rounded LP candidate (theta.optimize, as in `theta.py --certify`).
"""

import csv
import os
import sys
from fractions import Fraction
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import theta  # noqa: E402
from importlib import import_module  # noqa: E402

scan = import_module("paley-194-pscan-scan")
OUT = os.path.join(scan.ROOT, "research", "paley-194-pscan-certified.csv")
FIELDS = ["kind", "p", "n", "draw", "plus_lower", "plus_upper", "minus_lower", "minus_upper",
          "plus_lower_float", "plus_upper_float", "width"]
SCALE = 10**10


def subsample():
    small = scan.primes_1mod4(5, 1000)
    mid = scan.primes_1mod4(1001, 5000)[::10]
    return [("paley", p) for p in small + mid] + [("random", p) for p in small]


def certify_one(item):
    kind, p = item
    if kind == "paley":
        sign = theta.paley_sign(p)
    else:
        sign = scan.random_sign((p - 1) // 2, p, 0)
    n = len(sign)
    plus_row, _ = theta.optimize(sign, 1)
    minus_row, _ = theta.optimize(sign, -1)
    cos = theta.cosine_intervals(n, SCALE)
    lo_plus = theta.certify(sign, 1, plus_row, cos, SCALE)
    lo_minus = theta.certify(sign, -1, minus_row, cos, SCALE)
    up_plus = Fraction(n) / lo_minus
    up_minus = Fraction(n) / lo_plus
    assert lo_plus <= up_plus and lo_minus <= up_minus
    return {"kind": kind, "p": p, "n": n, "draw": 0 if kind == "random" else "",
            "plus_lower": str(lo_plus), "plus_upper": str(up_plus),
            "minus_lower": str(lo_minus), "minus_upper": str(up_minus),
            "plus_lower_float": repr(float(lo_plus)), "plus_upper_float": repr(float(up_plus)),
            "width": repr(float(up_plus - lo_plus))}


def main():
    workers = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    done = set()
    if os.path.exists(OUT):
        with open(OUT) as fh:
            done = {(r["kind"], int(r["p"])) for r in csv.DictReader(fh)}
    items = [it for it in subsample() if it not in done]
    new = not os.path.exists(OUT)
    with open(OUT, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        if new:
            w.writeheader()
        with Pool(workers) as pool:
            for row in pool.imap(certify_one, items):
                w.writerow(row)
                fh.flush()
                print(row["kind"], row["p"], row["width"], file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
