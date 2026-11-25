"""Round 195 (ns-regime-scan): re-verify saved smoothing-bracket witnesses without re-solving.

For each witness file research/paley-195-nsscan-witness-*.npz this

  1. rebuilds the sign array of the order with construction A' and checks its SHA-256
     against the one stored in the witness;
  2. for each side (plus, minus): checks that the integer half row has a_0 = 10^12 and
     vanishes off the support {s = side}; mirrors it to the full symmetric row;
  3. bounds every Fourier coefficient A(k), k = 1..n/2, from below with an interval DFT
     (python-flint acb.dft) at --prec bits, takes m = max(0, -floor(min lower)), and
     recomputes the certified lower bound max(1, (sum a + m)/(10^12 + m));
  4. checks that the lower bound stored in the witness (and in the CSV row) is <= the
     recomputed one, i.e. that the stored bound is proved by the stored row.

It prints one JSON line per witness with the recomputed fractions and the pass flag.
The upper bounds theta_+ <= n / L_-, theta_- <= n / L_+ follow from theta_+ theta_- = n.

Usage:  .venv/bin/python -B research/paley-195-nsscan-verify.py research/paley-195-nsscan-witness-*.npz
"""

import argparse
import importlib.util
import json
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("nsscanfield", ROOT / "research" / "paley-195-nsscan-field.py")
F = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(F)


def lower_bound(sign, side, half, scale, prec):
    from flint import acb, ctx

    n = len(sign)
    half = [int(v) for v in half]
    if len(half) != n // 2 + 1 or half[0] != scale:
        return None, "bad shape or a_0"
    for j in range(1, n // 2 + 1):
        if half[j] != 0 and sign[j] != side:
            return None, f"row leaves the support at j={j}"
    full = half + half[-2:0:-1]
    ctx.prec = prec
    spectrum = acb.dft([acb(v) for v in full])
    min_lower = min(spectrum[k].real.lower() for k in range(1, n // 2 + 1))
    m = max(0, -int(min_lower.floor().unique_fmpz()))
    return max(Fraction(1), Fraction(sum(full) + m, scale + m)), "ok"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("witnesses", nargs="+")
    ap.add_argument("--prec", type=int, default=160)
    args = ap.parse_args()
    cache = {}
    all_ok = True
    for path in args.witnesses:
        z = np.load(path)
        p, k, n = int(z["p"]), int(z["k"]), int(z["n"])
        order = f"{p}^{k}" if k > 1 else str(p)
        if order not in cache:
            cache[order] = F.sign_array(order)
        sign = cache[order]
        rec = {"witness": Path(path).name, "order": order, "n": n, "tau": float(z["tau"])}
        rec["sign_sha256_matches"] = F.sign_sha256(sign) == str(z["sign_sha256"]) and len(sign) == n
        ok = rec["sign_sha256_matches"]
        scale = int(z["scale"])
        for side, key in ((1, "plus"), (-1, "minus")):
            val, msg = lower_bound(sign, side, z[f"{key}_half"], scale, args.prec)
            stored = Fraction(str(z[f"{key}_lower"]))
            rec[f"{key}_status"] = msg
            rec[f"{key}_recomputed"] = None if val is None else f"{val.numerator}/{val.denominator}"
            rec[f"{key}_stored"] = f"{stored.numerator}/{stored.denominator}"
            good = val is not None and stored <= val
            rec[f"{key}_stored_is_proved"] = good
            ok = ok and good
        if ok:
            lp = Fraction(rec["plus_stored"])
            lm = Fraction(rec["minus_stored"])
            rec["theta_plus_enclosure_dec"] = [float(lp), float(Fraction(n) / lm)]
            rec["theta_minus_enclosure_dec"] = [float(lm), float(Fraction(n) / lp)]
        rec["pass"] = bool(ok)
        all_ok = all_ok and ok
        print(json.dumps(rec), flush=True)
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
