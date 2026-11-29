"""R258 dense prime replay. Run from the repository root with .venv/bin/python -B."""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations
from math import ceil, isqrt, sqrt

import numpy as np


def close(a, b, tol=8e-12):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def prime_matrix(p):
    assert p % 4 == 1 and all(p % j for j in range(2, isqrt(p) + 1))
    n = (p - 1) // 2
    generator = next(g for g in range(2, p)
                     if len({pow(g, j, p) for j in range(p - 1)}) == p - 1)
    symbol = np.array([pow((1 - pow(generator, 2*j, p)) % p, n, p) for j in range(n)])
    symbol[symbol == p - 1] = -1
    kernel = np.fft.ifft(symbol)
    close(kernel.imag, 0)
    idx = np.arange(n)
    K = kernel.real[(idx[:, None] - idx) % n]
    close(K, K.T)
    close(K @ K, np.eye(n) - 1/n)
    close(K[0, 0], -1/n)
    return K


@dataclass
class Row:
    t: int
    m: np.ndarray
    q: float
    ell: np.ndarray
    A: np.ndarray
    w: np.ndarray
    AU: np.ndarray
    U: np.ndarray
    h: np.ndarray
    delta: np.ndarray


def orbit(K, eta):
    n = len(K)
    T = next(t for t in range(1, n+1) if t**3 >= n)
    a, b = isqrt(T), 4*T
    root = np.eye(1, n)[0]
    widths = np.full(n, 2/sqrt(n*T))
    widths[0] = 2
    warm = np.zeros(n)
    cold = np.zeros(n)
    F = np.zeros(n)
    forward = []
    for t in range(b):
        phi = np.hypot(warm, widths)
        if t == a:
            prefix = cold.copy()
        if t == a+1:
            warm_start = warm.copy()
        if t > a:
            F += (warm + phi)/2
            forward.append((t, warm/phi, (phi[0]-warm[0])/2, widths/phi))
        warm = (warm + K @ phi)/2
        cold = (cold + K @ np.hypot(cold, 2*root))/2
    c = eta * (b-a)/sqrt(n)
    hinge = np.maximum(-cold - abs(prefix) - F - c, 0)
    hinge[0] = 0
    H = np.linalg.norm(hinge)
    S = np.flatnonzero(hinge)
    v = hinge[S]/H if H else hinge[S]
    C, D = F[S] @ v, c*v.sum()
    close(H, -cold[S] @ v - abs(prefix[S]) @ v - C - D)
    KS = K[:, S]
    U = np.eye(n)[:, S] - 1/n
    k = K[:, 0]
    rows = []
    abel = affine = original = 0.
    for t, m, q, eps in reversed(forward):
        h = K @ U
        mh = m[:, None]*h
        previous = (U + mh - mh.mean(axis=0))/2
        delta = U - previous
        A = KS.T @ ((m-m.mean())[:, None]*KS)
        rows.append(Row(t, m, q, (1+m[S])*k[S], A, KS.T @ ((m-m.mean())*k),
                        KS.T @ ((m-m.mean())[:, None]*h), U, h, delta))
        hu, du = h @ v, delta @ v
        mu = (m @ hu)/n
        bulk = ((1+m[1:])*k[1:]) @ hu[1:]
        correction = (1+m[0])*k[0]*hu[0] + 2*(k @ du-du[0]) + mu
        close(eps[0]*hu[0], q*(bulk+correction))
        abel += q*correction
        affine += widths[1:] @ (eps[1:]*hu[1:])/2
        original += q*bulk
        U = previous
    B0 = prefix @ (U @ v) + abs(prefix[S]) @ v
    endpoint = (warm[S]-cold[S]) @ v + (prefix-warm_start) @ (U @ v)
    global_error = endpoint - affine - abel
    close(H+B0+C+D+original, global_error)
    return T, S, v, H, cold @ cold, rows, (B0, C, D, original, global_error)


def draw_partitions(S, n, cap, paired, rng):
    s = len(S)
    if s <= cap:
        return [[np.arange(s)]]
    colors = ceil(2*s/cap)
    if paired:
        _, group = np.unique(np.minimum(S, (-S) % n), return_inverse=True)
    else:
        group = np.arange(s)
    candidates = []
    while len(candidates) < 24:
        labels = rng.integers(colors, size=group.max()+1)[group]
        if np.bincount(labels).max() <= cap:
            candidates.append([np.flatnonzero(labels == j) for j in np.unique(labels)])
    return candidates


