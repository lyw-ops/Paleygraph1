#!/usr/bin/env python3
"""R341 line D audit. Summary of the output of paley-341-audit-burgess-subgroups.py.

Reads the scan file (one line per prime) and prints:
  1. per dyadic range [2^j, 2^(j+1)): number of primes with a divisor in the S1
     window, max of the window maximum M/p with (p, m, d), and the number of primes
     whose window maximum is >= 0.95 (the worker's stop threshold), split by d = 1,
     d in 2..9 and d >= 10;
  2. the max over 1000 <= p <= 10000 of the window maximum, and of the maximum over
     sqrt(p)/2 <= m < 2 sqrt(p);
  3. the max of M/p at fixed index d = 2..16 over primes 1000 <= p <= 6000.

Usage: paley-341-audit-burgess-summary.py SCANFILE
"""
import sys
import math


def main():
    rows = []
    for line in open(sys.argv[1]):
        if line.startswith("#"):
            continue
        f = line.split()
        p = int(f[0])
        w = None if f[1] == "-" else (float(f[1]), int(f[2]), int(f[3]))
        w2 = None if f[4] == "-" else float(f[4])
        dvals = [None if x == "-" else float(x) for x in f[6:21]]
        rows.append((p, w, w2, dvals))
    print("1. dyadic ranges: j, primes with window, max window M/p (p,m,d), "
          "#>=0.95 with d=1, d=2..9, d>=10")
    j = 3
    while 2 ** j <= rows[-1][0]:
        sel = [r for r in rows if 2 ** j <= r[0] < 2 ** (j + 1) and r[1]]
        if sel:
            best = max(sel, key=lambda r: r[1][0])
            c1 = sum(1 for r in sel if r[1][0] >= 0.95 and r[1][2] == 1)
            c2 = sum(1 for r in sel if r[1][0] >= 0.95 and 2 <= r[1][2] <= 9)
            c3 = sum(1 for r in sel if r[1][0] >= 0.95 and r[1][2] >= 10)
            print("  [2^%d,2^%d) %4d  %.4f (%d,%d,%d)  %d %d %d" %
                  (j, j + 1, len(sel), best[1][0], best[0], best[1][1], best[1][2], c1, c2, c3))
        j += 1
    sel = [r for r in rows if 1000 <= r[0] <= 10000]
    a = max((r for r in sel if r[1]), key=lambda r: r[1][0])
    b = max((r for r in sel if r[2] is not None), key=lambda r: r[2])
    print("2. 1000<=p<=10000: primes %d, with window %d; max window %.4f at p=%d m=%d d=%d; "
          "max over [sqrt p/2, 2 sqrt p) %.4f at p=%d" %
          (len(sel), sum(1 for r in sel if r[1]), a[1][0], a[0], a[1][1], a[1][2], b[2], b[0]))
    sel = [r for r in rows if 1000 <= r[0] <= 6000]
    out = []
    for i, d in enumerate(range(2, 17)):
        v = [r[3][i] for r in sel if r[3][i] is not None]
        out.append("d=%d:%.3f" % (d, max(v)) if v else "d=%d:-" % d)
    print("3. 1000<=p<=6000, max M/p at index d: " + " ".join(out))


if __name__ == "__main__":
    main()
