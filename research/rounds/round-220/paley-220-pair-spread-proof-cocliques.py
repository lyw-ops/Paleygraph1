"""Round 220 proof lane: maximum cocliques of the clique-side graph at q = r^2.

Companion of research/native-claude-optimal-pair-spread-220.md, Section 4.3;
loads the field code of research/paley-220-pair-spread-proof-checks.py.
Exhaustive enumeration in integers, then floating-point character sums.

The graph is the Cayley graph on Q (cyclic, index j <-> g^(2j)) with x ~ y
iff s(y/x) = +1.  The cosets of B = F_r^* are cliques, so a coclique has at
most (r+1)/2 points.  The program lists the cocliques of that size through
the identity, counts those that meet every coset of B, and for each
frequency k with lambda_k = r outside the annihilator of B reports the
largest |sum_{c in C} k(c)| over them.

Run from the repository root with
  OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-220-pair-spread-proof-cocliques.py --squares 7 11 13 --out ...
"""

import argparse
import importlib.util
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("checks220", os.path.join(HERE, "paley-220-pair-spread-proof-checks.py"))
ck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ck)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--squares", type=int, nargs="+", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    box = [None]
    with open(args.out, "w", newline="") as out:
        for r in args.squares:
            s = ck.sign_square(r)
            n = len(s)
            m = (r + 1) // 2
            lam = np.fft.fft(s).real
            top = [k for k in range(1, n) if lam[k] > r - 1e-7]
            extra = [k for k in top if k % (r - 1)]
            found = []

            def extend(cur, cand):
                if len(cur) == m:
                    found.append(tuple(cur))
                    return
                for idx, j in enumerate(cand):
                    rest = [x for x in cand[idx + 1:] if s[(x - j) % n] == -1]
                    if len(cur) + 1 + len(rest) >= m:
                        extend(cur + [j], rest)

            extend([0], [j for j in range(1, n) if s[j] == -1])
            transversal = sum(1 for C in found if len({j % m for j in C}) == m)
            w = np.exp(2j * np.pi / n)
            best_extra = max((max(abs(sum(w ** (k * j) for j in C)) for C in found) for k in extra), default=0.0)
            least_extra = min((max(abs(sum(w ** (k * j) for j in C)) for C in found) for k in extra), default=0.0)
            in_a = [k for k in top if k % (r - 1) == 0]
            worst_a = max((max(abs(sum(w ** (k * j) for j in C)) for C in found) for k in in_a), default=0.0)
            ck.emit(box, out, {
                "r": r, "n": n, "coclique_size": m,
                "max_cocliques_through_identity": len(found),
                "meeting_every_coset_of_B": transversal,
                "nonsquare_direction_lines_through_identity": m,
                "frequencies_lambda_eq_r": len(top),
                "of_which_outside_annihilator": len(extra),
                "least_over_those_of_max_abs_character_sum": ck.fmt(float(least_extra)),
                "largest_over_those_of_max_abs_character_sum": ck.fmt(float(best_extra)),
                "max_abs_character_sum_on_annihilator": ck.fmt(float(worst_a)),
            })
    return 0


if __name__ == "__main__":
    sys.exit(main())