def cross_terms(matrix, keep, ell, f):
    return ell @ (matrix * ~keep) @ f


def proxies(parts, rows, S, v, Kss, atoms):
    price = 0.
    for row in rows:
        for ix in parts:
            block = np.ix_(ix, ix)
            ell = row.ell[ix]
            local = row.U[np.ix_(S[ix], ix)] @ v[ix]
            keep = atoms[ix, None] == atoms[None, ix]
            inside = cross_terms(row.h[np.ix_(S[ix], ix)], keep, ell, v[ix])
            transverse = cross_terms(row.AU[block], keep, ell, v[ix])
            price += row.q*(np.linalg.norm(Kss[block] @ ell)*np.linalg.norm(v[ix])
                            + abs(ell @ row.A[block] @ local) + abs(inside) + abs(transverse))
    return price


def partition_scores(K, S, v, rows, parts, paired, atoms):
    n = len(K)
    k = K[:, 0]
    totals = defaultdict(float)
    worst = 0.
    for row in rows:
        m, q, bar = row.m, row.q, row.m.mean()
        for ix in parts:
            B = S[ix]
            F = np.ones(n, dtype=bool)
            F[0] = F[B] = False
            col = K[:, B]
            C, KF, ell = col[B], col[F], row.ell[ix]
            f = v[ix]
            h = row.h[:, ix] @ f
            u = row.U[:, ix] @ f
            delta = row.delta[:, ix] @ f
            alpha = u[B] + sum(u[B])/(n-len(B))
            parallel = col @ alpha
            r = h-parallel
            close(col.T @ r, 0)
            close(h @ h, parallel @ parallel + r @ r)
            if paired:
                close(r, r[(-np.arange(n)) % n])
            g = np.linalg.solve(np.eye(len(B))-m[B, None]*C, ell)
            mark = m[0]*h[0]*(k[B] @ g)
            increment = 2*g @ (col.T @ delta)
            schur = (m[F]*(KF @ (g-ell))) @ h[F]
            exact_inside = (m[F]*(KF @ g)) @ h[F] + mark + increment
            worst = max(worst, abs(exact_inside-ell @ h[B]))
            close(exact_inside, ell @ h[B])
            e = (1+m[F])*k[F] + m[F]*(KF @ ell)
            trans = e @ r[F]
            wterm = row.w[ix] @ alpha
            mean = bar * (ell @ u[B])
            residual_center = ell @ row.A[np.ix_(ix, ix)] @ alpha
            constant = -(1+bar)*sum(alpha)/n
            first_mark = (1+m[0])*k[0]*(k[B] @ alpha)
            first_own = (C @ ell) @ alpha
            second_mark = m[0]*(k[B] @ ell)*(k[B] @ alpha)
            second_own = (C @ ell) @ (m[B]*(C @ alpha))
            per_pc = residual_center+constant-first_mark-first_own-second_mark-second_own
            close(e @ parallel[F], wterm+mean+per_pc)
            flat_trans = bar*(KF @ ell) @ r[F]
            close(flat_trans, -bar*((C @ ell) @ r[B]+r[0]*(k[B] @ ell)))
            bulk = ((1+m[1:])*k[1:]) @ h[1:]
            close(bulk, wterm+mean+trans+per_pc+schur+mark+increment)
            # Direct finite form of the persistence obstruction.
            kappa = 1/sqrt(1-len(B)/n)
            cap_norm = np.linalg.norm(C, 2)
            upper = kappa*(cap_norm*kappa*np.linalg.norm(parallel) + np.linalg.norm(r)
                           + sqrt(len(B)/n)*np.linalg.norm(u) + 2*np.linalg.norm(delta))
            assert np.linalg.norm(parallel) <= upper+1e-13
            keep = atoms[ix, None] == atoms[None, ix]
            AU = row.AU[np.ix_(ix, ix)]
            trans_atom = ell @ (AU*keep) @ f
            correction = (m[F]*(KF @ ell)) @ r[F]
            trans_own = (C @ ell) @ (m[B]*r[B])
            trans_mark = m[0]*r[0]*(k[B] @ ell)
            close(correction, ell @ AU @ f-residual_center-trans_own-trans_mark)
            inside_cross = cross_terms(row.h[np.ix_(B, ix)], keep, ell, f)
            alpha_sq = parallel @ parallel
            odd = (r-r[(-np.arange(n)) % n])/2
            for name, value in dict(distinct=wterm, mean=mean, transverse=trans,
                                    parallel=e @ parallel[F], substitution=abs(per_pc),
                                    mean_trans=abs(flat_trans), center=abs(residual_center),
                                    schur=abs(schur), original=bulk, rest=per_pc+schur+mark+increment,
                                    inside_cross=abs(inside_cross), trans_error=abs(correction-trans_atom),
                                    par_sq=alpha_sq, perp_sq=r @ r, odd_sq=odd @ odd).items():
                totals[name] += q*value
    return totals, worst


