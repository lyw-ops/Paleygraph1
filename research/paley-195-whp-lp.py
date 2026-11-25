"""Round 195, call weighted-hp-feasibility: small LP controls (floating diagnostics).

For each order q (primes, non-square prime powers, squares; all n <= about 1250):
  theta_plus        float LP optimum (theta.optimize, unmodified)
  theta_nonneg      the same LP with the extra constraint f >= 0   (Schrijver-type class)
  neg_mass          sum of |negative part| of the optimiser / sum of |f| on D_+
  delsarte_global   value of F = delta_0 + c 1_Q on (F_q, +), c = 2/(sqrt q + 1)  (= sqrt q)
  delsarte_local    value of its restriction f0 = delta_1 + c 1_{D_+} to Q, and the minimum of
                    its transform (must be >= 0)
  dual_const        best bound from the dual family Gamma = a delta_1 + b 1_{D_-}
  omega_H, alpha_H  exact clique and independence numbers of H (bitset branch and bound)
  hp_clique_bound   (sqrt(4n+1) - 1)/2

Everything here is floating point except omega_H and alpha_H (exact integer search).
Saved certified values are not recomputed for large orders; the largest n here is 1249.

Usage: .venv/bin/python -B research/paley-195-whp-lp.py
Writes research/paley-195-whp-lp.csv
"""

import csv
import importlib.util
import sys
import time
from math import isqrt, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import theta as T  # noqa: E402  (read-only use)

spec = importlib.util.spec_from_file_location(
    "nsuniv_field", ROOT / "research" / "paley-194-nsuniv-field.py")
F = importlib.util.module_from_spec(spec)
spec.loader.exec_module(F)

OUT = ROOT / "research" / "paley-195-whp-lp.csv"

ORDERS = [(29, 1), (41, 1), (97, 1), (113, 1), (5, 3), (137, 1), (7, 2), (13, 2), (3, 6),
          (17, 2), (401, 1), (613, 1), (1009, 1), (1601, 1), (1997, 1), (2161, 1), (13, 3),
          (2213, 1), (2477, 1)]
CLIQUE_LIMIT_N = 1250


def build_sign(p, k):
    if k == 1:
        return T.paley_sign(p)
    s, _ = F.sign_a(p, k)
    return s


