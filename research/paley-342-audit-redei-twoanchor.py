#!/usr/bin/env python3
"""R342 line B2 audit: the diagnostic proposed for the open lemma (6).

  Q(A) = sum_{a != b in A} P_ab(A)^2,  P_ab(A) = sum_{x in A} chi((x-a)(x-b)),
  claimed (open) Q(A) <= 0.99 p^2 for A in D, sqrt p <= |A| <= 2 sqrt p.

Usage
  diag P SEED SIZES ITERS RESTARTS
      SIZES is a comma list of sizes or 'all' for 64..126 when P = 4001.
  For each size: random subsets of D, structured subsets (intervals, subgroup
  cosets and geometric progressions intersected with D, greedy near-cliques of
  both signs inside D), and hill climbing that maximizes Q over v-subsets of D.
  Q is computed exactly in integers: P_ab = (S_A^2)_{ab}, S_A = [chi(x-y)].
  Also checks the square-field control: at q = r^2, A = subfield minus {0,1}
  plus points of D.
"""
import sys
import json
import random
import importlib.util
import os
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("srch", os.path.join(here, "paley-342-audit-redei-search.py"))
srch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(srch)
Field = srch.Field


def Qval(F, A):
    A = np.asarray(A)
    S = F.chi_diff(A, A)
    S2 = S @ S
    v = len(A)
    diag = np.diag(S2)
    assert np.all(diag == v - 1)
    return int(np.sum(S2 * S2) - np.sum(diag * diag))


def climb(F, pool, v, iters, rng, start=None):
    pool = list(pool)
    if start is None:
        A = rng.sample(pool, v)
    else:
        A = list(start)[:v]
        rest = [x for x in pool if x not in set(A)]
        A += rng.sample(rest, v - len(A))
    best = Qval(F, A)
    inA = set(A)
    r = F.q ** 0.5
    for it in range(iters):
        # eigenvector guidance: Q is about tr S^4, dominated by the top modes
        S = F.chi_diff(np.array(A), np.array(A)).astype(float)
        ev, W = np.linalg.eigh(S)
        k = int(np.argmax(np.abs(ev)))
        w = W[:, k]
        out = [x for x in pool if x not in inA]
        cands = rng.sample(out, min(len(out), 300))
        C = F.chi_diff(np.array(cands), np.array(A)).astype(float)
        gain = (C @ w) ** 2
        order = list(np.argsort(-gain)[:8])
        i_guided = int(np.argmin(np.abs(w)))
        moved = False
        for j in order:
            for i in (i_guided, rng.randrange(v)):
                B = list(A)
                B[i] = cands[j]
                qb = Qval(F, B)
                if qb > best:
                    inA.discard(A[i]); inA.add(cands[j])
                    A, best, moved = B, qb, True
                    break
            if moved:
                break
    return best, A


def main():
    p = int(sys.argv[2])
    seed = int(sys.argv[3])
    sizes = sys.argv[4]
    iters = int(sys.argv[5])
    restarts = int(sys.argv[6])
    rng = random.Random(seed)
    F = Field(p)
    D = [int(x) for x in F.D()]
    r = p ** 0.5
    if sizes == "all":
        sizes = list(range(int(np.ceil(r)), int(2 * r) + 1))
    else:
        sizes = [int(s) for s in sizes.split(",")]
    bound = 0.99 * p * p
    print(json.dumps({"p": p, "bound_0.99p2": bound, "|D|": len(D), "sizes": [sizes[0], sizes[-1]]}))
    overall = (0, None, None)
    for v in sizes:
        res = {"v": v}
        vals = []
        for i in range(restarts):
            vals.append(("random", Qval(F, rng.sample(D, v))))
        if F.e == 1:
            for fam, A in srch.subgroup_families(F, 3 * v).items():
                Ad = [x for x in A if x in set(D)][:v]
                if len(Ad) == v:
                    vals.append((fam + "_capD", Qval(F, Ad)))
            iv = [x for x in range(p) if x in set(D)][:v]
            vals.append(("first_points_of_D", Qval(F, iv)))
        else:
            sub = [F.elem(a) for a in range(F.r0)]
            Asub = [x for x in sub if x not in (0, F.elem(1))]
            extra = [x for x in D if x not in set(Asub)]
            if v >= len(Asub):
                vals.append(("subfield_minus01_plus_D", Qval(F, Asub + rng.sample(extra, v - len(Asub)))))
        for sign in (1, -1):
            C = srch.greedy_clique(F, D, rng, sign)
            Cl = C[:v]
            rest = [x for x in D if x not in set(Cl)]
            vals.append((f"greedy_clique_sign{sign}_padded", Qval(F, Cl + rng.sample(rest, v - len(Cl)))))
        if iters > 0:
            for i in range(restarts):
                b, A = climb(F, D, v, iters, rng)
                vals.append(("climb", b))
                C = srch.greedy_clique(F, D, rng, 1)
                b, A = climb(F, D, v, iters, rng, start=C)
                vals.append(("climb_from_clique", b))
        fam, best = max(vals, key=lambda x: x[1])
        res.update({"max_Q": best, "family": fam, "ratio_to_0.99p2": best / bound,
                    "tr4_bound": (best + v * (v - 1) ** 2) / p ** 2,
                    "random_mean": float(np.mean([x[1] for x in vals if x[0] == "random"])),
                    "v3_over_p2": v ** 3 / p ** 2})
        print(json.dumps(res))
        if best / bound > overall[0]:
            overall = (best / bound, v, fam)
    print(json.dumps({"summary": True, "p": p, "max_ratio": overall[0], "at_v": overall[1], "family": overall[2]}))


if __name__ == "__main__":
    if sys.argv[1] == "diag":
        main()