def orthogonal_coeffs(ell, A, U, v, prob):
    # Collapse repeated indicators by set union, then expand into centered indicators.
    base = defaultdict(float)
    s = len(v)
    for i in range(s):
        for j in range(s):
            for d in range(s):
                key = tuple(sorted({i, j, d}))
                base[key] += ell[i]*A[i, j]*U[j, d]*v[d]
    centered = defaultdict(float)
    for labels, val in base.items():
        for degree in range(len(labels)+1):
            for sub in combinations(labels, degree):
                centered[sub] += val*prob**(len(labels)-degree)
    tau = prob*(1-prob)
    energies = [sum(value**2*tau**r for key, value in centered.items() if len(key) == r)
                for r in (1, 2, 3)]
    return centered[()], energies


def enumerate_masks(ell, A, U, v, prob, K):
    s = len(v)
    first = second = schur = 0.
    for start in range(0, 1 << s, 512):
        ids = np.arange(start, min(start+512, 1 << s), dtype=np.uint64)
        X = ((ids[:, None] >> np.arange(s, dtype=np.uint64)) & 1).astype(float)
        size = X.sum(axis=1)
        mass = prob**size*(1-prob)**(s-size)
        values = np.sum((X*ell) @ A * X * ((X*v) @ U.T), axis=1)
        first += mass @ values
        second += mass @ values**2
        masked = X*((X*ell) @ K.T)
        schur += mass @ np.sum(masked**2, axis=1)/prob
    return first, second-first**2, schur


def union_moments(ell, A, U, v, prob):
    # An independent exact-law second moment. Obtain raw polynomial coefficients
    # by direct subset evaluations and inclusion-exclusion, then sum ordered pairs.
    s = len(v)
    coeff = {}
    for size in range(1, 4):
        for J in combinations(range(s), size):
            ix = np.array(J)
            block = np.ix_(ix, ix)
            value = ell[ix] @ A[block] @ U[block] @ v[ix]
            for smaller in range(1, size):
                value -= sum(coeff[K] for K in combinations(J, smaller))
            coeff[J] = value
    bits = np.array([sum(1 << i for i in J) for J in coeff], dtype=np.uint64)
    values = np.fromiter(coeff.values(), dtype=float)
    weights = prob**np.arange(7)
    mean = weights[np.bitwise_count(bits)] @ values
    second = 0.
    for offset in range(0, len(bits), 64):
        sl = slice(offset, offset+64)
        union_sizes = np.bitwise_count(bits[sl, None] | bits[None, :])
        second += values[sl] @ (weights[union_sizes] @ values)
    return mean, second-mean**2


