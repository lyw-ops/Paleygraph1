"""Round 195, call weighted-hp-feasibility: cross-check of the clique search in paley-195-whp-lp.py.

Compares the colouring branch and bound with a plain recursive enumeration (no bounding
other than |R| + |P| <= best) on small orders, for both connection sets.

Usage: .venv/bin/python -B research/paley-195-whp-cliquecheck.py
"""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("whp_lp", ROOT / "research" / "paley-195-whp-lp.py")
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)


def naive_clique_number(sign, edge_sign):
    n = len(sign)
    conn = {j for j in range(1, n) if sign[j] == edge_sign}
    nbr0 = sorted(conn)
    best = 0

    def rec(size, cands):
        nonlocal best
        if size > best:
            best = size
        if size + len(cands) <= best:
            return
        for idx, v in enumerate(cands):
            if size + len(cands) - idx <= best:
                return
            rec(size + 1, [u for u in cands[idx + 1:] if (u - v) % n in conn])

    rec(0, nbr0)
    return 1 + best


def main():
    for p, k in [(29, 1), (41, 1), (97, 1), (113, 1), (5, 3), (137, 1), (7, 2), (13, 2),
                 (17, 2), (401, 1), (613, 1), (3, 6)]:
        sign = L.build_sign(p, k)
        rec = {"q": p ** k}
        for name, edge in (("omega_H", 1), ("alpha_H", -1)):
            fast = L.circulant_clique_number(sign, edge)
            slow = naive_clique_number(sign, edge)
            rec[name] = fast
            rec[name + "_naive"] = slow
            assert fast == slow, (p, k, name, fast, slow)
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
