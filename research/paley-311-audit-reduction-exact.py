"""Round 311 audit: exact checks of the genuine square witnesses.

Everything in the 'exact' block is integer or rational arithmetic.  Positions
are the characters of H = squares of F_q, q = r^2, indexed by Z/n; K is the
circulant with Fourier symbol s(h) = chi(1 - g^(2h)); k = K e_0, so that
n k_i = sum_h s(h) zeta_n^(i h).

Reduction of the witness claims to integer statements about the symbol:

 (E1) s(0) = 0, s(h) in {+1,-1} for h != 0, s(-h) = s(h)  =>  K real symmetric,
      K 1 = 0, K^2 = I - J.
 (E2) sum_h s(h) = -1  <=>  k_0 = -1/n  <=>  (Pi_-)_00 = 1/2, (Pi_+)_00 = 1/2 - 1/n.
 (E3) s(h) = +1 for every nonzero multiple h of m = (r+1)/2 (these h are exactly
      the subfield units)  <=>  K 1_C = 1_C - (m/n) 1 for the comb C = dZ/n,
      d = r - 1  <=>  K A = A - j for A = beta 1_C, because beta m / n = 1/sqrt(n).
 (E4) the sum of s over each nontrivial class of h mod m equals -2, which is
      equivalent (finite Fourier inversion on Z/m, with (E3)) to n k_i = r for
      every i in C, i != 0.
 (E5) with P[a] = chi(1 - g^a) on Z/(q-1): P[-a] = (-1)^a P[a], and the cyclic
      autocorrelation of P is q-2 at 0, -2 at even nonzero lags and 0 at odd
      lags.  The first says the two lifts a = i and a = i + n of a site i give
      complex conjugate values Phat(a), so n k_i = Re Phat(i); the second says
      |Phat(a)|^2 = q for every a outside {0, n}.  Hence |n k_i| <= r for i != 0,
      which is B_i >= 0 on the bulk.
 (E6) rational identities: beta^2 = 2(r-1)/(r+1); beta B_0 = beta/sqrt(n) + beta^2/2 = 1;
      (1-1/n)/2 - beta^2/4 = (r-2)/(r^2-1); beta m / n * sqrt(n) = 1.

K B = j - B needs no check beyond K j = 0 and K Pi_- = -Pi_-.

The 'interval' block encloses n k_i with Arb balls and lists the bulk sites at
which the ball of r - n k_i, respectively r + n k_i, contains zero; the 'binary64' block builds K as a
dense matrix and tests the vector identities directly.
"""

import json
import sys
from fractions import Fraction
from pathlib import Path
from runpy import run_path

import numpy as np

FIELD = run_path(str(Path(__file__).resolve().parent / "paley-311-audit-reduction-field.py"))


def exact_block(r):
    q = r * r
    n = (q - 1) // 2
    d = r - 1
    m = (r + 1) // 2
    assert d * m == n
    s, P, (p, e, exp, log) = FIELD["paley_symbol"](q)
    out = dict(r=r, q=q, n=n, d=d, m=m, char=p, degree=e)
    # (E1)
    out["E1_symbol_reflection"] = (
        s[0] == 0
        and all(v in (1, -1) for v in s[1:])
        and all(s[h] == s[(-h) % n] for h in range(n))
    )
    # (E2)
    out["E2_symbol_sum"] = sum(s)
    # subfield units are the x with x^r = x; in exponents: a*(r-1) = 0 mod q-1
    sub = [h for h in range(n) if (2 * h * (r - 1)) % (q - 1) == 0]
    out["E3_subfield_is_multiples_of_m"] = sub == list(range(0, n, m))
    out["E3_symbol_plus_on_subfield"] = all(s[h] == 1 for h in sub if h != 0)
    # (E4)
    class_sums = [sum(s[h] for h in range(c, n, m)) for c in range(m)]
    out["E4_class_sums"] = sorted(set(class_sums[1:])) if m > 1 else []
    out["E4_class_zero_sum"] = class_sums[0]
    # (E5)
    N = q - 1
    out["E5_conjugate_lifts"] = all(P[(-a) % N] == (-1) ** (a % 2) * P[a] for a in range(N))
    arr = np.array(P, dtype=np.int64)
    auto = [int(np.dot(arr, np.roll(arr, -lag))) for lag in range(N)]
    out["E5_autocorrelation"] = (
        auto[0] == q - 2
        and all(auto[lag] == (-2 if lag % 2 == 0 else 0) for lag in range(1, N))
    )
    # (E6)
    beta2 = Fraction((r - 1) ** 2, n)
    out["E6_beta_squared"] = beta2 == Fraction(2 * (r - 1), r + 1)
    out["E6_beta_B0"] = Fraction(r - 1, n) + beta2 / 2 == 1
    out["E6_margin"] = Fraction(n - 1, 2 * n) - beta2 / 4 == Fraction(r - 2, r * r - 1)
    out["E6_margin_value"] = str(Fraction(r - 2, r * r - 1))
    out["E6_A_normalisation"] = Fraction((r - 1) * m, n) ** 2 == Fraction(n * n, n * n) and (r - 1) * m == n
    # (E7) audit remark, not a claim of the candidate: the subgroup of order m
    # (h a multiple of d) is the group of squares of norm-one elements; there
    # chi_q(1-z) = chi_r(N(1-z)) = -chi_r(-1), so the ordinary symbol is +1 on it
    # when r = 3 mod 4 and -1 when r = 1 mod 4.  Its comb has d = r-1 > sqrt(n) points.
    second = sorted(set(s[h] for h in range(d, n, d)))
    out["E7_symbol_on_multiples_of_d"] = second
    out["E7_expected"] = [1] if r % 4 == 3 else [-1]
    out["E7_pass"] = (second == out["E7_expected"]) or m == 1
    out["exact_all_pass"] = (
        out["E1_symbol_reflection"]
        and out["E2_symbol_sum"] == -1
        and out["E3_subfield_is_multiples_of_m"]
        and out["E3_symbol_plus_on_subfield"]
        and out["E4_class_sums"] == ([-2] if m > 1 else [])
        and out["E4_class_zero_sum"] == r - 2
        and out["E5_conjugate_lifts"]
        and out["E5_autocorrelation"]
        and out["E6_beta_squared"] and out["E6_beta_B0"] and out["E6_margin"]
        and out["E6_A_normalisation"]
    )
    return out, s


