"""Round 194 audit: arithmetic cross-checks (floating character sums on an exact field).

Uses the audit's own field construction (research/paley-194-audit-theta.py: trial-division
modulus, squares by enumeration).  Character sums are floating (complex128); the field
arithmetic and the sign patterns are exact.

  R1   Remark 1 of the inventory report (C3 section 6.3): q = r^2, N = norm-one subgroup.
       Checks N subset Q, s = (-1)^((r+1)/2) on N^2 minus {1}, the opposite sign on
       N minus N^2, the co-clique property of N^2 for r = 1 mod 4, the longest constant
       runs chi(1 - z^k), k = 1, 2, ..., over ALL z in Q, and lambda on the characters
       of Q trivial on N^2 (compare Akiyama case 2 as quoted in the purity report C4).
  HD   Lifted characters: J_k(psi0 o Norm, chi_q) = J_1(psi0, chi_p)^k for k odd.
  G    q = 37^3 (and 23^3): J(psi, chi) for psi of order 7, and G(psi chi)^14 / q^7.
  PUR  max_k |lambda_k| / sqrt q for the listed orders.

Usage:  .venv/bin/python -B research/paley-194-audit-arith.py
"""

import cmath
import importlib.util
import json
from math import pi, sqrt
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("audit_theta", ROOT / "research" / "paley-194-audit-theta.py")
AT = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(AT)


class Field:
    def __init__(self, p, k):
        self.p, self.k = p, k
        self.q, self.f, self.mul, self.sub = AT.field(p, k)
        q = self.q
        self.squares = set(self.mul(y, y) for y in range(1, q))
        for g in range(2, q):
            exp = [1]
            x = g
            while x != 1 and len(exp) < q:
                exp.append(x)
                x = self.mul(x, g)
            if len(exp) == q - 1:
                break
        self.g = g
        self.exp = exp
        self.log = {x: i for i, x in enumerate(exp)}
        assert len(self.log) == q - 1
        # chi from the squares set must agree with parity of the log
        assert all((self.log[x] % 2 == 0) == (x in self.squares) for x in range(1, q))

    def chi(self, x):
        return 0 if x == 0 else (1 if x in self.squares else -1)

    def one_minus(self, x):
        return self.sub(1, x)

    def jacobi(self, a, b_is_quadratic=True):
        """J(psi, chi) with psi(g^t) = e(a t/(q-1)), chi quadratic. Floating."""
        q = self.q
        t = np.arange(1, q - 1)  # x = g^t, x != 1
        chis = np.array([self.chi(self.one_minus(self.exp[i])) for i in t])
        return complex(np.sum(np.exp(2j * pi * ((a * t) % (q - 1)) / (q - 1)) * chis))

    def sign_vector(self):
        """chi(1 - g^t) for t = 0..q-2 (0 at t = 0)."""
        return np.array([self.chi(self.one_minus(x)) for x in self.exp])


