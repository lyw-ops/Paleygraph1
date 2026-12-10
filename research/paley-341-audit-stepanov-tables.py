"""R341 audit, line A: replay of the numerical tables and constants of
research/claude-weighted-stepanov-341.md (sections 4.6, 4.7), integer
arithmetic where the claim is an integer.

  - Corollary M family bound (largest n with n rho (n-2-rho) <= (rho+1)(d-rho)
    for every admissible rho >= 1) against M(p) of R327 section 6 (copied
    from research/claude-matching-near-clique-327.md, as audited there);
  - the closed form sqrt(d) + d^(1/4) + 2 against the family bound for every
    p = 1 mod 4 prime with 13 <= p <= 20000 (it must be >= the family bound);
  - the section 4.6 table (Hanson-Petridis, Corollary M, second moment);
  - the Corollary RNC constants 1/sqrt(2 theta_0) in the section 4.7 table,
    and the threshold (2 - sqrt 3)/4.
"""
import json
import math


def is_prime(m):
    if m < 2:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return False
        i += 1
    return True


def corM(d):
    def allowed(n):
        for rho in range(1, n - 1):
            if n - 1 - rho <= d and n * rho * (n - 2 - rho) > (rho + 1) * (d - rho):
                return False
        return True
    n = 3
    while allowed(n + 1):
        n += 1
    return n


def hp(d):
    n = 1
    while (n + 1) * n <= d:
        n += 1
    return n


def second_moment(p):
    # n <= sqrt(p) + 3, largest integer
    n = math.isqrt(p) + 3
    while (n - 3) * (n - 3) > p:
        n -= 1
    return n


def main():
    Mp = {5: 3, 13: 4, 17: 5, 29: 5, 37: 7, 41: 6, 53: 7, 61: 7, 73: 8, 89: 9, 97: 8, 101: 10,
          109: 8, 113: 9, 137: 9, 149: 10, 157: 9, 173: 9, 181: 10, 193: 11, 197: 10,
          229: 11, 233: 11, 241: 11}
    rows = []
    for p, M in sorted(Mp.items()):
        rows.append((p, M, corM((p - 1) // 2)))
    print(json.dumps({"kind": "corM_vs_Mp", "rows": rows,
                      "never_below": all(b >= m for _, m, b in rows),
                      "equal_at": [p for p, m, b in rows if m == b]}))
    bad = []
    for p in range(13, 20001):
        if p % 4 == 1 and is_prime(p):
            d = (p - 1) // 2
            if corM(d) > math.sqrt(d) + d ** 0.25 + 2:
                bad.append(p)
    print(json.dumps({"kind": "closed_form_ge_family", "primes_failing": bad}))
    table = []
    for p in (101, 1009, 10009, 100049, 1000033):
        assert is_prime(p) and p % 4 == 1
        d = (p - 1) // 2
        table.append({"p": p, "hp": hp(d), "corM": corM(d), "second_moment": second_moment(p)})
    print(json.dumps({"kind": "table_4_6", "rows": table}))
    consts = {}
    for e in (0.001, 0.01, 0.02, 0.04, 0.05, 0.06):
        th = 1 - 2 * math.sqrt(e * (1 - e))
        consts[str(e)] = [round(1 / math.sqrt(2 * th), 4), round(1 / (1 - 2 * e), 4)]
    print(json.dumps({"kind": "table_4_7", "eps0: [this, second moment]": consts,
                      "threshold": (2 - math.sqrt(3)) / 4}))


if __name__ == "__main__":
    main()
