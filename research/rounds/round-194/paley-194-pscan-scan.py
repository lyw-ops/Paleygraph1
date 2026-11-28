"""Round 194 prime-fluctuation scan: floating theta_+ for Paley and random circulant signs.

Modes:
  validate  re-solve the 27 saved primes and compare with data/theta-*.csv
  scan      run the pre-registered scan (resumable; rows appended as they finish)
  matched   POST HOC supplementary degree-matched random model (p in [101, 5000])

Definitions are fixed in research/native-claude-prime-fluctuation-scan-194.md, section 1.
"""

import argparse
import csv
import os
import sys
import time
from math import isqrt, log, pi, sqrt
from multiprocessing import Pool

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import theta  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
PALEY_CSV = os.path.join(ROOT, "research", "paley-194-pscan-paley.csv")
RANDOM_CSV = os.path.join(ROOT, "research", "paley-194-pscan-random.csv")
METHOD = "highs-ipm"
LARGE_COUNT = 120
LARGE_MINUS = 20
DEEP = {1009: 40, 2017: 40, 4001: 40, 10009: 20}

PALEY_FIELDS = ["p", "n", "p_mod8", "sqrt_n", "theta_plus", "theta_minus", "delta", "ell",
                "product_error", "support_plus", "seconds", "method", "range"]
RANDOM_FIELDS = ["p_ref", "n", "draw", "half_bit", "support_plus", "theta_plus", "delta", "ell",
                 "seconds", "method"]


def is_prime(m):
    return m >= 2 and all(m % d for d in range(2, isqrt(m) + 1))


def primes_1mod4(lo, hi):
    return [p for p in range(lo, hi + 1) if p % 4 == 1 and is_prime(p)]


