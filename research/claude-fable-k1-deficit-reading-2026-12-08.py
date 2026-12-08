"""First reading of test K1 from saved cold orbits.

Reads research/paley-219-mass-trajectory-steps.csv (R219, binary64) and prints,
for each saved run, the cumulative mass deficit, dyadic block sums of the
per-step deficit 1 - g_t^2, and on prime squares the ratio of the per-step
deficit to t / r.  Finite evidence only.

Run from the repository root:
    python3 -B research/claude-fable-k1-deficit-reading-2026-12-08.py
"""

import collections
import csv
import pathlib

SOURCE = pathlib.Path(__file__).with_name("paley-219-mass-trajectory-steps.csv")


def load():
    runs = collections.defaultdict(dict)
    with SOURCE.open() as handle:
        for row in csv.DictReader(handle):
            key = (row["kind"], int(row["order"]), int(row["side"]))
            runs[key][int(row["t"])] = float(row["deficit"])
    return runs


def blocks(deficit):
    last = max(deficit)
    out = []
    lo = 8
    while lo <= last:
        hi = min(2 * lo, last + 1)
        seg = [deficit[t] for t in range(lo, hi)]
        out.append((lo, hi, sum(seg), sum(abs(x) for x in seg)))
        lo *= 2
    return out


def main():
    runs = load()
    print("cumulative deficit sum_{t<=tmax} (1 - g_t^2)")
    for key in sorted(runs):
        deficit = runs[key]
        print(f"  {key[0]:6s} {key[1]:9d} side {key[2]:2d} tmax {max(deficit):5d} "
              f"total {sum(deficit.values()):10.5f}")
    print()
    print("per-step deficit at fixed t, primes")
    times = [4, 8, 16, 32, 64, 128]
    for key in sorted(runs):
        if key[0] != "prime":
            continue
        deficit = runs[key]
        cells = " ".join(f"{deficit[t]:10.3e}" if t in deficit else " " * 10 for t in times)
        print(f"  {key[1]:9d} {cells}")
    print()
    print("dyadic block sums [lo, hi): signed sum, absolute sum")
    for key in sorted(runs):
        if key[0] != "prime" or key[1] < 10_000_000:
            continue
        print(f"  prime {key[1]}")
        for lo, hi, signed, absolute in blocks(runs[key]):
            print(f"    {lo:5d} {hi:5d} {signed:11.3e} {absolute:11.3e}")
    print()
    print("prime squares: deficit_t * r / t (the subfield forcing predicts about (sqrt 2 - 1)^2 = 0.1716)")
    for key in sorted(runs):
        if key[0] != "square" or key[2] != 1:
            continue
        deficit = runs[key]
        r = key[1]
        cells = " ".join(f"t={t}: {deficit[t] * r / t:6.4f}" for t in (128, 512, 2048) if t in deficit)
        print(f"  r = {r:5d}  {cells}")


if __name__ == "__main__":
    main()
