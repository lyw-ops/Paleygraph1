"""Round 194 (ns-universality-certified): summary table from the saved certificate CSVs.

For each order it intersects all certified enclosures in the input files (each row is
a valid rational enclosure, so the intersection is one too), then encloses
theta_+ - sqrt(n) and theta_+ / sqrt(n) with exact Fraction arithmetic:
sqrt(n) is enclosed by isqrt(n * 10^40) / 10^20 and that value plus 10^-20, and
decimals are rounded outward at 4 places.

Usage (repository root):
  .venv/bin/python -B research/paley-194-nsuniv-table.py research/paley-194-nsuniv-lp-small.csv \
      research/paley-194-nsuniv-lp-primes.csv research/paley-194-nsuniv-smooth.csv \
      > research/paley-194-nsuniv-table.csv
"""

import csv
import sys
from fractions import Fraction
from math import ceil, floor, isqrt

D = 10**4


def down(x):
    return f"{floor(x * D) / D:.4f}"


def up(x):
    return f"{ceil(x * D) / D:.4f}"


def sqrt_bounds(n):
    s = isqrt(n * 10**40)
    return Fraction(s, 10**20), Fraction(s + 1, 10**20)


def main():
    best = {}
    for path in sys.argv[1:]:
        for r in csv.DictReader(open(path)):
            key = r["order"]
            pl, pu = Fraction(r["plus_lower"]), Fraction(r["plus_upper"])
            ml, mu = Fraction(r["minus_lower"]), Fraction(r["minus_upper"])
            method = r["method"] + (f"(tau={r['tau']})" if r["tau"] else "")
            if key not in best:
                best[key] = dict(q=int(r["q"]), p=int(r["p"]), k=int(r["k"]), n=int(r["n"]),
                                 pl=pl, pu=pu, ml=ml, mu=mu, methods=[], float_plus=r["float_plus"])
            b = best[key]
            if pu - pl < b["pu"] - b["pl"]:
                b["best_method"] = method
            b.setdefault("best_method", method)
            b["pl"], b["pu"] = max(b["pl"], pl), min(b["pu"], pu)
            b["ml"], b["mu"] = max(b["ml"], ml), min(b["mu"], mu)
            b["methods"].append(method)
            assert b["pl"] <= b["pu"] and b["ml"] <= b["mu"], key
    w = csv.writer(sys.stdout, lineterminator="\n")
    w.writerow(["order", "q", "p", "k", "n", "label", "tightest_method",
                "theta_plus_lower", "theta_plus_upper", "theta_minus_lower", "theta_minus_upper",
                "diff_lower", "diff_upper", "ratio_lower", "ratio_upper", "float_plus_lp",
                "theta_plus_lower_exact", "theta_plus_upper_exact"])
    for key, b in sorted(best.items(), key=lambda kv: (kv[1]["n"], kv[1]["k"])):
        slo, shi = sqrt_bounds(b["n"])
        w.writerow([key, b["q"], b["p"], b["k"], b["n"], "rational enclosure", b["best_method"],
                    down(b["pl"]), up(b["pu"]), down(b["ml"]), up(b["mu"]),
                    down(b["pl"] - shi), up(b["pu"] - slo),
                    down(b["pl"] / shi), up(b["pu"] / slo), b["float_plus"],
                    f"{b['pl'].numerator}/{b['pl'].denominator}",
                    f"{b['pu'].numerator}/{b['pu'].denominator}"])


if __name__ == "__main__":
    main()
