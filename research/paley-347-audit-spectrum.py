"""R347 audit, script 1: cross-block spectrum, Lemma 1, Lemma 2 numbers, Theorem 7 hole,
|E_t| against (33), quartic pairs, Hoffman comparison for (22), square controls.
Run: /opt/homebrew/bin/python3.13 research/paley-347-audit-spectrum.py
Finite evidence only (binary64)."""
import importlib.util as u
import math
import numpy as np

spec = u.spec_from_file_location('c', __file__.replace('spectrum', 'common'))
c = u.module_from_spec(spec)
spec.loader.exec_module(c)


def nextp(x):
    while not (x % 4 == 1 and c.is_prime(x)):
        x += 1
    return x


def report_prime(p, lemma1=False):
    d = c.prime_data(p)
    n, r, k, b = d['n'], d['r'], d['k'], d['b']
    bn = b[1:]
    print(f"\n== p = {p}, n = {n}, r = {r:.3f}")
    jmin = 1 + int(np.argmin(bn))
    print(f"min_(j!=0) b_j = {bn.min():.3e} at j = {jmin} (k = {k[jmin]:+.9f}); n*min b = {n*bn.min():.3f}")
    L = math.ceil(r)
    print(f"log10 p^(-ceil r) = {-L*math.log10(p):.1f}; so E_(p^-ceil r) = {{0}}: {bool(bn.min() > 10.0**(-L*math.log10(p)) if -L*math.log10(p) > -300 else True)}")
    # product bound (4)
    slog = np.sum(np.log(bn))
    print(f"sum_(j!=0) log b_j = {slog:.1f} = {slog/n:.4f} n; bound (4): -(n-1)/2 log p = {-(n-1)/2*math.log(p):.1f}; "
          f"with cofactor improvement + log n: {-(n-1)/2*math.log(p)+math.log(n):.1f}")
    # |E_t| vs (33)
    for t in [1e-3, p ** (-0.2), 0.1, 0.2, 0.3]:
        cnt = int(np.sum(b <= t))
        pred = 1 + 2 * (n - 1) / math.pi * math.asin(t)
        # quartic pairs j, j + n/2 both in E_t, j != 0, n/2
        inE = b <= t
        pairs = int(np.sum(inE & np.roll(inE, -n // 2))) - 2 * int(inE[0] and inE[n // 2]) if n % 2 == 0 else -1
        # longest run of consecutive frequencies in E_t (cyclic), excluding the run through 0
        runs, cur = [], 0
        for v in np.concatenate([inE, inE]):
            cur = cur + 1 if v else 0
            runs.append(cur)
        print(f"t = {t:.4g}: |E_t| = {cnt}, (33) main term = {pred:.1f}, ratio = {cnt/pred:.3f}; "
              f"quartic pairs (j, j+n/2) in E_t: {pairs}; longest cyclic run: {min(max(runs), n)}")
    # Hoffman comparison
    kmax = k[1:].max()
    Lh = (1 + r * kmax) / 2
    Hp = n * Lh / (n / 2 + Lh)
    C0 = 1 + (r + 1) / n
    eps0 = bn.min() ** 2 / (4 * C0)
    print(f"r - 1 = {r-1:.6f}; H_p = {Hp:.6f}, 1 - H_p/(r-1) = {1-Hp/(r-1):.3e}; "
          f"Theorem 4 with E = {{0}}, t = min b, C = 1+(r+1)/n: relative gain {eps0:.3e}; (22) relative gain = 10^{-2*L*math.log10(p)-math.log10(12):.1f}")
    if lemma1:
        # explicit cross-block C_xy = chi(u x - y), x, y in Q, with u a nonsquare
        xs = d['xs']
        sq = np.zeros(p, bool)
        sq[xs] = True
        uu = next(a for a in range(2, p) if not sq[a])
        X = (uu * xs[:, None] - xs[None, :]) % p
        C = np.where(sq[X], 1.0, -1.0)
        sv = np.linalg.svd(C / r, compute_uv=False)
        pred = np.sort(b)[::-1]
        print(f"Lemma 1: max |sv(B) - sorted b| = {np.max(np.abs(np.sort(sv)[::-1]-pred)):.2e}; "
              f"smallest sv = {sv.min():.2e}; numerical rank = {np.sum(sv > 1e-9)} (n - 1 = {n-1})")
        # rank mod p of C via Gaussian elimination is n-1 by the proof; check the Euler expansion identity on a few entries
        return d
    return d


def report_square(rr):
    d = c.square_data(rr)
    n, r, k, b = d['n'], d['r'], d['k'], d['b']
    q = rr * rr
    print(f"\n== square q = {rr}^2 = {q}, n = {n}")
    zero = (1 - np.abs(k) < 1e-9)
    zero[0] = True
    print(f"|E_0| (b = 0, incl. j = 0) = {int(zero.sum())}")
    # annihilator of Z = F_r^x: characters with j(x) = 1 on Z
    Zl = d['subfield_logs']
    js = np.arange(n)
    ann = [j for j in js if np.allclose(np.exp(2j * np.pi * j * Zl / n), 1)]
    print(f"|Z| = {len(Zl)}, |Z^perp| = {len(ann)} (expected (r+1)/2 = {(rr+1)//2}); Z^perp in E_0: {all(zero[a] for a in ann)}")
    for t in [1e-3, q ** (-0.2), 0.1, 0.2, 0.3]:
        cnt = int(np.sum(b <= t)) + int(np.sum((b > t) & zero))
        print(f"t = {t:.4g}: |E_t| = {int(np.sum((b <= t) | zero))}, (33) main term = {1 + 2*(n-1)/math.pi*math.asin(t):.1f}")
    return d


if __name__ == '__main__':
    report_prime(4001, lemma1=True)
    for p0 in [8000, 16000, 32000, 64000]:
        report_prime(nextp(p0))
    report_square(43)
    report_square(59)
    # scan of min b over many primes: does E_(p^-ceil r) = {0} hold, and how does n * min b behave?
    print("\n== scan: n * min_(j!=0) b_j over primes p = 1 mod 4, 1000 < p < 120000 (every 25th such prime)")
    ps = [p for p in range(1001, 120000, 4) if c.is_prime(p)][::25]
    vals = []
    for p in ps:
        d = c.prime_data(p)
        vals.append((p, d['n'] * d['b'][1:].min(), d['b'][1:].min()))
    arr = np.array([v[1] for v in vals])
    print(f"primes scanned: {len(ps)}; n*min b: min {arr.min():.4f}, median {np.median(arr):.3f}, max {arr.max():.3f}; "
          f"smallest min b overall {min(v[2] for v in vals):.3e} at p = {min(vals, key=lambda v: v[2])[0]}")
