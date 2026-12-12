"""R345 audit: coset-pair rectangle averages, the step where Theorem R345 uses R342 Corollary F.

For a subgroup H of G (order h, h | n) and cosets a+H, b+H, the rectangle average of k equals
(1/r) sum_{x in Y} s(x) xi(x), Y = H^perp in Q (order n/h), xi = (a-b)|_Y  (report (21)-(22)).
We list, for every divisor h of n with n/h <= 12 r, the largest |value| over all characters xi of Y,
the largest over real xi (order <= 2), and the Corollary F bound sqrt(1 - 1/(4K^2) + 7K/r) with
K = max(|Y|/r, 1/sqrt 2).  At squares q = r^2 the norm-one circle Y (order r+1) with its quadratic
character gives exactly -chi_r(-1) (proved in the audit, Section 4); this is checked here.
Finite evidence only (binary64).  Reuses the field code of paley-345-audit-rectangles.py.
"""
import math, importlib.util, os
import numpy as np

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("rect", os.path.join(here, "paley-345-audit-rectangles.py"))
rect = importlib.util.module_from_spec(spec); spec.loader.exec_module(rect)


def divisors(x):
    return [d for d in range(1, x + 1) if x % d == 0]


def main():
    for r0, square in [(4001, False), (9973, False), (10009, False), (65537, False),
                       (31, True), (43, True), (101, True), (103, True)]:
        q, n, rr, s, k = rect.kernel(r0, square)
        lab = f"q={r0}^2={q}" if square else f"p={q}"
        print(f"== {lab}: n={n}, r={rr:.3f}, m={int(n // rr)}")
        rows = []
        for h in divisors(n):
            Y = n // h
            if Y > 12 * rr or Y < 2:
                continue
            sY = s[::h]                      # s on Y = {g^{2 i} : h | i}
            vals = np.fft.fft(sY) / rr       # (1/r) sum_{x in Y} s(x) xi(x) over the Y characters xi
            real_idx = [0] + ([Y // 2] if Y % 2 == 0 else [])
            vmax = np.abs(vals).max(); vreal = max(abs(vals[i].real) for i in real_idx)
            K = max(Y / rr, 1 / math.sqrt(2))
            cf = math.sqrt(1 - 1 / (4 * K * K) + 7 * K / rr)
            rows.append((h, Y, Y / rr, vmax, vreal, [round(vals[i].real, 6) for i in real_idx], cf))
        rows.sort(key=lambda z: -z[4])
        for h, Y, K, vmax, vreal, rv, cf in rows[:6]:
            print(f"   h={h:6d} |Y|={Y:6d} |Y|/r={K:6.3f}  max|avg| all chars {vmax:.6f}  real chars {vreal:.6f} {rv}  CorF bound {cf:.4f}")
        if square:
            Y = r0 + 1; h = n // Y
            vals = np.fft.fft(s[::h]) / rr
            print(f"   norm-one circle |Y|=r+1={Y}: real-character value {vals[Y//2].real:.12f}; predicted -chi_r(-1) = {-1 if r0 % 4 == 1 else 1}; H order h={h}, m={int(n // rr)}")


def half_subgroup_rectangles():
    """Random m-subsets A, B of cosets of a subgroup S of order about 2m (the report's Section 5.4
    example, which reaches normalized energy about 1/2): their rectangle averages are governed by the
    coset-pair average (1/r) sum_{Y_S} s xi with |Y_S| = n/|S| about r/2, i.e. by R342 inputs."""
    rng = np.random.default_rng(3451)
    for r0, S in [(4001, 80), (65537, 256)]:
        q, n, rr, s, k = rect.kernel(r0, False)
        m = int(n // rr); h = n // S          # S = multiples of h in Z/n, order S
        R = rect.Rect(k, m)
        Sset = np.arange(0, n, h)
        cos = np.fft.fft(s[::S]) / rr          # Y_S = annihilator of S has order n/S; values over its characters
        best = (0, None)
        for c in range(h):                     # coset classes c + S of a - b
            vals = []
            for _ in range(6):
                A = rng.choice(Sset, m, replace=False)
                B = (rng.choice(Sset, m, replace=False) - c) % n
                vals.append(R.R(A, B))
            v = max(vals, key=abs)
            if abs(v) > abs(best[0]):
                best = (v, c)
        dA = rect.overlaps(rng.choice(Sset, m, replace=False), n)
        print(f"p={q}: m={m}, |S|={S}, |Y_S|={n//S} (|Y_S|/r={n/S/rr:.3f}); random-half rectangles: max |R| {abs(best[0]):.4f} at class {best[1]}; "
              f"max |coset-pair average| {np.abs(cos).max():.4f}; sample E/m^3 {(dA**2).sum()/m**3:.4f}")



if __name__ == "__main__":
    main()
    half_subgroup_rectangles()
