"""R341 audit, line A: exhaustive test of inequality (W) of Theorem W
(research/claude-weighted-stepanov-341.md, section 4.1, Paley case X = Y = A).

(W): sum_{b in A} r_b max(0, kappa - rho - 1 + r_b) <= (rho + 1)(d - rho),
     r_b = max(0, rho + 1 - delta_b), kappa = n - 1 - rho, 0 <= rho, kappa <= d.

Every set with a good pair is affinely equivalent (x -> (x - a)/(b - a) with
b - a a nonzero square, which preserves chi) to a set containing {0, 1}; sets
with no good pair have all pairs bad and are checked separately by brute
force over their sizes (n <= the independence number, tiny). So for
p = 5, 13, 17, 29 the script enumerates every subset containing {0, 1}
(2^(p-2) sets) and every admissible rho, with numpy integer arithmetic.
It also tests Corollary R in squared integer form,
  n^2 (1 - 2 gamma) <= d + 2 n, gamma = sqrt(eps (1 - eps)), eps = E/n^2,
for sets with n <= d + 1 and eps <= 1/2, exactly: with L = n^2 - d - 2n the
claim is L <= 2 n^2 gamma, i.e. L <= 0 or L^2 <= 4 E (n^2 - E).
And Corollary M: delta_b <= 1 for all b implies n <= the largest n allowed
by the family n rho (n - 2 - rho) <= (rho + 1)(d - rho).
Reports violations (must be 0), the minimal slack and a witness.
Usage: paley-341-audit-stepanov-exhaustive.py [p ...]   (default 5 13 17 29)
"""
import json
import sys

import numpy as np


def run(p, chunk_bits=18):
    d = (p - 1) // 2
    Q = {(x * x) % p for x in range(1, p)}
    bad = []
    for b in range(p):
        m = 0
        for a in range(p):
            if a != b and ((b - a) % p) not in Q:
                m |= 1 << a
        bad.append(np.uint64(m))
    free = p - 2
    cb = min(chunk_bits, free)
    low = np.arange(1 << cb, dtype=np.uint64)
    viol = 0
    viol_R = 0
    viol_M = 0
    instances = 0
    min_slack = None
    witness = None
    best_m1 = 0
    tight_count = 0
    # Corollary M threshold: largest n with some admissible rho satisfying the family
    def m_allowed(n):
        if n <= 2:
            return True
        ok_all = True
        for rho in range(1, n - 1):
            if n - 1 - rho <= d and rho <= d:
                if n * rho * (n - 2 - rho) > (rho + 1) * (d - rho):
                    ok_all = False
        return ok_all
    m_max = max(n for n in range(1, p + 1) if m_allowed(n))
    for hi in range(1 << (free - cb)):
        M = (((low | (np.uint64(hi) << np.uint64(cb))) << np.uint64(2)) | np.uint64(3))
        n = np.bitwise_count(M).astype(np.int64)
        inA = np.empty((p, M.size), dtype=np.int64)
        delta = np.empty((p, M.size), dtype=np.int64)
        for b in range(p):
            inA[b] = ((M >> np.uint64(b)) & np.uint64(1)).astype(np.int64)
            delta[b] = np.bitwise_count(M & bad[b]).astype(np.int64)
        delta_in = np.where(inA == 1, delta, 0)
        E = delta_in.sum(axis=0)
        for rho in range(0, p):
            valid = (rho <= n - 1) & (n - 1 - rho <= d) & (rho <= d)
            if not valid.any():
                continue
            kappa = n - 1 - rho
            r = np.maximum(0, rho + 1 - delta) * inA
            term = r * np.maximum(0, (kappa - rho - 1)[None, :] + r)
            lhs = term.sum(axis=0)
            rhs = (rho + 1) * (d - rho)
            slack = np.where(valid, rhs - lhs, 10 ** 9)
            instances += int(valid.sum())
            v = int((slack < 0).sum())
            viol += v
            tight_count += int((slack == 0).sum())
            i = int(np.argmin(slack))
            if min_slack is None or int(slack[i]) < min_slack:
                min_slack = int(slack[i])
                A = [b for b in range(p) if (int(M[i]) >> b) & 1]
                witness = {"A": A, "rho": rho}
        # Corollary R (squared exact form)
        validR = (n <= d + 1) & (2 * E <= n * n)
        L = n * n - d - 2 * n
        okR = (L <= 0) | (L * L <= 4 * E * (n * n - E))
        viol_R += int((validR & ~okR).sum())
        # Corollary M
        m1 = (delta_in <= 1).all(axis=0)
        if m1.any():
            best_m1 = max(best_m1, int(n[m1].max()))
            viol_M += int((m1 & (n > m_max)).sum())
    # sets without a good pair: all pairs bad; n <= small; check (W) by brute force
    import itertools
    nonres = [x for x in range(1, p) if x not in Q]
    indep_viol = 0
    for size in range(1, 6):
        for S in itertools.combinations(range(p), size):
            if 0 not in S:
                continue
            if all(((a - b) % p) in nonres for a in S for b in S if a != b):
                n0 = size
                for rho in range(0, n0):
                    kappa = n0 - 1 - rho
                    if kappa > d or rho > d:
                        continue
                    r = max(0, rho + 1 - (n0 - 1))
                    lhs = n0 * r * max(0, kappa - rho - 1 + r)
                    if lhs > (rho + 1) * (d - rho):
                        indep_viol += 1
    return {"p": p, "sets_enumerated": 1 << free, "instances_W": instances,
            "violations_W": viol, "min_slack_W": min_slack, "witness_min_slack": witness,
            "equality_instances_W": tight_count,
            "violations_corollary_R": viol_R, "violations_corollary_M": viol_M,
            "corollary_M_bound": m_max, "max_n_bad_degree_le_1": best_m1,
            "independent_sets_violations": indep_viol}


def main():
    ps = [int(a) for a in sys.argv[1:]] or [5, 13, 17, 29]
    ok = True
    for p in ps:
        r = run(p)
        ok = ok and r["violations_W"] == 0 and r["violations_corollary_R"] == 0 \
            and r["violations_corollary_M"] == 0 and r["independent_sets_violations"] == 0
        print(json.dumps(r, sort_keys=True), flush=True)
    print(json.dumps({"kind": "summary", "all_ok": ok}))


if __name__ == "__main__":
    main()
