"""Round 194 audit: longest constant runs chi(1 - z^k), k = 1, 2, ..., over all z in Q,
at non-square prime powers, nearby primes and squares (exact field arithmetic, audit's
own construction).  Finite evidence on the (GP-Sub) sector-constancy statement by field type.

Usage:  .venv/bin/python -B research/paley-194-audit-runs.py > research/paley-194-audit-runs.jsonl
"""
import importlib.util
import json
from math import sqrt
from pathlib import Path

R = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("arith", R / "paley-194-audit-arith.py")
A = importlib.util.module_from_spec(spec)
spec.loader.exec_module(A)

for p, k in ((5, 3), (113, 1), (137, 1), (13, 3), (2161, 1), (2213, 1), (5, 5), (3121, 1), (3137, 1),
             (17, 3), (4909, 1), (4933, 1), (47, 2), (53, 2), (67, 2), (73, 2)):
    F = A.Field(p, k)
    q = F.q
    sv = F.sign_vector()
    best = {1: 0, -1: 0}
    for t in range(2, q - 1, 2):
        s1 = int(sv[t])
        run = 1
        while True:
            nxt = (t * (run + 1)) % (q - 1)
            if nxt == 0 or int(sv[nxt]) != s1:
                break
            run += 1
        best[s1] = max(best[s1], run)
    print(json.dumps({"q": q, "p": p, "k": k, "sqrt_q": round(sqrt(q), 3),
                      "longest_plus_run": best[1], "longest_minus_run": best[-1],
                      "plus_over_sqrt_q": round(best[1] / sqrt(q), 3),
                      "minus_over_sqrt_q": round(best[-1] / sqrt(q), 3)}), flush=True)
