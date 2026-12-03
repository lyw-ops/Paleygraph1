"""Fixed binary64 row diagnostic, with a nonempty prescribed R295 sender list."""
from math import isqrt, log, sqrt

import numpy as np
from scipy.fft import irfft, rfft

P = 1032193
ETA = 1 / 200
DELTA = 1 / 2


def kernel(n):
    assert P % 4 == 1 and all(P % k for k in range(2, isqrt(P) + 1))
    assert 2 * n == 2**14 * 3**2 * 7
    gen = next(g for g in range(2, P) if all(pow(g, 2*n//l, P) != 1 for l in (2, 3, 7)))
    powers = np.empty(n, dtype=np.int64)
    z, step = 1, gen**2 % P
    for j in range(n):
        powers[j] = z
        z = z * step % P
    assert z == 1 and len(np.unique(powers)) == n
    residues = np.zeros(P, dtype=bool)
    residues[powers] = True
    symbol = np.where(residues[(1 - powers) % P], 1., -1.)
    symbol[0] = 0
    assert np.array_equal(symbol[1:], symbol[:0:-1])
    half = symbol[:n//2+1]
    return gen, lambda row: irfft(half*rfft(row), n=n)


def cold_factors(x):
    plus, minus = np.maximum(x, 0), np.maximum(-x, 0)
    hyp = np.hypot(x[0], 2)
    plus[0], minus[0] = (hyp+x[0])/2, (hyp-x[0])/2
    return plus, minus


def warm_positive(y, hyp, floor):
    # The rationalized branch avoids loss of the small warm positive factor.
    positive = (hyp+y)/2
    negative = y < 0
    positive[negative] = 2*floor[negative]/(hyp[negative]-y[negative])
    return positive


def endpoints(n, T, a, b, q, L, K):
    x, y = np.zeros(n), np.zeros(n)
    floor = np.full(n, 1/(n*T))
    floor[0] = 1
    short, whole, occupation, envelope = (np.zeros(n) for _ in range(4))
    any_positive = np.zeros(n, dtype=bool)
    positive_margin = np.full(n, -np.inf)
    for t in range(b+1):
        C, A = cold_factors(x)
        if t == a:
            prefix, A_prefix = x.copy(), A.copy()
        if t == b:
            break
        hyp = np.hypot(y, 2*np.sqrt(floor))
        c = warm_positive(y, hyp, floor)
        if t < a or b-a <= t < b:
            short += C+c
        if a < t < b:
            whole += C+c
            occupation += c
            any_positive |= x > 0
            np.maximum(positive_margin, x, out=positive_margin)
        if L < a-t <= q or L < b-t <= q:
            np.maximum(envelope, np.maximum(C, c), out=envelope)
        x = (x+K(C+A))/2
        y = (y+K(hyp))/2
    whole /= b-a-1
    W = short + a*min(1., T**.25/(1+np.linalg.norm(whole)))*whole
    return x, prefix, A, A_prefix, occupation, W, envelope, any_positive, positive_margin


def debit(n, T, a, b, G, S, r, K):
    assert max(1, int(sqrt(T)/G**3)) == 1
    x, y, beta = np.zeros(n), np.zeros(n), np.zeros(n)
    scale = np.full(n, 2/sqrt(n*T))
    scale[0] = 2
    for t in range(b-int(sqrt(T)/G)):
        if t > a:
            good = S & (abs(x) < G**2*r/sqrt(T)) & (abs(x) < r/G)
            beta[good] += np.maximum(0, y[good])
        C, A = cold_factors(x)
        x = (x+K(C+A))/2
        y = (y+K(np.hypot(y, scale)))/2
    return beta


def water(excess, budget):
    if excess.sum() <= budget:
        return excess.copy()
    ordered = np.sort(excess)[::-1]
    level = np.max((np.cumsum(ordered)-budget)/np.arange(1, len(excess)+1))
    return np.maximum(0, excess-level)


def run():
    n = (P-1)//2
    T = 81
    assert (T-1)**3 < n <= T**3
    a, b, G, N = isqrt(T), 4*T, log(T+2), T**.25
    q, L = int(a/G), int(T**.15)
    assert (q, L) == (2, 1)
    gen, K = kernel(n)
    theta = ETA*(b-a)/sqrt(n)
    last, first, A, A0, omega, W, envelope, visited, margin = endpoints(n, T, a, b, q, L, K)
    r, U = -last, A-A0
    g = np.maximum(0, r-abs(first)-omega-theta)
    g[0] = 0
    H = np.linalg.norm(g)
    S = g > 0
    energy = last@last/sqrt(T)
    assert S.any() and not visited[S].any()
    assert H >= N/1000 and .5 <= energy <= 1
    v = g/H
    beta = debit(n, T, a, b, G, S, r, K)
    impulse = np.zeros(n)
    impulse[0] = 1
    flat = sqrt(n)*np.max(abs(K(impulse)))
    t0 = 1/(T*G**2)
    t1 = max(t0, 2*flat*(A@A)/(ETA*(b-a)))
    u2 = np.where(A > t1, A, 0)
    diff = np.where((A > t0) & (A <= t1), A, 0)-A0
    B = water(np.maximum(-diff, 0), ETA*(b-a)/(4*flat))
    F = diff+B
    kb = K(B)
    blocks = np.full(n, -1)
    blocks[S] = np.floor(np.log2(r[S]/theta)).astype(int)
    print(f"p={P} gen={gen} T={T} q={q} L={L} H/N={H/N:.10g} energy/sqrt(T)={energy:.10g} "
          f"receivers={int(S.sum())} max_interior_cold={margin[S].max():.10g} "
          f"t1={t1:.10g} deep_mass={v[r>t1]@v[r>t1]:.10g}", flush=True)
    # Directed overlaps of every nonzero shift, using the sparse physical receiver.
    overlaps = np.zeros(n)
    sites = np.flatnonzero(S)
    for i in sites:
        overlaps[(sites-i) % n] += np.minimum(v[i]**2, v[sites]**2)
    overlaps[0] = 0
    best_d = int(np.argmax(overlaps))
    print(f"largest_overlap={overlaps[best_d]:.10g} attained_at={best_d}", flush=True)
    u0 = np.where(A <= t0, A, 0)
    KU = K(U)
    for M in (4, 16, 64):
        q0, q1 = M**-3/T, M/(4*sqrt(T))
        m0 = np.divide(F, diff, out=np.zeros(n), where=abs(F) > q0)
        pool = W <= M**3*abs(U)
        height = np.where(S, r, abs(U))
        a_mask = np.where(pool & (q0 < height) & (height <= q1), m0, 0)
        keep = envelope <= T**(-3/40)*abs(U)
        keep[0] = False
        mask = a_mask*keep
        psi = mask*U
        Y = -K(psi)
        reject = W > G**3*abs(F)
        X = (pool & reject & (m0 > 1/G) & (U > 0) & (u2 > 0) &
             (u2 <= M*t1) & (A0 <= M**3*u2/G**2))
        rectangle = K(np.where(X, m0*u2, 0))
        remainder = -U-KU+K((1-m0)*u0+np.where(abs(F) <= q0, F, 0)+m0*U-psi)
        pi = np.zeros(n)
        row_identity_error = 0.
        for k in np.unique(blocks[S]):
            rows = blocks == k
            R = 2.**k*theta
            gate = np.where(~reject & (abs(F) <= max(q0, M**2*T**-1.5/R**2)), m0, 0)
            deep = K((1-gate)*u2)
            signed_rectangle = np.where(r <= M*theta, rectangle, 0)
            pi[rows] = (theta-kb+beta+deep-signed_rectangle)[rows]
            residual_deep = K((m0-gate)*u2)-signed_rectangle
            rebuilt = omega-beta+np.maximum(first, 0)-residual_deep+remainder
            row_identity_error = max(row_identity_error, np.max(abs((Y-g-pi-rebuilt)[rows])))
        assert row_identity_error < 1e-11
        assert np.all(pi[S] >= theta/4-1e-12)
        test = Y-pi-(1-DELTA)*g
        bad = S & (test <= 0)
        bmass = v[bad]@v[bad]
        middle = S & (r <= t1)
        lost = middle & (mask != 1)
        # Half-turn tests the true even-frequency energy, with no frequency deletion.
        d = n//2
        weights = np.minimum(v*v, np.roll(v*v, -d))
        shift_sum = psi+np.roll(psi, -d)
        spent = np.linalg.norm(shift_sum-shift_sum.mean())**2/(4*(1-DELTA)**2*H**2)
        residual = K(shift_sum)+Y+np.roll(Y, -d)
        assert np.max(abs(residual)) < 1e-12 and weights.sum()-spent <= 2*bmass+1e-10
        centered = psi-psi.mean()
        half_power = abs(rfft(centered))**2
        ac = irfft(half_power, n=n)
        all_costs = (ac[0]+ac)/(2*(1-DELTA)**2*H**2)
        assert abs(all_costs[d]-spent) <= 1e-8
        unitary_power = np.r_[half_power, half_power[-2:0:-1]]/n
        cap = int(T**1.5/G**2)
        head_energy = np.partition(unitary_power, n-cap)[-cap:].sum()
        # Removing any cap modes costs at most four times this energy in (1).
        lower_cost = all_costs[1:].min()-head_energy/((1-DELTA)**2*H**2)
        print(f"M={M} sending={np.count_nonzero(psi)} deleted={np.count_nonzero((a_mask!=0)&~keep)} "
              f"b={bmass:.10g} bad={int(bad.sum())} min_abs_cut={min(abs(test[S])):.8g} "
              f"half_overlap={weights.sum():.9g} half_cost={spent:.9g} "
              f"middle_lost={v[lost]@v[lost]:.9g} positive_debit={np.count_nonzero(beta)} "
              f"rectangle={int(X.sum())} cost_at_largest_overlap={all_costs[best_d]:.9g} "
              f"all_shifts_cost_lower_after_{cap}_modes={lower_cost:.9g} "
              f"deep_donors={np.count_nonzero(u2)} row_identity_err={row_identity_error:.4g} "
              f"row_l2_over_N={np.linalg.norm((Y-g-pi)[S])/N:.9g}", flush=True)


if __name__ == "__main__":
    run()
