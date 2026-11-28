"""Round 200 audit, second path: theta_+ < H_p certified without any multiplicity argument.

For each order the two circulant LPs (plus rows on {1} u D_+, minus rows on {1} u D_-) are
solved in floating point (scipy/HiGHS).  The float optimisers are then turned into exactly
feasible rows and checked in ball arithmetic (python-flint, Arb):

  * the row values are the doubles returned by the solver, read as exact dyadic rationals;
  * every Fourier coefficient 1 + sum_k v_k cos(2 pi j k / n) is enclosed in a ball;
  * delta >= 0 is chosen so that all enclosures are certainly >= -delta, and the row
    delta_1 + v/(1+delta) is then exactly feasible;
  * weak duality (sum_x f phi = 1 = (1/n) sum_j fhat phihat >= fhat(0) phihat(0)/n) gives
    theta_+ <= n / (minus mass), and the plus row gives theta_+ >= plus mass;
  * L = -lambda_min(B) is enclosed by balls for all b_j, and H = nL/(n/2+L) is increasing in L.

So "CERT" lines are rigorous enclosures (given correct Arb); the LP solver is only a source of
candidates.  Everything labelled "float" is a diagnostic.

Sections:
  primes   all primes p = 1 mod 4 up to PMAX (default 2000) plus the seven orders of
           data/theta-large.csv; certified strict inequality, gap table, checks of (1) and of
           the weight bound used in (5) on the float primal optimiser
  powers   squares and 125 (own field construction from paley-200-audit-check.py)
  norm     algebraic norms of b_j + L in Q(zeta_n)^+ for small primes (Arb, 512 bits) and the
           size of the right side of (5) just above the cutoff
  exactmult  exact multiplicities of all nonconstant eigenvalues for primes up to 3000, decided
           in ball arithmetic by the norm bound (the argument of (5) used as an equality test)

Run:  .venv/bin/python -B research/paley-200-audit-lp.py [primes|powers|norm] [PMAX]
"""

import csv
import sys
import time
from math import gcd, log10, pi, sqrt
from multiprocessing import Pool
from pathlib import Path
from runpy import run_path

import numpy as np
from flint import arb, ctx, fmpq
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
AUD = run_path(str(HERE / "paley-200-audit-check.py"))
is_prime = AUD["is_prime"]
prime_factors = AUD["prime_factors"]
FLOAT_TOL = AUD["FLOAT_TOL"]


