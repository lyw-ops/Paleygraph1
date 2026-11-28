"""Round 196 (call l2-criterion-necessity): numerical checks of the exact statements of the report.

Floating checks of identities that the report proves; each line is a JSON record with the two sides.

  1. Proposition 1 (cliques:h): closed form  ||A_+||^2 = W((h-1)(1 - tau/W)^2 + 1),
     ||A_-||^2 = W(1 + c^2 (n - h)),  c = (1/h)(1 - (tau/W)/(a h + tau/W)),  a = 1 - tau/W.
  2. Proposition 2 (balanced:h): lower bound ||A_+||^2 >= h/W, and theta_+ = theta_- = 2h by LP (small h).
  3. Proposition 3 (twocopies:r, lex:r): reductions to the square order r^2,
        twocopies:  sum f_+^2 = sum f_{sq,+}^2 at tau_1 = tau / (1 + tau/(2 n_1)),
        lex:        sum f_+^2 = (sum f_{sq,+}^2 at tau/2  +  1) / 2.
  4. Lemma B (bracket): sqrt(n/W) A_sigma(0) >= theta_sigma / W wherever theta is exact.
  5. Square sizes: the three-parameter ansatz
        ||A_+||^2 ~ W[(r-2)((1-tau)/(1+tau))^2 + 1 + (2 tau/(1+tau))^2]
     against the measured value (a heuristic, not a proved identity).

  .venv/bin/python -B research/paley-196-l2nec-reduction-check.py > research/paley-196-l2nec-reduction-check.jsonl
"""

import importlib.util
import json
import sys
from math import sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, HERE / file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


core = load("l2nec_core", "paley-196-l2nec-core.py")
models = load("l2nec_models", "paley-196-l2nec-models.py")

TOL = 1e-12


def solve(K, tau):
    v, res, steps = core.stationary(K, tau, tol=TOL, anderson=6)
    out = core.stationary_summary(K, v, tau)
    out["residual_l2"] = res
    return out


def main():
    taus = [0.2, 0.05, 0.01, 0.002]
    # 1. cliques closed form
    for h in (10, 30, 100, 300):
        K, info, _ = models.build(f"cliques:{h}")
        n = h * h
        for tau in taus:
            s = solve(K, tau)
            W = s["W"]
            a = 1 - tau / W
            c = (1 / h) * (1 - (tau / W) / (a * h + tau / W))
            print(json.dumps({"check": "prop1_closed_form", "h": h, "tau": tau,
                              "norm_A_plus_sq": s["norm_A_plus"] ** 2,
                              "closed_form_plus": W * ((h - 1) * a * a + 1),
                              "norm_A_minus_sq": s["norm_A_minus"] ** 2,
                              "closed_form_minus": W * (1 + c * c * (n - h)),
                              "A_plus_0_scaled": sqrt(n / W) * s["A_plus_0"],
                              "closed_form_value": a * h + 1 - a,
                              "bracket_lower_theta_over_W": h / W}), flush=True)
    # 2. balanced lower bound (+ LP at small h)
    sys.path.insert(0, str(ROOT))
    from theta import optimize
    for h in (5, 10, 20, 100, 300):
        K, info, sign = models.build(f"balanced:{h}")
        n = 4 * h * h
        lp = None
        if n <= 2000:
            lp = [float(optimize(sign, 1)[1][0]), float(optimize(sign, -1)[1][0])]
        for tau in taus:
            s = solve(K, tau)
            W = s["W"]
            print(json.dumps({"check": "prop2_lower_bound", "h": h, "tau": tau, "theta_lp_plus_minus": lp,
                              "two_h": 2 * h, "norm_A_plus_sq": s["norm_A_plus"] ** 2,
                              "lower_bound_h_over_W": h / W, "norm_A_minus_sq": s["norm_A_minus"] ** 2,
                              "value_plus": sqrt(n / W) * s["A_plus_0"], "bracket_lower": 2 * h / W}), flush=True)
    # 3. reductions to the square
    for r in (13, 41, 43, 97, 103):
        sq = core.Kernel(core.sign_for(f"{r}^2"))
        n1 = sq.n
        Kt, _, _ = models.build(f"twocopies:{r}")
        Kl, _, _ = models.build(f"lex:{r}")
        for tau in taus:
            st = solve(Kt, tau)
            sl = solve(Kl, tau)
            tau1 = tau / (1 + tau / (2 * n1))
            s1 = solve(sq, tau1)
            s2 = solve(sq, tau / 2)
            f1 = s1["norm_A_plus"] ** 2 / s1["W"]
            f2 = s2["norm_A_plus"] ** 2 / s2["W"]
            print(json.dumps({"check": "prop3_reductions", "r": r, "tau": tau,
                              "twocopies_sum_f_plus_sq": st["norm_A_plus"] ** 2 / st["W"],
                              "square_sum_f_plus_sq_at_tau1": f1,
                              "lex_sum_f_plus_sq": sl["norm_A_plus"] ** 2 / sl["W"],
                              "half_of_square_at_half_tau_plus_one": (f2 + 1) / 2,
                              "twocopies_value": sqrt(Kt.n / st["W"]) * st["A_plus_0"],
                              "lex_value": sqrt(Kl.n / sl["W"]) * sl["A_plus_0"],
                              "theta_plus": r - 1, "bracket_lower_twocopies": (r - 1) / st["W"]}), flush=True)
    # 5. ansatz for the plus norm at squares
    for r in (41, 43, 97, 103, 229, 227, 389, 383):
        sq = core.Kernel(core.sign_for(f"{r}^2"))
        for tau in taus:
            s = solve(sq, tau)
            W = s["W"]
            a = (1 - tau) / (1 + tau)
            b = 2 * tau / (1 + tau)
            print(json.dumps({"check": "square_plus_ansatz", "r": r, "tau": tau,
                              "norm_A_plus": s["norm_A_plus"],
                              "ansatz": sqrt(W * ((r - 2) * a * a + 1 + b * b)),
                              "audit_prediction_sqrt_r_minus_1_W": sqrt((r - 1) * W),
                              "value_plus": sqrt(sq.n / W) * s["A_plus_0"], "r_minus_1_over_1_plus_tau": (r - 1) / (1 + tau)}), flush=True)


if __name__ == "__main__":
    main()
