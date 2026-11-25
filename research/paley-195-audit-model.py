"""Round 195 audit, MODEL check of a post hoc hypothesis (not Paley data, not evidence
about the target).

Hypothesis H_F (formed by the auditor after seeing the Round 195 values): at q = p^k the
Paley sign array on Z/n is invariant under j -> p j, so its spectrum has multiplicity 2k
instead of 2, and the fluctuation of delta = theta_+ - sqrt n is larger by about sqrt k.

This script tests only whether such a multiplicity effect exists in a RANDOM model:
n prime, u a unit of Z/n of odd order k, s a uniformly random +-1 function on the orbits
of <-1, u> on Z/n minus 0, s(0) = 0.  For each sample theta_+ is the circulant LP
(theta.optimize, shared tool, floating).  Reported: standard deviation of
delta = theta_+ - sqrt n for k = 1, 3, 5 at the same n.

Usage: .venv/bin/python -B research/paley-195-audit-model.py 601 300 1201 120 > research/paley-195-audit-model.json
"""

import json
import sys
from math import sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from theta import optimize  # noqa: E402


def unit_of_order(n, k):
    if k == 1:
        return 1
    for a in range(2, n):
        u = pow(a, (n - 1) // k, n)
        if u != 1:
            return u
    raise ValueError


def random_sign(n, u, k, rng):
    s = np.zeros(n, dtype=np.int8)
    seen = np.zeros(n, dtype=bool)
    seen[0] = True
    for j in range(1, n):
        if seen[j]:
            continue
        val = 1 if rng.random() < 0.5 else -1
        x = j
        for _ in range(k):
            for y in (x, (-x) % n):
                s[y] = val
                seen[y] = True
            x = x * u % n
    return s


def main():
    args = [int(a) for a in sys.argv[1:]]
    out = {}
    rng = np.random.default_rng(19500)
    for n, reps in zip(args[0::2], args[1::2]):
        res = {}
        for k in (1, 3, 5):
            assert (n - 1) % (2 * k) == 0
            u = unit_of_order(n, k)
            assert pow(u, k, n) == 1 and (k == 1 or u != 1)
            vals = []
            for _ in range(reps):
                s = random_sign(n, u, k, rng)
                _, four = optimize(s, 1)
                vals.append(float(four[0]) - sqrt(n))
            vals = np.array(vals)
            res[str(k)] = {"reps": reps, "mean": float(vals.mean()), "sd": float(vals.std(ddof=1)),
                           "rms_about_mean": float(vals.std()), "median": float(np.median(vals))}
        res["sd_ratio_k3_over_k1"] = res["3"]["sd"] / res["1"]["sd"]
        res["sd_ratio_k5_over_k1"] = res["5"]["sd"] / res["1"]["sd"]
        out[str(n)] = res
    json.dump(out, sys.stdout, indent=1)
    print()


if __name__ == "__main__":
    main()
