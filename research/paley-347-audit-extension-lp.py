"""R347 audit, script 2: the extension price L_t(1) of (8) by linear programming, with
primal and dual certificates recomputed independently by FFT; the Gram matrix A of Lemma 6
and the particular solution (26); controls (random holes, holes at other levels of k,
the quartic mask X_4, the log interval, prime squares).

Run: .venv/bin/python research/paley-347-audit-extension-lp.py [quick]
(uses scipy.optimize.linprog / HiGHS from the repository virtualenv; numpy for everything else).
For a = 1 the restriction to real inversion-even h is lossless (average over conjugation and inversion).
Finite evidence only (binary64)."""
import importlib.util as u
import math
import sys
import time
import numpy as np
from scipy.optimize import linprog

spec = u.spec_from_file_location('c', __file__.replace('extension-lp', 'common'))
c = u.module_from_spec(spec)
spec.loader.exec_module(c)


def inv_orbits(F, n):
    """Inversion orbits (l, -l mod n) of the log-index set F."""
    seen, orbs = set(), []
    for l in np.nonzero(F)[0]:
        if l in seen:
            continue
        m = (-l) % n
        seen.add(l); seen.add(m)
        orbs.append((l,) if m == l else (l, m))
    return orbs


def price_lp(n, M, E):
    """min sup_(j not in E) |hat h(j)| over real even h with h|_M = delta_1 (log 0), hat h|_E = 0.
    M: bool mask on Z/n containing 0, inversion invariant; E: bool mask on Z/n containing 0, symmetric.
    Returns dict with LP value, primal certificate value, dual certificate value."""
    F = ~M
    orbs = inv_orbits(F, n)
    reps = np.arange(n // 2 + 1)
    mult = np.where((reps == 0) | (2 * reps == n), 1, 2)
    Cm = np.zeros((len(reps), len(orbs)))
    for o, orb in enumerate(orbs):
        for l in orb:
            Cm[:, o] += np.cos(2 * np.pi * reps * l / n)
    inE = E[reps]
    Ke, Kn = Cm[inE], Cm[~inE]
    m = len(orbs)
    nn = Kn.shape[0]
    cvec = np.zeros(m + 1); cvec[-1] = 1
    A_ub = np.block([[Kn, -np.ones((nn, 1))], [-Kn, -np.ones((nn, 1))]])
    b_ub = np.concatenate([-np.ones(nn), np.ones(nn)])
    A_eq = np.hstack([Ke, np.zeros((Ke.shape[0], 1))])
    b_eq = -np.ones(Ke.shape[0])
    bounds = [(None, None)] * m + [(0, None)]
    t0 = time.time()
    res = linprog(cvec, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    out = dict(status=res.status, msg=res.message, secs=time.time() - t0, nE=int(E.sum()))
    if res.status != 0:
        return out
    out['lp'] = res.fun
    v = res.x[:m]
    # primal certificate: project onto the equality constraints, rebuild h on Z/n, full FFT
    resid = Ke @ v + 1
    v = v - np.linalg.lstsq(Ke, resid, rcond=None)[0]
    h = np.zeros(n)
    h[0] = 1.0
    for o, orb in enumerate(orbs):
        for l in orb:
            h[l] = v[o]
    hh = np.fft.ifft(h) * n  # hat h(j) = sum_l h(l) exp(2 pi i j l/n)
    out['primal_hole_resid'] = float(np.max(np.abs(hh[E])))
    out['primal'] = float(np.max(np.abs(hh[~E])))
    out['h_on_M_ok'] = bool(np.all(h[M][1:] == 0))
    # dual certificate: w_j = y_up - y_lo off E, mu_j on E; f^ = w / mult extended evenly; mask to M; ratio
    y = res.ineqlin.marginals
    w = np.zeros(len(reps))
    w[~inE] = y[:nn] - y[nn:]
    w[inE] = res.eqlin.marginals
    fh = np.zeros(n)
    fh[reps] = w / mult
    fh[(-reps) % n] = w / mult
    f = np.real(np.fft.fft(fh)) / n  # f(l) = (1/n) sum_j f^(j) exp(-2 pi i j l/n)
    out['dual_leak'] = float(np.max(np.abs(f[F])) / max(abs(f[0]), 1e-300))
    f[F] = 0.0
    fh2 = np.fft.ifft(f) * n
    out['dual'] = float(n * abs(f[0]) / np.sum(np.abs(fh2[~E])))
    return out


def gram_and_particular(d, E, S, all_a=True, sample=200, seed=0):
    """Lemma 6 Gram matrix A on E (complex characters), its least eigenvalue, and the price of (26)."""
    n, r, k = d['n'], d['r'], d['k']
    Ei = np.nonzero(E)[0]
    Ec = np.nonzero(~E)[0]
    diff = (Ei[:, None] - Ei[None, :]) % n
    A = (-1 - r * k[diff]) / n
    np.fill_diagonal(A, 1.0)
    lam = np.linalg.eigvalsh(A)
    R = (-1 - r * k[(Ec[:, None] - Ei[None, :]) % n]) / n
    Sl = np.nonzero(S)[0]
    if not all_a and len(Sl) > sample:
        rng = np.random.default_rng(seed)
        Sl = np.concatenate([[0], rng.choice(Sl[1:], sample, replace=False)])
    Z = np.exp(2j * np.pi * np.outer(Ei, Sl) / n)
    W = R @ np.linalg.solve(A, Z)
    H = np.exp(2j * np.pi * np.outer(Ec, Sl) / n) - W
    pr = np.max(np.abs(H), axis=0)
    return dict(lam_min=float(lam[0]), lam_max=float(lam[-1]), price_a1=float(pr[0]), price_max=float(pr.max()),
                n_a=len(Sl))


def sym_random_hole(n, size, rng):
    reps = np.arange(1, n // 2)
    E = np.zeros(n, bool)
    E[0] = True
    need = (size - 1) // 2
    ch = rng.choice(reps, need, replace=False)
    E[ch] = True
    E[(-ch) % n] = True
    return E


def level_hole(k, size, kappa0):
    """{0} plus the modes whose k is closest to kappa0 (symmetric since k is even)."""
    n = len(k)
    order = np.argsort(np.abs(k[1:] - kappa0)) + 1
    E = np.zeros(n, bool)
    E[0] = True
    for j in order:
        if E.sum() >= size:
            break
        E[j] = True
        E[(-j) % n] = True
    return E


def run_prime(p, ts, controls=True, all_a=True):
    d = c.prime_data(p)
    n, b = d['n'], d['b']
    one, Dp, Dm = c.masks(d)
    S = one | Dp
    l = np.arange(n)
    X4 = (l % 2 == 0)
    m_int = (p - 5) // 4
    half = (m_int - 1) // 2
    circ = np.minimum(l, n - l)
    Iv = circ <= half  # log interval of 2*half+1 points centred at 1
    print(f"\n== p = {p}, n = {n}; |S| = {S.sum()}, |X_4| = {X4.sum()}, |interval| = {Iv.sum()}")
    for t in ts:
        E = b <= t
        E[0] = True
        g = gram_and_particular(d, E, S, all_a=all_a)
        o = price_lp(n, S, E)
        print(f"t = {t:.4g}: |E_t| = {E.sum()}; Gram A: lam_min = {g['lam_min']:.4f}, lam_max = {g['lam_max']:.3f}; "
              f"(26) price a=1: {g['price_a1']:.3f}, max over {g['n_a']} a in S: {g['price_max']:.3f}")
        if o['status'] == 0:
            print(f"   LP L_t(1) = {o['lp']:.4f}; primal cert {o['primal']:.4f} (hole resid {o['primal_hole_resid']:.1e}); "
                  f"dual cert {o['dual']:.4f} (leak {o['dual_leak']:.1e}); {o['secs']:.1f}s")
        else:
            print(f"   LP status {o['status']}: {o['msg']}")
        if not controls:
            continue
        rng = np.random.default_rng(int(1000 * t) + p)
        for name, Ec, M in ([('random hole #%d' % i, sym_random_hole(n, int(E.sum()), rng), S) for i in range(2)]
                            + [('level k~0', level_hole(d['k'], int(E.sum()), 0.0), S),
                               ('level k~0.5', level_hole(d['k'], int(E.sum()), 0.5), S),
                               ('level k~-0.5', level_hole(d['k'], int(E.sum()), -0.5), S),
                               ('mask X_4', E, X4), ('mask log interval', E, Iv)]):
            o = price_lp(n, M, Ec)
            if o['status'] == 0:
                print(f"   control {name:18s} |E| = {o['nE']}: LP {o['lp']:.4f}, primal {o['primal']:.4f}, dual {o['dual']:.4f}")
            else:
                print(f"   control {name:18s} |E| = {o['nE']}: LP status {o['status']} ({o['msg'][:60]})")


def run_square(rr, ts):
    d = c.square_data(rr)
    n, b, k = d['n'], d['b'], d['k']
    one, Dp, Dm = c.masks(d)
    S = one | Dp
    q = rr * rr
    print(f"\n== square q = {rr}^2 = {q}, n = {n}")
    zero = (1 - np.abs(k) < 1e-9)
    zero[0] = True
    for t in ts:
        E = (b <= t) | zero
        o = price_lp(n, S, E)
        Zm = np.zeros(n, bool)
        Zm[d['subfield_logs']] = True
        cert = np.fft.ifft(Zm.astype(float)) * n  # hat 1_Z
        offE = float(np.sum(np.abs(cert[~E])))
        print(f"t = {t:.4g}: |E_t| = {E.sum()}; LP status {o['status']} ({o['msg'][:50]}); "
              f"exact certificate f = 1_Z: sum_(j not in E)|hat f| = {offE:.1e}, Z subset S: {bool(np.all(S[d['subfield_logs']]))}")


if __name__ == '__main__':
    quick = len(sys.argv) > 1 and sys.argv[1] == 'quick'
    if quick:
        run_prime(4001, [4001 ** -0.2], controls=True)
        sys.exit()
    run_prime(4001, [1e-3, 4001 ** -0.2, 0.1, 0.2, 0.3], controls=True)
    for p in [1009, 2017]:
        run_prime(p, [p ** -0.2, 0.2], controls=False)
    run_prime(8009, [8009 ** -0.2, 0.1, 0.2, 0.3], controls=True, all_a=False)
    run_square(43, [0.0, 43 ** -0.4, 0.2])
    run_square(59, [0.0, 59 ** -0.4, 0.2])