def mask_check(row, K, S, v, prob):
    # Nontrivial one-color experiment also when the selected finite partition is deterministic.
    Us = row.U[S]
    kss = K[np.ix_(S, S)]
    mean, energies = orthogonal_coeffs(row.ell, row.A, Us, v, prob)
    if len(S) <= 40:
        raw_mean, raw_var = union_moments(row.ell, row.A, Us, v, prob)
        close(raw_mean, mean, 1e-15)
        close(raw_var, sum(energies), 1e-19)
    count = len(S) if len(S) <= 16 else 12
    take = np.linspace(0, len(S)-1, count, dtype=int)
    ix = np.ix_(take, take)
    ell, A, U, f, C = row.ell[take], row.A[ix], Us[ix], v[take], kss[ix]
    mu, degrees = orthogonal_coeffs(ell, A, U, f, prob)
    emean, evar, eschur = enumerate_masks(ell, A, U, f, prob, C)
    # Conditional-on-the-row-color formula, independent of the subset enumeration.
    diagonal = np.diag(C)*ell
    off = C - np.diag(np.diag(C))
    conditional = np.linalg.norm(diagonal + prob*(off @ ell))**2
    conditional += prob*(1-prob)*np.sum((off*ell)**2)
    close(emean, mu, 1e-15)
    close(evar, sum(degrees), 1e-17)
    close(eschur, conditional, 1e-14)
    print('  mask: t,s,M,enumerated', row.t, len(S), round(1/prob), count,
          'E,variance,degrees', *(f'{x:.12g}' for x in (mean, sum(energies), *energies)),
          'enum-var', f'{evar:.12g}')
    if len(S) <= 40:
        print('  full union-law variance', f'{raw_var:.12g}')


def run(p, eta):
    K = prime_matrix(p)
    n = len(K)
    T, S, v, H, energy, rows, charge = orbit(K, eta)
    B0, C, D, original, global_error = charge
    cap = {53: 2, 97: 2, 373: 4, 997: 7}[p]
    print('prime', p, 'T,s,L', T, len(S), cap, 'H/scale,E/sqrtT',
          f'{H/T**.25:.9f}', f'{energy/sqrt(T):.9f}')
    if not len(S):
        return
    assert (1 + (cap-1)*sqrt(p))/n < .5
    Kss = K[np.ix_(S, S)]
    for mode in ('site', 'mirror', 'singleton'):
        rng = np.random.default_rng(258000+p)
        atoms = np.minimum(S, (-S) % n) if mode == 'mirror' else S
        if mode == 'singleton':
            parts = [np.array([i]) for i in range(len(S))]
        else:
            choices = draw_partitions(S, n, cap, mode == 'mirror', rng)
            parts = min(choices, key=lambda parts: proxies(parts, rows, S, v, Kss, atoms))
        assert max(map(len, parts)) <= cap
        data, worst = partition_scores(K, S, v, rows, parts, mode == 'mirror', atoms)
        close(data['original'], original)
        Z = sum(data[key] for key in ('distinct', 'mean', 'transverse'))
        close(H+B0+C+D+Z, global_error-data['rest'])
        frac = data['perp_sq']/(data['par_sq']+data['perp_sq'])
        print(' ', mode, 'pieces,max', len(parts), max(map(len, parts)), 'w,mean,trans,Schur,center,abs-flat-trans /scale',
              *(f'{data[key]/T**.25:.9g}' for key in
                ('distinct', 'mean', 'transverse', 'schur', 'center', 'mean_trans')),
              'perp-frac,odd/fractotal,local-err', f'{frac:.9g}',
              f"{data['odd_sq']/(data['par_sq']+data['perp_sq']):.9g}", f'{worst:.2g}')
        print('    signed inside cross and transverse correction replacement, absolute /scale',
              f"{data['inside_cross']/T**.25:.9g}", f"{data['trans_error']/T**.25:.9g}")
        if mode == 'singleton' and eta == .005:
            reference = {53: (-.40420743,-.25573538,-.25293755,.14875711),
                         97: (-.20216754,-.13599637,-.086405278,.066171171),
                         373: (-.15514298,-.13607903,-.14734161,.029348106),
                         997: (-.18313432,-.16810119,-.19803706,.015177848)}
            observed = [data['parallel'], data['distinct']+data['mean'],
                        data['transverse'], data['substitution']]
            close(np.array(observed)/T**.25, reference[p], 9e-9)
    mask_check(rows[len(rows)//2], K, S, v, 1/max(2, ceil(2*len(S)/cap)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--eta', type=float, default=.005)
    parser.add_argument('--primes', type=int, choices=(53, 97, 373, 997), nargs='+',
                        default=[53, 97, 373, 997])
    args = parser.parse_args()
    if args.eta <= 0:
        parser.error('--eta must be positive')
    for prime in args.primes:
        run(prime, args.eta)
