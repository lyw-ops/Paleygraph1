"""Round 195 audit: independent re-computation of theta_+ at the eight Round 194 non-square
orders (research/paley-194-nsuniv-table.csv), on which all three Round 195 calls rely.

Sign arrays from my own field construction (paley-195-audit-lcrit.my_sign; a different
generator, i.e. a unit multiplier of Z/n, which does not change theta).
  n <= 2500 : floating LP theta.optimize (shared tool)            -> value
  all       : smoothing.smoothing at tau = 1e-4 + smoothing.certify (shared tool,
              interval DFT) -> rational bracket [L_+, n / L_-]
Compared with the Round 194 enclosure of theta_+.

Usage: .venv/bin/python -B research/paley-195-audit-oldns.py > research/paley-195-audit-oldns.jsonl
"""

import csv
import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import smoothing as S  # noqa: E402
from theta import optimize  # noqa: E402

spec = importlib.util.spec_from_file_location("al", ROOT / "research" / "paley-195-audit-lcrit.py")
AL = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AL)

table = {r["order"]: r for r in csv.DictReader(open(ROOT / "research" / "paley-194-nsuniv-table.csv"))}
for order in ["5^3", "13^3", "5^5", "17^3", "29^3", "37^3", "41^3", "5^7"]:
    p, k = (int(x) for x in order.split("^"))
    sign, _ = AL.my_sign(p, k)
    n = len(sign)
    lo194 = Fraction(table[order]["theta_plus_lower_exact"])
    hi194 = Fraction(table[order]["theta_plus_upper_exact"])
    rec = {"order": order, "n": n, "r194": [float(lo194), float(hi194)]}
    if n <= 2500:
        rec["lp_float"] = float(optimize(sign, 1)[1][0])
        rec["lp_inside_r194_within_1e-7"] = bool(float(lo194) - 1e-7 <= rec["lp_float"] <= float(hi194) + 1e-7)
    vec, metrics = S.smoothing(sign, 1e-4, 1e-10, 200000)
    lp, _, lm, _ = S.certify(sign, vec, 1e-4)
    lo, hi = lp, Fraction(n) / lm
    rec["bracket_tau1e-4"] = [float(lo), float(hi)]
    rec["bracket_intersects_r194"] = bool(max(lo, lo194) <= min(hi, hi194))
    rec["r194_inside_bracket"] = bool(lo <= lo194 and hi194 <= hi)
    print(json.dumps(rec), flush=True)