def solve_side(n, allowed):
    """Maximise the mass of a real even row supported on {0} u allowed with unit value at 0
    and nonnegative Fourier coefficients.  Returns representatives, multiplicities, values."""
    reps = sorted(k for k in allowed if 2 * k <= n)
    mult = np.array([1.0 if 2 * k == n else 2.0 for k in reps])
    j = np.arange(0, n // 2 + 1)
    C = np.cos(2 * pi * ((j[:, None] * np.array(reps)[None, :]) % n) / n) * mult[None, :]
    res = linprog(-mult, A_ub=-C, b_ub=np.ones(len(j)), bounds=[(None, None)] * len(reps), method="highs")
    assert res.status == 0, res.message
    return reps, mult, res.x


def cos_table(n):
    return [arb(fmpq(2 * i, n)).cos_pi() for i in range(n)]


def certify_row(n, reps, mult, v, ct):
    """Exact feasible row delta_0 + v/(1+delta); returns (mass ball, delta)."""
    va = [arb(float(x)) * int(m) for x, m in zip(v, mult)]       # exact dyadic values
    coeff = []
    for j in range(n // 2 + 1):
        g = arb(0)
        for k, x in zip(reps, va):
            g += x * ct[j * k % n]
        coeff.append(g)
    worst = min(float(g.mid()) for g in coeff)
    delta = max(0.0, -1.0 - worst) + 1e-12
    d = arb(delta)
    assert all((g + 1 + d) > 0 for g in coeff), "feasibility not certified"
    total = arb(0)
    for x in va:
        total += x
    return 1 + total / (1 + d), delta


def enclose_L(n, minus, ct):
    """Balls for all b_j; returns (L lower ball, L upper ball, float b array)."""
    half = [k for k in minus if 2 * k < n]
    mid = (n // 2) in set(minus)
    balls = []
    for j in range(n // 2 + 1):
        s = arb(0)
        for k in half:
            s += ct[j * k % n]
        s = 2 * s
        if mid:
            s += ct[j * (n // 2) % n]
        balls.append(s)
    jstar = min(range(1, n // 2 + 1), key=lambda j: float(balls[j].mid()))
    Llo = -balls[jstar]
    Lhi = Llo + arb(10) ** (-20)
    assert all((-balls[j]) < Lhi for j in range(1, n // 2 + 1)), "L upper bound not certified"
    return Llo, Lhi, balls


def analyse(order, n, minus, label):
    t0 = time.time()
    ctx.prec = 160
    mset = set(minus)
    plus = [k for k in range(1, n) if k not in mset]
    m = n // 2
    ct = cos_table(n)
    Llo, Lhi, balls = enclose_L(n, minus, ct)
    Hlo = n * Llo / (m + Llo)
    Hhi = n * Lhi / (m + Lhi)
    reps_m, mult_m, phi = solve_side(n, mset)
    theta_minus, delta_m = certify_row(n, reps_m, mult_m, phi, ct)
    upper = n / theta_minus                       # theta_+ <= upper (weak duality)
    out = dict(order=order, label=label, n=n, L=float(Llo.mid()), H=float(Hlo.mid()),
               upper=float(upper.mid()), delta_minus=delta_m)
    out["strict_cert"] = bool(upper < Hlo)
    if plus:
        reps_p, mult_p, f = solve_side(n, set(plus))
        theta_plus, delta_p = certify_row(n, reps_p, mult_p, f, ct)
    else:
        reps_p, mult_p, f, theta_plus, delta_p = [], np.array([]), np.array([]), arb(1), 0.0
    out["lower"] = float(theta_plus.mid())
    out["delta_plus"] = delta_p
    out["gap_lo"] = float((Hlo - upper).mid())       # certified lower bound for H - theta_+ (ball mid)
    out["gap_hi"] = float((Hhi - theta_plus).mid())
    out["gap_cert_positive"] = bool((Hlo - upper) > 0)
    out["equal_cert"] = bool((Hhi - theta_plus) < arb(10) ** (-6))   # H - theta_+ < 1e-6 certified
    # ---- float diagnostics on the primal optimiser: identity (1) and the weights of (5)
    b = np.array([float(x.mid()) for x in balls])
    b = np.concatenate([b, b[1:n // 2][::-1]])     # b_j for j = 0..n-1
    assert len(b) == n
    if plus:
        jj = np.arange(n)
        Cp = np.cos(2 * pi * ((jj[:, None] * np.array(reps_p)[None, :]) % n) / n) * mult_p[None, :]
        w = (1 + Cp @ f) / n
    else:
        w = np.full(n, 1.0 / n)
    L = out["L"]
    T = n * w[0]
    lhs = (m + L) / n * (out["H"] - T)
    rhs = float(((b[1:] + L) * w[1:]).sum())
    S = [0] + [j for j in range(1, n) if b[j] < -L + FLOAT_TOL]
    q = order
    out.update(sum_w=float(w.sum()), w_min=float(w.min()), w_max=float(w[1:].max()), w0=float(w[0]),
               cap=L / (m + L), cap2=2 / (sqrt(q) + 1), id1_residual=lhs - rhs,
               mass_S=float(w[S].sum()), size_S=len(S), support=int((w > 1e-9).sum()),
               mean_excess=rhs / (1 - w[0]) / sqrt(q), seconds=time.time() - t0)
    return out


def analyse_prime(p):
    n, g, minus = AUD["prime_minus_set"](p)
    AUD["checks_on_minus"](n, minus)
    return analyse(p, n, minus, f"p={p}")


def show(r):
    q, n = r["order"], r["n"]
    tag = "CERT strict" if r["strict_cert"] else ("CERT |H-theta|<1e-6" if r["equal_cert"] else "NOT CERTIFIED")
    print(f"{r['label']:>9} n={n:>5} theta_+ in [{r['lower']:.9f}, {r['upper']:.9f}] H={r['H']:.9f}"
          f" gap>={r['gap_lo']:.6f} gap<={r['gap_hi']:.6f} gap/sqrt(q) in"
          f" [{r['gap_lo'] / sqrt(q):.4f},{r['gap_hi'] / sqrt(q):.4f}]"
          f" theta/sqrt(n)={r['upper'] / sqrt(n):.4f} H/sqrt(n)={r['H'] / sqrt(n):.4f} {tag}"
          f" ({r['seconds']:.0f}s)", flush=True)


def section_primes(pmax=2000):
    extra = [3001, 4001, 5009, 6469, 7853, 9281, 10009]
    primes = [p for p in range(5, pmax + 1, 4) if is_prime(p)] + [p for p in extra if p > pmax]
    print(f"== primes: {len(primes)} orders; certified enclosures of theta_+ and of H_p")
    with Pool(10) as pool:
        rows = pool.map(analyse_prime, primes, chunksize=1)
    for r in rows:
        show(r)
    strict = [r["order"] for r in rows if r["strict_cert"]]
    notstrict = [r["order"] for r in rows if not r["strict_cert"]]
    print(f"certified theta_+ < H_p at {len(strict)} primes; not certified strict at {notstrict}")
    assert notstrict == [5] and rows[0]["equal_cert"]
    big = [r for r in rows if r["order"] >= 13]
    lo = min(big, key=lambda r: r["gap_lo"] / sqrt(r["order"]))
    print(f"smallest certified (H-theta_+)/sqrt(p) over p >= 13: {lo['gap_lo'] / sqrt(lo['order']):.4f} at p={lo['order']}")
    for a, c in ((13, 200), (200, 1000), (1000, 2000), (2000, 20000)):
        sel = [r["gap_lo"] / sqrt(r["order"]) for r in rows if a <= r["order"] < c]
        if sel:
            print(f"  {a} <= p < {c}: {len(sel)} primes, (H-theta_+)/sqrt(p) in [{min(sel):.4f}, {max(sel):.4f}],"
                  f" mean {sum(sel) / len(sel):.4f}")
    # enclosure widths, solver quality
    print(f"largest enclosure width upper-lower: {max(r['upper'] - r['lower'] for r in rows):.2e};"
          f" largest delta used: {max(max(r['delta_minus'], r['delta_plus']) for r in rows):.2e}")
    # cross-check against saved repository values (float comparison)
    saved = {}
    for name in ("theta-certified.csv", "theta-large.csv"):
        with open(HERE.parent / "data" / name) as fh:
            for row in csv.DictReader(fh):
                saved[int(row["p"])] = float(row["theta_complement"])
    common = [r for r in rows if r["order"] in saved]
    worst = max(common, key=lambda r: abs(saved[r["order"]] - r["upper"]) / r["upper"])
    print(f"saved theta_complement values: {len(common)} common primes, largest relative difference"
          f" {abs(saved[worst['order']] - worst['upper']) / worst['upper']:.2e} at p={worst['order']}")
    # (1) and the weights of (5) on the float primal optimiser
    print("float checks on the primal optimiser (p >= 13):")
    print(f"  max |sum w - 1| = {max(abs(r['sum_w'] - 1) for r in big):.2e}, min w_j = {min(r['w_min'] for r in big):.2e}")
    print(f"  identity (1): max |lhs - rhs| = {max(abs(r['id1_residual']) for r in big):.2e}")
    print(f"  max over p of max_j w_j / (L/(m+L)) = {max(max(r['w_max'], r['w0']) / r['cap'] for r in big):.6f}"
          f" (claim: <= 1); max of (L/(m+L)) / (2/(sqrt p + 1)) = {max(r['cap'] / r['cap2'] for r in big):.6f} (claim: <= 1)")
    print(f"  Fourier mass on S = {{0}} u M: max {max(r['mass_S'] for r in big):.4f};"
          f" mass on M alone: max {max(r['mass_S'] - r['w0'] for r in big):.2e}")
    print("  p, |S|, support of w, w_0, mass on M, mean excess sum(b_j+L)w_j/((1-w_0) sqrt p):")
    for r in rows:
        if r["order"] in (13, 17, 29, 37, 61, 73, 149, 157, 401, 1009, 1997, 5009, 10009):
            print(f"    p={r['order']}: |S|={r['size_S']} support={r['support']} w0={r['w0']:.5f}"
                  f" mass_M={r['mass_S'] - r['w0']:.2e} mean_excess={r['mean_excess']:.4f}")
    return rows


def section_powers():
    print("== powers: squares (expected equality) and 125 (expected strict)")
    Field = AUD["Field"]
    for (p, k) in [(3, 2), (5, 2), (7, 2), (3, 4), (11, 2), (13, 2), (17, 2), (19, 2), (5, 3)]:
        F = Field(p, k)
        n, minus = F.minus_set()
        AUD["checks_on_minus"](n, minus)
        r = analyse(F.q, n, minus, f"q={p}^{k}")
        show(r)
        if k % 2 == 0:
            assert r["equal_cert"] and not r["strict_cert"]
        else:
            assert r["strict_cert"]


def section_norm():
    print("== norm: N(b_j + L) over Q(zeta_n)^+ for all j outside S (Arb, 512 bits)")
    ctx.prec = 512
    for p in (13, 17, 29, 37, 41, 53, 61, 73, 89, 97, 101, 109, 113, 137, 149, 157, 173, 181, 193, 197):
        n, g, minus = AUD["prime_minus_set"](p)
        ct = cos_table(n)
        b = [sum((ct[j * k % n] for k in minus), arb(0)) for j in range(n)]
        jstar = min(range(1, n), key=lambda j: float(b[j].mid()))
        units = [u for u in range(1, n // 2 + 1) if gcd(u, n) == 1]
        d = len(units)
        ph = n
        for f in prime_factors(n):
            ph = ph // f * (f - 1)
        assert d == ph // 2 or n <= 2
        L = -b[jstar]
        spread = max(float(x.mid()) for x in b[1:]) - min(float(x.mid()) for x in b[1:])
        assert spread <= sqrt(p)
        norms, zero, smallest = [], [], None
        for j in range(1, n):
            N = arb(1)
            biggest = 0.0
            for u in units:
                c = b[u * j % n] - b[u * jstar % n]
                biggest = max(biggest, abs(float(c.mid())))
                N *= c
            z = N.unique_fmpz()
            assert z is not None, (p, j)
            assert biggest <= sqrt(p) + 1e-9
            if z == 0:
                zero.append(j)
            else:
                norms.append(abs(int(z)))
                e = float((b[j] + L).mid())
                assert e > 0
                smallest = e if smallest is None else min(smallest, e)
        assert set(zero) == {jstar, n - jstar}, (p, zero)
        bound = p ** (-(d - 1) / 2)
        assert smallest >= bound
        print(f"p={p} n={n} d={d}: M={sorted(set(zero))}; all {len(norms)} norms are nonzero integers,"
              f" min |N|={min(norms)}, max |N|={max(norms):.3e} (bound p^(d/2)={p ** (d / 2):.3e});"
              f" spread of nonconstant eigenvalues {spread:.4f} <= sqrt p={sqrt(p):.4f};"
              f" min excess {smallest:.3e} >= p^-((d-1)/2)={bound:.3e}")
    # size of (5) just above the cutoff, and its range of positivity
    print("right side of (5):")
    p = 157 ** 2 + 1
    shown = 0
    while shown < 3:
        if p % 4 == 1 and is_prime(p):
            n = (p - 1) // 2
            ph = n
            for f in prime_factors(n):
                ph = ph // f * (f - 1)
            d = ph // 2
            lead = 1 - 158 / (sqrt(p) + 1)
            print(f"  p={p}: d=phi(n)/2={d}, 1-158/(sqrt p+1)={lead:.3e},"
                  f" log10 of the right side of (5) ~ {log10(2 * lead) - (d - 1) / 2 * log10(p):.1f}")
            shown += 1
        p += 1
    for p in (24593, 24649, 24659):
        print(f"  1-158/(sqrt({p})+1) = {1 - 158 / (sqrt(p) + 1):+.3e}")


def section_exactmult(pmax=3000):
    """Exact multiplicities in characteristic zero.  b_j - b_k is an algebraic integer of
    Q(zeta_n)^+ (degree d) whose conjugates are differences of nonconstant eigenvalues, hence of
    absolute value <= sqrt p; if it is nonzero its norm gives |b_j - b_k| >= p^(-(d-1)/2).  So a
    ball enclosure of radius below that threshold decides equality."""
    from collections import Counter
    from math import log2
    print(f"== exactmult: exact eigenvalue multiplicities of B for primes p = 1 mod 4, 13 <= p <= {pmax}")
    hist_max, hist_min, differ = Counter(), Counter(), []
    realised = {"order 24 lifts (p = 1 mod 24)": [0, 0], "order 20 lifts (p = 1 mod 20)": [0, 0],
                "order 12 lifts (p = 13 mod 24)": [0, 0]}
    for p in [q for q in range(13, pmax + 1, 4) if is_prime(q)]:
        n, g, minus = AUD["prime_minus_set"](p)
        ph = n
        for f in prime_factors(n):
            ph = ph // f * (f - 1)
        d = ph // 2
        ctx.prec = int((d + 1) * log2(p) / 2) + 192
        ct = cos_table(n)
        half = [k for k in minus if 2 * k < n]
        mid = (n // 2) in set(minus)
        b = {}
        for j in range(1, n // 2 + 1):
            s = arb(0)
            for k in half:
                s += ct[j * k % n]
            s = 2 * s
            if mid:
                s += ct[j * (n // 2) % n]
            b[j] = s
        thresh = arb(p).sqrt() ** (-(d - 1))
        order = sorted(b, key=lambda j: float(b[j].mid()))
        classes = [[order[0]]]
        for prev, cur in zip(order, order[1:]):
            diff = b[cur] - b[prev]
            if diff > 0:
                classes.append([cur])
            else:
                assert abs(diff) < thresh, (p, prev, cur)      # proves b_cur = b_prev
                classes[-1].append(cur)
        weight = lambda j: 1 if 2 * j == n else 2
        sizes = Counter(sum(weight(j) for j in c) for c in classes)
        # same partition as the exact fibres at a large place?
        ell, z = AUD["big_place"](n)
        res = AUD["eigen_residues"](n, minus, ell, z)
        fib = AUD["fibres_of"](res, n)
        fsizes = Counter(len(F) for F in fib.values())
        if sizes != fsizes:
            differ.append(p)
        hist_max[max(sizes)] += 1
        hist_min[sum(weight(j) for j in classes[0])] += 1
        mult_of = {j: sum(weight(i) for i in c) for c in classes for j in c}
        for name, cond, o in (("order 24 lifts (p = 1 mod 24)", p % 24 == 1, 12),
                              ("order 20 lifts (p = 1 mod 20)", p % 20 == 1, 10),
                              ("order 12 lifts (p = 13 mod 24)", p % 24 == 13, 6)):
            if cond:
                j0 = n // o
                realised[name][1] += 1
                realised[name][0] += mult_of[min(j0, n - j0)] > 2
    print("largest exact multiplicity of a nonconstant eigenvalue, histogram over primes:", dict(hist_max))
    print("exact multiplicity of lambda_min(B), histogram over primes:", dict(hist_min))
    print("primes where the characteristic-zero partition differs from the fibres at the large place:", differ)
    for name, (hit, tot) in realised.items():
        print(f"  {name}: extra coincidence realised at {hit} of {tot} primes")


if __name__ == "__main__":
    args = sys.argv[1:] or ["primes", "powers", "norm", "exactmult"]
    pmax = 2000
    names = []
    for a in args:
        if a.isdigit():
            pmax = int(a)
        else:
            names.append(a)
    for name in names:
        t0 = time.time()
        if name == "primes":
            section_primes(pmax)
        else:
            globals()["section_" + name]()
        print(f"[{name} done in {time.time() - t0:.0f}s]\n", flush=True)
