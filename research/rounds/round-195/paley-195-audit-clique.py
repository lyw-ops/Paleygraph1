"""Round 195 audit: spot check of omega(H), alpha(H) and of the LP columns in the table of
section 4.2 of research/native-claude-weighted-hp-feasibility-195.md.

H is the circulant graph on Z/n with connection set {d : s(d) = +1}; its complement (minus
the loops) has connection set {d : s(d) = -1}.  Both are vertex-transitive, so a maximum
clique may be taken to contain 0.  Own branch and bound with a greedy colouring bound,
bitsets as Python integers.  theta_+ by theta.optimize (shared tool) and the LP with the
extra constraint f >= 0 by scipy.optimize.linprog (own formulation).

Usage: .venv/bin/python -B research/paley-195-audit-clique.py 613 13^3 401 17^2
"""

import importlib.util
import json
import sys
from math import pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.setrecursionlimit(10000)

spec = importlib.util.spec_from_file_location("al", ROOT / "research" / "paley-195-audit-lcrit.py")
AL = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AL)


def max_clique_containing_0(n, conn):
    """Maximum clique of Cay(Z/n, conn) (conn symmetric, 0 not in conn)."""
    cs = set(conn)
    nb = [0] * n
    for v in range(n):
        m = 0
        for d in conn:
            m |= 1 << ((v + d) % n)
        nb[v] = m
    best = [1]

    def expand(cand, size):
        if not cand:
            best[0] = max(best[0], size)
            return
        # greedy colouring of cand
        order, colours = [], []
        rest, colour = cand, 0
        while rest:
            colour += 1
            avail = rest
            while avail:
                v = avail.bit_length() - 1
                order.append(v)
                colours.append(colour)
                rest &= ~(1 << v)
                avail &= ~(1 << v)
                avail &= ~nb[v]
        for v, c in zip(reversed(order), reversed(colours)):
            if size + c <= best[0]:
                return
            expand(cand & nb[v], size + 1)
            cand &= ~(1 << v)

    expand(nb[0], 1)
    return best[0]


def lp_values(sign):
    from theta import optimize
    n = len(sign)
    row, four = optimize(sign, 1)
    theta = float(four[0])
    # f >= 0 version: variables x_j >= 0 for j in support (pairs), maximise 1 + sum x_j
    freqs = np.arange(1, n // 2 + 1)
    support = freqs[sign[freqs] == 1]
    cos = np.cos((2 * pi / n) * (np.multiply.outer(np.r_[0, freqs], support) % n))
    res = linprog(-np.ones(len(support)), A_ub=-cos, b_ub=np.ones(len(freqs) + 1), bounds=(0, None), method="highs")
    return theta, float(1 - res.fun)


def main():
    for text in sys.argv[1:]:
        p, k = (int(x) for x in text.split("^")) if "^" in text else (int(text), 1)
        sign, _ = AL.my_sign(p, k)
        n = len(sign)
        plus = [d for d in range(1, n) if sign[d] == 1]
        minus = [d for d in range(1, n) if sign[d] == -1]
        theta, theta_nonneg = lp_values(sign)
        rec = {"order": text, "n": n, "theta_plus": theta, "theta_nonneg_over_theta": theta_nonneg / theta,
               "omega_H": max_clique_containing_0(n, plus), "alpha_H": max_clique_containing_0(n, minus),
               "sqrt_n": sqrt(n)}
        print(json.dumps(rec), flush=True)


if __name__ == "__main__":
    main()
