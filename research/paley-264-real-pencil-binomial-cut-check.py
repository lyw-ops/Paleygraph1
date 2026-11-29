"""Binary64 checks of the R264 identities on prime and Walsh cell trajectories."""
import json
from math import comb, isqrt, log, sqrt

import numpy as np


def prime_matrix(p):
    n = (p - 1) // 2
    assert p % 4 == 1 and all(p % i for i in range(2, isqrt(p) + 1))
    generator = next(g for g in range(2, p)
                     if len({pow(g, k, p) for k in range(p - 1)}) == p - 1)
    squares = {i * i % p for i in range(1, p)}
    symbol = np.array([0 if k == 0 else 1 if (1 - pow(generator, 2*k, p)) % p in squares
                       else -1 for k in range(n)])
    np.testing.assert_array_equal(symbol[1:], symbol[:0:-1])
    col = np.fft.ifft(symbol).real
    rows = np.arange(n)
    return col[(rows[:, None] - rows) % n], np.ones(n)


def walsh_cells(q):
    # Orthonormal cells from the audited R262 five-cell representation.
    n = 2*q*q
    size_root = np.sqrt([1, q-1, q, n//2-q, n//2-q])
    j = size_root / sqrt(n)
    axis = np.array([1, 1, 0, 0, 0])
    e = np.eye(5)[0]
    V = size_root * (axis - q/n) / sqrt(q*(1-q/n))
    U = size_root * (e - axis/q) / sqrt(1-1/q)
    W = np.array([0, 0, 0, 1, -1]) / sqrt(2)
    K = np.eye(5) - np.outer(j, j) - 2*np.outer(V, V) - np.outer(U-W, U-W)
    return K, size_root


def check(kind, order, eta):
    if kind == "prime":
        K, size_root = prime_matrix(order)
        n = (order - 1) // 2
    else:
        K, size_root = walsh_cells(order)
        n = 2 * order**2
    T = round(n**(1/3))
    T += T**3 < n
    assert (T-1)**3 < n <= T**3
    a, l, b, s = isqrt(T), isqrt(T)+1, 4*T, 3*T
    d, m = b-a, b-a-1
    j = size_root / sqrt(n)
    dimension = len(j)
    eye = np.eye(dimension)
    e = eye[0]
    # Householder basis for j-perp, avoiding the artificial full-space zero.
    h = (j + e) / np.linalg.norm(j + e)
    basis = (eye - 2*np.outer(h, h))[:, 1:]
    P = basis @ basis.T
    np.testing.assert_allclose(K@K, P, atol=2e-14)
    x = np.zeros((b+2, dimension))
    phi = np.empty((b+1, dimension))
    z = np.zeros(dimension)
    occupation = np.zeros(dimension)
    width = 2 * size_root / sqrt(n*T)
    width[0] = 2
    for t in range(b+1):
        phi[t] = np.hypot(x[t], 2*e)
        x[t+1] = (x[t] + K@phi[t])/2
        if t < b:
            warm_phi = np.hypot(z, width)
            if t >= l:
                occupation += np.where(z < 0, width**2/(2*(warm_phi+abs(z))), (z+warm_phi)/2)
            z = (z + K@warm_phi)/2
    theta = eta*d/sqrt(n)
    hinge = np.maximum(-x[b]-abs(x[a])-occupation-theta*size_root, 0.)
    hinge[0] = 0.
    H = np.linalg.norm(hinge)
    v = hinge/H if H else np.zeros(dimension)
    mask = hinge > 0
    visits = int(np.any(x[l:b, mask] > 0, axis=1).sum())
    vel = np.diff(x, axis=0)
    speed, incoming, w = basis.T@vel[b], basis.T@vel[s], basis.T@v
    def test(actual, expected):
        np.testing.assert_allclose(actual, expected, atol=2e-9, rtol=2e-10)

    D = theta*(size_root@v)
    Cv = occupation@v
    prefix = (x[l]+abs(x[a]))@v
    Z = D+Cv+prefix
    drift = np.sum((vel[l:b]-vel[b])@v)
    test(H, -m*(speed@w)-Z-drift)
    sign = np.where(x[b] > 0, 1., -1.)
    sign[0] = 1.
    slope = sign.copy()
    slope[0] = x[b, 0]/phi[b, 0]
    k = basis.T@K@basis
    S = basis.T@(slope[:, None]*basis)
    C = k@S
    N = np.eye(dimension-1)-C
    A = (np.eye(dimension-1)+C)/2
    power = np.linalg.matrix_power(A, T)
    pencil = (k-S)@k@(k-S)
    test(pencil, k@N@N)
    test(pencil@k, N.T@N.T)
    vals, vecs = np.linalg.eigh(pencil)
    Q = K + np.outer(j, j)
    binary = Q - 2*np.diag(sign) + sign[:, None]*Q*sign
    delta_rank = np.linalg.matrix_rank(basis@pencil@basis.T-binary, tol=1e-10)
    assert delta_rank <= 11
    bv, bb = np.linalg.eigh(binary)
    logT = log(2+T)
    tau, rho = logT/sqrt(T), T**-2/logT**2

    def proj(cut):
        U = vecs[:, abs(vals) <= cut]
        return U@U.T

    outer, inner = proj(tau), proj(rho)
    F = k@outer@k
    obs = basis.T@(slope*j)
    mean = j@phi[b]/2
    test(speed, N.T@(basis.T@K@phi[b])/2-mean*obs)
    test(mean**2, 1-x[b]@vel[b]-vel[b]@vel[b])
    test(np.eye(dimension-1)-C.T@C,
         (1-slope[0]**2)*np.outer(basis[0], basis[0])+np.outer(obs, obs))
    r = (phi[s:b+1]-phi[b]-(x[s:b+1]-x[b])*slope)/2
    Y = np.zeros(dimension-1)
    for step in np.diff(r, axis=0):
        Y = A@Y+basis.T@(K@step)
    test(speed, power@incoming+Y)
    if kind == "prime":
        column = F@incoming
        direct = np.zeros_like(column)
        for i in range(T+1):
            direct += (comb(T, i)/2**T)*column
            column = C@column
        test(direct, power@F@incoming)
    else:
        assert visits == 0 and mask.sum() == 1 and mask[1]

    outer_error = -m*((power@incoming)@w-(power@F@incoming)@(outer@w))
    def binom_max(r):
        return comb(r, r//2)/2**r

    derivative_bound = 4*binom_max(T//2)*binom_max(T-T//2)
    assert abs(outer_error) <= 2*m*derivative_bound*np.linalg.norm(incoming)*np.linalg.norm(w)/tau+2e-9
    inner_test = inner@w
    inner_score = -m*(speed@inner_test)
    mean_score = m*mean*(obs@inner_test)
    remainder = -m/2*((basis.T@K@phi[b])@(N@inner_test))
    test(inner_score, mean_score+remainder)
    assert abs(remainder) <= 1.5*m*np.linalg.norm(phi[b])*sqrt(rho)*np.linalg.norm(inner_test)+2e-9
    annulus = -m*(power@F@incoming)@((outer-inner)@w)
    outer_activity = -m*Y@(w-inner_test)
    lost = -m*((power@incoming)@(w-inner_test)-(power@F@incoming)@((outer-inner)@w))
    test(H, annulus+inner_score+outer_activity+lost-Z-drift)
    binary_low = bb[:, abs(bv) <= rho]
    test_binary = basis.T@(binary_low@(binary_low.T@(P@v)))
    binary_inner = -m*(power@F@incoming)@test_binary
    unit = T**.25
    fields = dict(D=D, C_v=Cv, prefix=prefix, Z=Z, E_v=drift, H=H,
                  true_inner=inner_score, inner_mean=mean_score, inner_remainder=remainder,
                  homogeneous_inner=-m*(power@F@incoming)@inner_test,
                  binary_inner=binary_inner, annulus=annulus,
                  complementary_activity=outer_activity, annulus_cut_error=lost)
    def rounded(value):
        value = round(float(value), 8)
        return value if value else 0.
    return dict(kind=kind, order=order, eta=eta, T=T, visits=visits,
                energy_over_sqrtT=rounded((x[b]@x[b])/sqrt(T)),
                rank_difference=int(delta_rank), inner_rank=int((abs(vals)<=rho).sum()),
                min_abs_lambda_times_T3=rounded(min(abs(vals))*T**3),
                binary_inner_test_norm=rounded(np.linalg.norm(test_binary)),
                over_T14={key: rounded(value/unit) for key, value in fields.items()})


if __name__ == "__main__":
    for p, eta in [(13, .005), (53, .21), (97, .005), (389, .005)]:
        print(json.dumps(check("prime", p, eta), sort_keys=True))
    for q in (256, 4096, 65536):
        print(json.dumps(check("walsh", q, .1), sort_keys=True))