def remark1(r_p, r_k=1):
    r = r_p ** r_k
    F = Field(r_p, 2 * r_k)
    q = F.q
    n = (q - 1) // 2
    sv = F.sign_vector()
    # N = {x : x^(r+1) = 1} = <g^(r-1)>
    N_logs = [(r - 1) * i for i in range(r + 1)]
    in_Q = all(t % 2 == 0 for t in N_logs)
    N2_logs = [2 * (r - 1) * i for i in range((r + 1) // 2)]
    pred = (-1) ** ((r + 1) // 2)
    on_N2 = sorted(set(int(sv[t]) for t in N2_logs if t != 0))
    on_rest = sorted(set(int(sv[t]) for t in N_logs if t % (2 * (r - 1)) != 0))
    # co-clique: chi(y - x) for x != y in N^2 equals chi(1 - y/x) since x in Q, chi(-1) = 1
    pair_signs = sorted(set(int(sv[(b - a) % (q - 1)]) for a in N2_logs for b in N2_logs if a != b))
    # longest run of constant chi(1 - z^k), k = 1.., over all z in Q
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
    # lambda_k = sum_{x in Q} eta_k(x) s(x); characters of Q trivial on N^2 <=> (r+1)/2 | k
    sQ = sv[0:q - 1:2].astype(float)
    lam = np.fft.fft(sQ).real
    step = (r + 1) // 2
    on_ann = sorted(set(round(float(lam[k]) / r, 9) for k in range(step, n, step)))
    plus_sat = int(np.sum(np.abs(lam[1:] - r) < 1e-7))
    minus_sat = int(np.sum(np.abs(lam[1:] + r) < 1e-7))
    return {"check": "R1", "r": r, "q": q, "N_subset_Q": in_Q, "predicted_sign_on_N2": pred,
            "signs_on_N2_minus_1": on_N2, "signs_on_N_minus_N2": on_rest,
            "pair_signs_within_N2": pair_signs, "size_N2": (r + 1) // 2,
            "longest_plus_run": best[1], "longest_minus_run": best[-1],
            "sqrt_q_minus_2": r - 2, "(sqrt_q-1)/2": (r - 1) // 2,
            "lambda_over_r_on_annihilator_of_N2": on_ann,
            "count_lambda_eq_plus_r": plus_sat, "count_lambda_eq_minus_r": minus_sat}


def hd_lift(p, k):
    F = Field(p, k)
    q = F.q
    F1 = Field(p, 1)
    out = []
    worst = 0.0
    m = (q - 1) // (p - 1)
    # the norm of g is a generator g0' of F_p^*; find its log in F1's generator
    norm_g = F.exp[m % (q - 1)]  # g^m lies in F_p: encoded as an integer < p
    assert norm_g < p
    t0 = F1.log[norm_g]
    for a0 in range(1, p - 1):
        if 2 * a0 == p - 1:
            continue  # psi0 quadratic
        # psi0(g1^t) = e(a0 t/(p-1)); (psi0 o N)(g) = psi0(g^m) = e(a0 t0/(p-1)) -> exponent a0*t0*m on Z/(q-1)
        j1 = F1.jacobi(a0)
        jk = F.jacobi((a0 * t0 * m) % (q - 1))
        worst = max(worst, abs(jk - j1 ** k))
        out.append(abs(jk.real) / sqrt(q))
    return {"check": "HD", "q": q, "p": p, "k": k, "lifted_characters_tested": len(out),
            "max_abs_Jk_minus_J1_power_k": worst, "max_abs_lambda_over_sqrt_q_on_lifts": max(out)}


def gauss14(p):
    F = Field(p, 3)
    q = F.q
    assert (q - 1) % 14 == 0
    # trace x + x^p + x^(p^2) via logs
    def frob(x, times):
        if x == 0:
            return 0
        return F.exp[(F.log[x] * p ** times) % (q - 1)]
    def add(x, y):
        return F.sub(x, F.sub(0, y))
    tr = {}
    for x in range(q):
        t = add(add(x, frob(x, 1)), frob(x, 2))
        assert t < p
        tr[x] = t
    res = {"check": "G", "q": q, "p": p}
    a7 = (q - 1) // 7
    J = F.jacobi(a7)
    res["J_psi7_chi"] = [round(J.real, 6), round(J.imag, 6)]
    res["abs_J_squared_minus_q"] = abs(J) ** 2 - q
    res["J_over_p"] = [round(J.real / p, 9), round(J.imag / p / sqrt(7), 9)]  # a + b sqrt(-7)
    a14 = (q - 1) // 14  # psi*chi of order 14: exponent a7 + (q-1)/2 has order 14; any order-14 char works
    e = (a7 + (q - 1) // 2) % (q - 1)
    G = sum(cmath.exp(2j * pi * ((e * t) % (q - 1)) / (q - 1)) * cmath.exp(2j * pi * tr[F.exp[t]] / p)
            for t in range(q - 1))
    ang = (14 * cmath.phase(G)) / (2 * pi)
    res["abs_G_squared_minus_q"] = abs(G) ** 2 - q
    res["G14_over_q7"] = [round((G ** 14 / q ** 7).real, 8), round((G ** 14 / q ** 7).imag, 8)]
    res["J_over_sqrt_q_is_root_of_unity_order_le_200"] = any(
        abs((J / sqrt(q)) ** m - 1) < 1e-8 for m in range(1, 201))
    return res


def purity_float(p, k):
    F = Field(p, k)
    q = F.q
    sv = F.sign_vector()
    lam = np.fft.fft(sv[0:q - 1:2].astype(float)).real
    return {"check": "PUR", "q": q, "p": p, "k": k, "lambda0": round(float(lam[0]), 9),
            "max_abs_lambda_over_sqrt_q": float(np.max(np.abs(lam[1:])) / sqrt(q)),
            "count_above_0.99": int(np.sum(np.abs(lam[1:]) > 0.99 * sqrt(q)))}


def main():
    for r in (5, 7, 11, 13, 17, 19, 23, 29):
        print(json.dumps(remark1(r)), flush=True)
    for r_p, r_k in ((3, 2), (3, 3), (5, 2)):
        print(json.dumps(remark1(r_p, r_k)), flush=True)
    for p, k in ((5, 3), (13, 3), (5, 5), (17, 3)):
        print(json.dumps(hd_lift(p, k)), flush=True)
    for p in (23, 37):
        print(json.dumps(gauss14(p)), flush=True)
    for p, k in ((5, 3), (13, 3), (5, 5), (17, 3), (13, 2), (47, 2)):
        print(json.dumps(purity_float(p, k)), flush=True)


if __name__ == "__main__":
    main()
