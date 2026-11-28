"""R216 exact controls. Run with the checkout's .venv/bin/python -B."""
from fractions import Fraction
from math import comb, isqrt

from flint import fmpz_mat, fmpz_poly


def semicircle_moment(j):
    return 0 if j % 2 else comb(j, j // 2) // (j // 2 + 1)


def bernstein_expectation(m, square):
    """E of the Bernstein majorant at (V+4)/8, for the indicated hinge."""
    # V=X+Y or V=4-X^2-Y^2 for independent semicircular X,Y.
    power, sign, shift = (2, -1, 8) if square else (1, 1, 4)
    raw = [sign**j * sum(comb(j, i) * semicircle_moment(power*i) *
                          semicircle_moment(power*(j-i)) for i in range(j+1))
           for j in range(m+1)]
    # Scaled moments 8^m E[((V+4)/8)^j].
    moments = [8**(m-j) * sum(comb(j,i)*shift**(j-i)*raw[i] for i in range(j+1))
               for j in range(m+1)]
    weighted = Fraction(0)
    for i in range(m+1):
        v = Fraction(8*i, m) - 4
        hinge = max(0, abs(v)-Fraction(7,5) if square else v*v-Fraction(11,2))
        if hinge:
            moment = sum((-1)**j * comb(m-i, j) * moments[i+j] for j in range(m-i+1))
            assert moment >= 0
            weighted += hinge * comb(m,i) * moment
    return weighted / 8**m


def chars(p):
    assert p >= 3 and all(p % i for i in range(2, isqrt(p)+1))
    chi = [0] + [-1]*(p-1)
    for t in range(1, (p+1)//2):
        chi[t*t % p] = 1
    return chi


def traces(p, chi):
    # Exact additive convolution. chi(t-u)=chi(-1)chi(u-t).
    product = fmpz_poly([chi[t]*chi[t-1] for t in range(p)]) * fmpz_poly(chi)
    return [int((product[u]+product[p+u])*chi[-1]) for u in range(p)]


def max_pairs(q):
    return max(h for h in range(isqrt(q)+1) if 2*h*(2*h+1) <= (q-1)//2)


def psd(matrix):
    # det(t I + matrix) has all roots real. Nonnegative coefficients exclude
    # any positive root, including when zero is itself a root.
    return all(c >= 0 for c in (-matrix).charpoly().coeffs())


def floor_min(H, q):
    h = H.nrows()
    I = fmpz_mat([[int(i == j) for j in range(h)] for i in range(h)])
    lo, hi = 0, 1001
    while hi-lo > 1:
        mid = (lo+hi)//2
        if psd(1000*H - (mid*q)*I):
            lo = mid
        else:
            hi = mid
    return lo


def ceil_cross(A, F):
    # Smallest t (per mille) such that -t A <= 1000 F <= t A.
    assert A.det() > 0 and psd(A)
    lo, hi = -1, 1000
    assert psd(hi*A+1000*F) and psd(hi*A-1000*F)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if psd(mid*A+1000*F) and psd(mid*A-1000*F):
            hi = mid
        else:
            lo = mid
    return hi


def controls(r, square, cases):
    chi = chars(r)
    base = traces(r, chi)
    # Verify the one-variable convolution directly at every used base ratio
    # for small fields. The large prime is cross-checked by the row Gram below.
    if r < 200:
        for u, t in enumerate(base):
            assert t == sum(chi[z]*chi[z-1]*chi[(z-u) % r] for z in range(r))
    T = [2*r-t*t for t in base] if square else base
    q = r*r if square else r
    n = (q-1)//2
    if square:
        d = chi.index(-1)
        rows = [(a,b) for a in range(r) for b in range(r) if chi[(a*a-d*b*b) % r] == -1]
        def sign(a,b):
            return chi[(a*a-d*b*b) % r]
    else:
        assert r % 8 == 1
        rows = [(a,0) for a in range(r) if chi[a] == -1]
        def sign(a,b):
            assert b == 0
            return chi[a % r]
    assert len(rows) == n
    columns = {}

    def bits(x):
        if x not in columns:
            signs = [sign(a-x,b) for a,b in rows]
            assert all(t in (-1,1) for t in signs)
            columns[x] = sum(1 << j for j,t in enumerate(signs) if t == 1)
        return columns[x]

    def g(x,y):
        result = n-2*(bits(x) ^ bits(y)).bit_count()
        if x != y:
            assert 2*result == -2-T[y*pow(x,-1,r) % r]
        else:
            assert result == n
        return result

    pool = [x for x in range(2, (r+1)//2)
            if all(sign(v,0) == 1 for v in (x,x-1,x+1))]
    pool.sort(key=lambda x: (-abs(T[x]+T[-x]), x))
    for label, data in cases:
        if data == 'window':
            X = [1] + pool[:max_pairs(q)-1]
        elif data == 'minus-one':
            X = [1] + pool[:-1]
        elif data == 'full':
            X = [1] + pool
        else:
            X = data
        h = len(X)
        D = X + [(-x) % r for x in X]
        assert len(set(D)) == 2*h and all(sign(x,0) == 1 for x in D)
        local = all(sign(x-y,0) == 1 for i,x in enumerate(D) for y in D[:i])
        assert local == (label != 'root-star')
        if label == 'root-star':
            assert {613,2024} <= set(X) and sign(2024-613,0) == -1
        if local:
            squared = [x*x % r for x in X]
            assert len(set(squared)) == h
            assert all(sign(x-y,0) == 1 for i,x in enumerate(squared) for y in squared[:i])
        A = fmpz_mat([[g(x,y) for y in X] for x in X])
        F = fmpz_mat([[g(x,(-y) % r) for y in X] for x in X])
        assert A == A.transpose() and F == F.transpose()
        for i,x in enumerate(X):
            for j,y in enumerate(X):
                assert g((-x)%r,(-y)%r) == A[i,j] and g((-x)%r,y) == F[i,j]
        rowmax = []
        for s in (1,-1):
            rowvals = [sum(abs(T[u]+s*T[-u]) for j,y in enumerate(X) if j != i
                           for u in [y*pow(x,-1,r) % r]) for i,x in enumerate(X)]
            rowmax.append(max(rowvals))
            if s == 1 and label in ('root-star','sub-window','sub-trim'):
                assert rowvals[0] == sum(abs(T[x]+T[-x]) for x in X[1:])
                if label in ('root-star','sub-trim'):
                    assert rowvals[0] > q
        if label == 'sub-full':
            assert all(sum((A+F)[i,j] for j in range(h)) == 0 for i in range(h))
        if label == 'core' and r == 113:
            for H, low, high in [(A+F,40,64), (A-F,56,80)]:
                assert H.charpoly() == fmpz_poly([-low,1])**2 * fmpz_poly([-high,1])
        in_window = 2*h*(2*h+1) <= n
        assert in_window == (label not in ('sub-full','sub-trim'))
        if in_window:
            assert 16*h*h >= q
        print(q, label, h, *rowmax, floor_min(A+F,q), floor_min(A-F,q), ceil_cross(A,F))


if __name__ == '__main__':
    for m, square, cap in [(512, False, Fraction(61,250)), (128, True, Fraction(489,500))]:
        cost = bernstein_expectation(m, square)
        assert cost < cap
        print('Bernstein', m, 'floor per million', (cost*10**6).__floor__(), 'upper', cap)
    for p,X in [(113,[1,8,52]), (137,[1,8,17])]:
        controls(p, False, [('core',X)])
    controls(12289, False, [('root-star','window')])
    for r in (103,109):
        controls(r, True, [('sub-window','window'), ('sub-trim','minus-one'), ('sub-full','full')])