def lp_theta(sign, edge_sign, method=METHOD):
    """Same LP as theta.optimize (value only), with a selectable HiGHS method."""
    n = len(sign)
    frequencies = np.arange(1, n // 2 + 1)
    support = frequencies[sign[frequencies] == edge_sign]
    if len(support) == 0:
        return 1.0, 0
    phases = np.multiply.outer(frequencies, support) % n
    cosine = np.cos((2 * pi / n) * phases)
    result = linprog(-np.ones(len(support)), A_ub=-cosine, b_ub=np.ones(len(frequencies)),
                     bounds=(None, None), method=method)
    if not result.success:
        raise RuntimeError(f"n={n}: {result.message}")
    # theta = F(row)(0) = 1 + sum of pair masses.
    return 1.0 + float(np.sum(result.x)), len(support)


def random_sign(n, p_ref, draw):
    rng = np.random.default_rng([194, p_ref, draw])
    eps = np.zeros(n, dtype=np.int8)
    half = n // 2
    bits = rng.integers(0, 2, size=half - 1) * 2 - 1  # j = 1 .. n/2-1
    eps[1:half] = bits
    eps[n - half + 1:][::-1] = bits  # eps[n-j] = eps[j]
    eps[half] = rng.integers(0, 2) * 2 - 1  # independent fair bit at the self-inverse element
    assert all(eps[j] == eps[n - j] for j in range(1, n))
    return eps


def matched_sign(p, draw):
    """POST HOC (added after seeing the p <= 5000 results): the Paley number of +1 pairs among
    j = 1..n/2-1 and the Paley value chi(2) at j = n/2, with the +1 pairs placed uniformly."""
    s = theta.paley_sign(p)
    n = len(s)
    half = n // 2
    count = int(np.sum(s[1:half] == 1))
    rng = np.random.default_rng([194, p, 1000 + draw])
    bits = -np.ones(half - 1, dtype=np.int8)
    bits[rng.choice(half - 1, size=count, replace=False)] = 1
    eps = np.zeros(n, dtype=np.int8)
    eps[1:half] = bits
    eps[n - half + 1:][::-1] = bits
    eps[half] = s[half]
    return eps


MATCHED_CSV = os.path.join(ROOT, "research", "paley-194-pscan-random-matched.csv")
MATCHED_DEEP = {2017: 40, 4001: 40}


def job_matched(args):
    p, draw = args
    t = time.time()
    eps = matched_sign(p, draw)
    n = len(eps)
    plus, support = lp_theta(eps, 1)
    r = sqrt(n)
    return {"p_ref": p, "n": n, "draw": draw, "half_bit": int(eps[n // 2]), "support_plus": support,
            "theta_plus": repr(plus), "delta": repr(plus - r), "ell": repr(log(plus / r)),
            "seconds": round(time.time() - t, 2), "method": METHOD}


def scan_matched(workers):
    done = set()
    if os.path.exists(MATCHED_CSV):
        with open(MATCHED_CSV) as fh:
            done = {(int(r["p_ref"]), int(r["draw"])) for r in csv.DictReader(fh)}
    jobs = [(p, 0) for p in primes_1mod4(101, 5000)]
    for p, count in MATCHED_DEEP.items():
        jobs += [(p, i) for i in range(1, count)]
    jobs = [j for j in jobs if j not in done]
    new = not os.path.exists(MATCHED_CSV)
    with open(MATCHED_CSV, "a", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=RANDOM_FIELDS, lineterminator="\n")
        if new:
            w.writeheader()
        with Pool(workers) as pool:
            for row in pool.imap(job_matched, jobs, chunksize=1):
                w.writerow(row)
                fh.flush()


def large_sample():
    pool = primes_1mod4(5001, 20000)
    order = np.random.default_rng(194).permutation(len(pool))
    return [pool[i] for i in order[:LARGE_COUNT]]


def job_paley(args):
    p, want_minus, rng_label = args
    t = time.time()
    sign = theta.paley_sign(p)
    n = len(sign)
    plus, support = lp_theta(sign, 1)
    minus = lp_theta(sign, -1)[0] if want_minus else None
    r = sqrt(n)
    return ("paley", {
        "p": p, "n": n, "p_mod8": p % 8, "sqrt_n": r, "theta_plus": repr(plus),
        "theta_minus": "" if minus is None else repr(minus),
        "delta": repr(plus - r), "ell": repr(log(plus / r)),
        "product_error": "" if minus is None else repr(plus * minus - n),
        "support_plus": support, "seconds": round(time.time() - t, 2), "method": METHOD,
        "range": rng_label})


def job_random(args):
    p_ref, draw = args
    t = time.time()
    n = (p_ref - 1) // 2
    eps = random_sign(n, p_ref, draw)
    plus, support = lp_theta(eps, 1)
    r = sqrt(n)
    return ("random", {
        "p_ref": p_ref, "n": n, "draw": draw, "half_bit": int(eps[n // 2]),
        "support_plus": support, "theta_plus": repr(plus), "delta": repr(plus - r),
        "ell": repr(log(plus / r)), "seconds": round(time.time() - t, 2), "method": METHOD})


def run(job):
    kind, args = job
    return job_paley(args) if kind == "paley" else job_random(args)


def done_keys():
    keys = set()
    if os.path.exists(PALEY_CSV):
        with open(PALEY_CSV) as fh:
            keys |= {("paley", int(r["p"])) for r in csv.DictReader(fh)}
    if os.path.exists(RANDOM_CSV):
        with open(RANDOM_CSV) as fh:
            keys |= {("random", int(r["p_ref"]), int(r["draw"])) for r in csv.DictReader(fh)}
    return keys


def build_jobs():
    jobs = []
    small = primes_1mod4(5, 5000)
    for p in small:
        jobs.append(("paley", (p, True, "le5000")))
        jobs.append(("random", (p, 0)))
    for p_ref, count in DEEP.items():
        if p_ref <= 5000:
            jobs += [("random", (p_ref, i)) for i in range(1, count)]
    for k, p in enumerate(large_sample()):
        jobs.append(("paley", (p, k < LARGE_MINUS, "gt5000")))
        jobs.append(("random", (p, 0)))
    for p_ref, count in DEEP.items():
        if p_ref > 5000:
            jobs.append(("random", (p_ref, 0)))
            jobs += [("random", (p_ref, i)) for i in range(1, count)]
    return jobs


def scan(workers):
    keys = done_keys()
    jobs = []
    seen = set()
    for kind, args in build_jobs():
        key = ("paley", args[0]) if kind == "paley" else ("random", args[0], args[1])
        if key in keys or key in seen:
            continue
        seen.add(key)
        jobs.append((kind, args))
    print(f"{len(jobs)} jobs to run", file=sys.stderr, flush=True)
    files = {}
    for kind, path, fields in (("paley", PALEY_CSV, PALEY_FIELDS), ("random", RANDOM_CSV, RANDOM_FIELDS)):
        new = not os.path.exists(path)
        fh = open(path, "a", newline="")
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        if new:
            w.writeheader()
        files[kind] = (fh, w)
    with Pool(workers) as pool:
        for kind, row in pool.imap(run, jobs, chunksize=1):
            fh, w = files[kind]
            w.writerow(row)
            fh.flush()
            print(kind, row.get("p", row.get("p_ref")), row.get("draw", ""), row["seconds"],
                  file=sys.stderr, flush=True)


def validate():
    saved = {}
    for name in ("theta-certified.csv", "theta-large.csv"):
        with open(os.path.join(ROOT, "data", name)) as fh:
            for r in csv.DictReader(fh):
                saved[int(r["p"])] = (float(r["theta_complement"]), float(r["theta_local"]))
    worst = 0.0
    for p in sorted(saved):
        sign = theta.paley_sign(p)
        plus, minus = lp_theta(sign, 1)[0], lp_theta(sign, -1)[0]
        err = max(abs(plus - saved[p][0]), abs(minus - saved[p][1]))
        worst = max(worst, err)
        print(f"{p},{len(sign)},{plus!r},{saved[p][0]!r},{minus!r},{saved[p][1]!r},{err:.3e}", flush=True)
    print(f"# {len(saved)} primes, max abs difference {worst:.3e}", flush=True)
    if worst > 1e-6:
        raise SystemExit("validation failed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["validate", "scan", "matched"])
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    {"validate": validate, "scan": lambda: scan(a.workers), "matched": lambda: scan_matched(a.workers)}[a.mode]()


if __name__ == "__main__":
    main()
