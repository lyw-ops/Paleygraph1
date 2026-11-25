"""Round 196 (call l2-criterion-necessity): floating check of Lemma D of the report at square orders.

Lemma D.  If H is a subgroup with 1_H in F_sigma, then for the smoothed optimiser f = f_{sigma,tau}
    |H| * ( 1/fhat(0) + (tau/n) * sum_{k in H^perp, k != 0} 1/fhat(k) ) = W,
and the mass of f on H satisfies
    sum_{x in H} f(x)  >=  (|H|/n) fhat(0) + tau (1 - |H|/n)^2 / (W - |H|/fhat(0)).

Checked for q = r^2 with (sigma, H) = (+, B = F_r^x) at every r, (-, N^2) at r = 1 mod 4 and
(+, N^2) at r = 3 mod 4.  Q is cyclic of order n = (r^2-1)/2; the subgroup of order m is the set of
multiples of n/m, and its annihilator is the set of multiples of m.

  .venv/bin/python -B research/paley-196-l2nec-seesaw-check.py > research/paley-196-l2nec-seesaw-check.jsonl
"""

import importlib.util
import json
from math import sqrt
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("l2nec_core", HERE / "paley-196-l2nec-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)


def main():
    for r in (41, 97, 229, 389, 43, 103, 227, 383):
        sign = core.sign_for(f"{r}^2")
        n = len(sign)
        K = core.Kernel(sign)
        cases = [("plus", "B", r - 1)]
        cases.append(("minus", "N2", (r + 1) // 2) if r % 4 == 1 else ("plus", "N2", (r + 1) // 2))
        for tau in (0.2, 0.05, 0.01, 0.002):
            v, res, steps = core.stationary(K, tau, tol=1e-12, anderson=6)
            plus, minus = core.spectra(v, tau)
            W = 1 + tau * (n - 1) / n
            for name, sub, m in cases:
                spectrum = sqrt(n / W) * (plus if name == "plus" else minus)   # fhat
                perp = np.arange(0, n, m)                                       # H^perp = multiples of |H|
                elements = np.arange(0, n, n // m)                              # H = multiples of n/|H|
                assert set(int(x) for x in sign[elements[1:]]) == {1 if name == "plus" else -1}
                S = float(np.sum(1.0 / spectrum[perp[1:]]))
                lhs = m * (1.0 / spectrum[0] + (tau / n) * S)
                mass = float(np.sum(spectrum[perp])) * m / n                    # sum_{x in H} f(x)
                bound = (m / n) * spectrum[0] + tau * (1 - m / n) ** 2 / (W - m / spectrum[0])
                print(json.dumps({"r": r, "tau": tau, "sigma": name, "H": sub, "order_H": m,
                                  "lemma_D_lhs": lhs, "W": W, "fhat0": float(spectrum[0]),
                                  "fhat0_minus_H_over_W": float(spectrum[0]) - m / W,
                                  "mass_on_H": mass, "lower_bound": bound,
                                  "sum_f_sq": float(np.dot(spectrum, spectrum)) / n,
                                  "mass_sq_over_H": mass * mass / m, "residual_l2": res}), flush=True)


if __name__ == "__main__":
    main()