def interval_block(r, s):
    from flint import arb, ctx

    ctx.prec = 256
    n = len(s)
    d = r - 1
    cosines = [(arb(2 * t) / n).cos_pi() for t in range(n)]
    contact, lower_contact, strict_min = [], [], None
    for i in range(1, n):
        nk = sum((s[h] * cosines[(i * h) % n] for h in range(1, n)), arb(0))
        gap = r - nk  # r - n k_i, expected >= 0
        low = r + nk  # r + n k_i, expected >= 0
        if not (gap > -1e-60 and low > -1e-60):
            raise ArithmeticError("interval check of |n k_i| <= r failed")
        if gap.contains(0):
            contact.append(i)
        else:
            if not gap > 0:
                raise ArithmeticError("undecided sign")
            value = float(gap.mid())
            strict_min = value if strict_min is None else min(strict_min, value)
        if low.contains(0):
            lower_contact.append(i)
    comb = [i for i in range(d, n, d)]
    return dict(
        interval_precision_bits=256,
        sites_with_ball_of_r_minus_nk_containing_zero=contact,
        comb_without_root=comb,
        contact_sites_outside_comb=[i for i in contact if i % d != 0],
        comb_sites_without_contact=[i for i in comb if i not in contact],
        least_certified_positive_gap_r_minus_nk=strict_min,
        sites_with_ball_of_r_plus_nk_containing_zero=lower_contact,
        odd_multiples_of_m=[i for i in range(n // d, n, 2 * (n // d))],
    )


def binary64_block(r, s):
    n = len(s)
    d = r - 1
    m = n // d
    sym = np.array(s, dtype=float)
    idx = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n
    k = np.fft.ifft(sym).real
    K = k[idx]
    j = np.full(n, 1 / np.sqrt(n))
    J = np.outer(j, j)
    beta = (r - 1) / np.sqrt(n)
    e0 = np.zeros(n)
    e0[0] = 1
    Pm = (np.eye(n) - J - K) / 2
    Pp = (np.eye(n) - J + K) / 2
    A = np.zeros(n)
    A[::d] = beta
    B = j + beta * Pm @ e0
    Bformula = r * (1 - n * k / r) / ((r + 1) * np.sqrt(n))
    return dict(
        K_symmetric=float(np.abs(K - K.T).max()),
        K_one=float(np.abs(K @ np.ones(n)).max()),
        K_squared=float(np.abs(K @ K - np.eye(n) + J).max()),
        KA_minus_A_plus_j=float(np.abs(K @ A - A + j).max()),
        KB_minus_j_plus_B=float(np.abs(K @ B - j + B).max()),
        A0_minus_beta=float(A[0] - beta),
        B0_minus_inverse_beta=float(B[0] - 1 / beta),
        B_bulk_formula=float(np.abs(B[1:] - Bformula[1:]).max()),
        min_B=float(B.min()),
        min_A=float(A.min()),
        k0_times_n=float(n * k[0]),
        max_bulk_nk_over_r=float((n * k[1:] / r).max()),
        min_bulk_nk_over_r=float((n * k[1:] / r).min()),
        Pminus_00=float(Pm[0, 0]),
        Pplus_00_plus_1_over_n=float(Pp[0, 0] + 1 / n),
        norm_Pminus_e0_squared=float(np.dot(Pm @ e0, Pm @ e0)),
        norm_Pplus_e0_squared=float(np.dot(Pp @ e0, Pp @ e0)),
        norm_PplusA_squared_minus_r_plus_2=float(np.dot(Pp @ A, Pp @ A) - (r - 2)),
        comb_size=int(m),
    )


if __name__ == "__main__":
    bases = [int(v) for v in sys.argv[1:]] or [3, 5, 7, 9, 11, 13, 25, 27, 29, 31, 49, 81, 103]
    for r in bases:
        exact, s = exact_block(r)
        row = dict(exact=exact)
        if r <= 31:
            row["interval"] = interval_block(r, s)
            row["binary64"] = binary64_block(r, s)
        print(json.dumps(row), flush=True)