def lp_nonneg(sign):
    """max sum f, f(1) = 1, supp f in {1} + D_+, f >= 0 on D_+, transform >= 0."""
    n = len(sign)
    freqs = np.arange(1, n // 2 + 1)
    support = freqs[sign[freqs] == 1]
    if len(support) == 0:
        return 1.0
    cosine = np.cos((2 * pi / n) * (np.multiply.outer(freqs, support) % n))
    res = linprog(-np.ones(len(support)), A_ub=-cosine, b_ub=np.ones(len(freqs)),
                  bounds=(0, None), method="highs")
    if not res.success:
        raise RuntimeError(res.message)
    # variables carry the mass of an inverse pair {j, n - j}; j = n/2 is its own inverse
    return 1.0 - res.fun


def max_clique(adj, candidates):
    """Exact maximum clique inside the vertex set `candidates` (bit mask); adj[v] bit masks.

    Tomita-style branch and bound with greedy colouring bounds.
    """
    best = 0

    def colour_order(pset):
        order, bounds = [], []
        colour = 0
        uncoloured = pset
        while uncoloured:
            colour += 1
            avail = uncoloured
            while avail:
                v = avail.bit_length() - 1
                bit = 1 << v
                uncoloured &= ~bit
                avail &= ~bit
                avail &= ~adj[v]
                order.append(v)
                bounds.append(colour)
        return order, bounds

    def expand(pset, size):
        nonlocal best
        order, bounds = colour_order(pset)
        for i in range(len(order) - 1, -1, -1):
            if size + bounds[i] <= best:
                return
            v = order[i]
            new = pset & adj[v]
            if new:
                expand(new, size + 1)
            elif size + 1 > best:
                best = size + 1
            pset &= ~(1 << v)

    expand(candidates, 0)
    return best


def circulant_clique_number(sign, edge_sign):
    """Clique number of the circulant graph on Z/n with connection set {j : sign[j] = edge_sign}."""
    n = len(sign)
    conn = [j for j in range(1, n) if sign[j] == edge_sign]
    if not conn:
        return 1
    base = 0
    for j in conn:
        base |= 1 << j
    full = (1 << n) - 1
    adj = [((base << v) | (base >> (n - v))) & full for v in range(n)]
    # vertex-transitive: a maximum clique may be taken through vertex 0
    return 1 + max_clique(adj, adj[0])


def main():
    sys.setrecursionlimit(10000)
    fields = ["q", "p", "k", "n", "class", "sqrt_n", "theta_plus", "theta_nonneg",
              "nonneg_over_theta", "neg_mass", "delsarte_global", "sqrt_q", "delsarte_local",
              "delsarte_local_min_transform", "delsarte_local_over_sqrt_n", "dual_const",
              "dual_const_over_sqrt_n", "hp_clique_bound", "omega_H", "alpha_H",
              "n_over_alpha_H", "seconds"]
    with open(OUT, "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for p, k in ORDERS:
            start = time.time()
            q = p ** k
            n = (q - 1) // 2
            sign = build_sign(p, k)
            assert len(sign) == n and sign[0] == 0
            assert np.array_equal(sign[1:], sign[1:][::-1])
            cls = "prime" if k == 1 else ("square" if k % 2 == 0 else "nonsquare-power")
            row, spectrum = T.optimize(sign, 1)
            theta_plus = float(row.sum())
            on_plus = row[sign == 1]
            neg_mass = float(-on_plus[on_plus < 0].sum() / np.abs(on_plus).sum()) if len(on_plus) else 0.0
            theta_nonneg = lp_nonneg(sign)

            # additive Delsarte function and its restriction to Q
            c = 2 / (sqrt(q) + 1)
            delsarte_global = 1 + c * (q - 1) / 2
            f0 = np.zeros(n)
            f0[0] = 1
            f0[sign == 1] = c
            assert int((sign == 1).sum()) == (q - 5) // 4
            spec0 = np.fft.fft(f0).real
            # dual family: Gamma = a delta_1 + b 1_{D_-}, transform >= 0, mean 1; bound Gamma(1) = a
            # i.e. phi = delta_1 + t 1_{D_-} feasible for theta_minus, bound n / sum(phi)
            ind_minus = (sign == -1).astype(float)
            spec_minus = np.fft.fft(ind_minus).real
            t = 1 / max(-spec_minus.min(), 1e-300)
            dual_const = n / (1 + t * ind_minus.sum())

            rec = {"q": q, "p": p, "k": k, "n": n, "class": cls, "sqrt_n": sqrt(n),
                   "theta_plus": theta_plus, "theta_nonneg": theta_nonneg,
                   "nonneg_over_theta": theta_nonneg / theta_plus, "neg_mass": neg_mass,
                   "delsarte_global": delsarte_global, "sqrt_q": sqrt(q),
                   "delsarte_local": float(f0.sum()),
                   "delsarte_local_min_transform": float(spec0.min()),
                   "delsarte_local_over_sqrt_n": float(f0.sum()) / sqrt(n),
                   "dual_const": dual_const, "dual_const_over_sqrt_n": dual_const / sqrt(n),
                   "hp_clique_bound": (sqrt(4 * n + 1) - 1) / 2}
            if n <= CLIQUE_LIMIT_N:
                rec["omega_H"] = circulant_clique_number(sign, 1)
                rec["alpha_H"] = circulant_clique_number(sign, -1)
                rec["n_over_alpha_H"] = n / rec["alpha_H"]
            rec["seconds"] = round(time.time() - start, 1)
            writer.writerow(rec)
            fh.flush()
            print({key: (round(val, 4) if isinstance(val, float) else val) for key, val in rec.items()},
                  flush=True)


if __name__ == "__main__":
    main()
