"""Independent R201 certificates from dense finite-field differences and a cosine matrix.

Replay with .venv/bin/python -B research/paley-201-audit-check.py.
No archive field implementation, worker Fourier transform or worker LP code is imported.
"""
from fractions import Fraction as Q
from itertools import product

import numpy as np
from flint import arb, ctx, fmpq, fmpz, fq_default_ctx
from scipy.optimize import linprog


QUANT = 10**13
SLACK = Q(1, 10**9)
FIELDS = {
    (5, 2): (.131333, .163333, .110000, .110000),
    (7, 2): (.095888, .129702, .079739, .062075),
    (5, 3): (.072820, .126704, .066664, .058418),
    (41, 1): (.098975, .125370, .098134, .072794),
    (97, 1): (.125904, .130745, .125010, .080428),
    (401, 1): (.139140, .126727, .125723, .072568),
}


def ball(x):
    return arb(fmpq(x.numerator, x.denominator))


def field_graph(p, degree):
    field = fq_default_ctx(p, degree, "z")
    order = p**degree - 1
    primes = [int(f) for f, _ in fmpz(order).factor()]
    for coeff in product(range(p), repeat=degree):
        g = field(list(coeff))
        if not g.is_zero() and all(g**(order//f) != field.one() for f in primes):
            break
    else:
        raise ValueError("primitive element missing")
    n = order//2
    vertices = [g**(2*j) for j in range(n)]
    a = np.array([[int(u != v and (v-u).is_square()) for v in vertices]
                  for u in vertices], dtype=np.int64)
    assert np.array_equal(a, a.T)
    d = (order-4)//4
    assert np.all(a.sum(axis=1) == d)
    residual = n*(a@a)-d*d
    np.fill_diagonal(residual, 0)
    edges = a*residual
    off = (1-a)*residual
    mask = (1-np.eye(n, dtype=np.int64)-a)*n
    ident = np.eye(n, dtype=np.int64)
    sign = 2*a-1+ident
    square = sign@sign
    q = n*2+1
    q_g = 2*square[0]-q*ident[0]
    assert q_g[0] == -3
    assert np.array_equal(16*edges[0],
                          n*(q_g*(1+sign[0])+3*ident[0])+(-8*n-16)*a[0])
    assert np.array_equal(16*off[0],
                          n*(q_g*(1-sign[0])+3*ident[0])+(8*n-16)*(mask[0]//n))
    h_scaled = residual-mask
    after_removing_nontrivial = 8*h_scaled-2*n*square-(n*(7-q)+8)*ident
    assert np.all(after_removing_nontrivial == after_removing_nontrivial[0,0])
    assert sum(h_scaled[0]) == -d*(n-d)-n*n//2
    for matrix in (edges, off, mask):
        assert all(np.array_equal(row, np.roll(matrix[0], i)) for i, row in enumerate(matrix))
    if degree == 2:
        subgroup = [j for j, v in enumerate(vertices) if v**p == v]
        assert len(subgroup) == p-1
        assert sum(mask[0, subgroup]) == 0
        old_pairing = Q(int(sum(residual[0, subgroup])), n)
        star = Q(p*p, 8)+Q(7, 8)+Q(1, n)
        assert old_pairing == star - Q(p*p+1, p+1)
        # The squares are controls, including roots congruent to 1 and 3 mod 4.
    return [[int(x) for x in mat[0]] for mat in (edges, off, mask)]


def project_row(pos, mult, off, mask, kind):
    holes = [j for j, x in enumerate(mask) if x]
    if kind == "free":
        for j in holes:
            pos[j] = Q(0)
        return
    # Retain all but at most two stored inverse-pair coefficients. Solve the
    # one or two independent constraints exactly at the pivot coordinates.
    i = holes[0]
    s0 = sum(mult[j]*pos[j] for j in holes)
    if kind == "two":
        s1 = sum(mult[j]*pos[j]*off[j] for j in holes)
        k = next((k for k in holes if off[k] != off[i]), None)
        if k is not None:
            h = (s0*off[i]-s1)/(off[k]-off[i])
            pos[k] += h/mult[k]
            s0 += h
    pos[i] -= s0/mult[i]


def verify(q, rows, kind):
    edge, off, mask = rows
    n = len(edge)
    N = n//2+1
    mult = [1]+[2]*(N-2)+[1]
    base = [a+b if kind == "one" else a for a,b in zip(edge, off)]
    if kind == "free":
        cols = [[n*int(min(j,n-j) == i) for j in range(n)]
                for i in range(1, N) if mask[i]]
    else:
        cols = [mask] + ([off] if kind == "two" else [])
    phases = [(arb(2*j)/n).cos_pi() for j in range(n)]
    cos = [[phases[(j*k)%n] for j in range(N)] for k in range(N)]
    numeric = np.array([[float(x) for x in line] for line in cos])
    transform = numeric*np.array(mult)
    e = transform @ np.array(base[:N])/(n*q)
    axes = transform @ np.array([c[:N] for c in cols]).T/(n*q)
    primal = linprog([0]*len(cols)+[1], A_ub=np.column_stack((axes,-np.ones(N))),
                     b_ub=-e, bounds=(None,None), method="highs")
    dual = linprog(-e, A_eq=np.vstack((np.ones(N), axes.T)),
                   b_eq=[1]+[0]*len(cols), method="highs-ds")
    assert primal.success and dual.success

    def rounded(x):
        return Q(round(float(x)*QUANT), QUANT)

    candidate = [Q(x) for x in base[:N]]
    for c, value in zip(cols, primal.x[:-1]):
        coef = rounded(value)
        candidate = [a + coef*b for a,b in zip(candidate,c)]
    combined = [ball(u*m)/(n*q) for u,m in zip(candidate,mult)]
    upper = max(sum(z*b for z,b in zip(line, combined)).upper() for line in cos)

    # A nonnegative rational mass gives an exactly PSD inverse cosine series.
    # Comparing our constrained rational position row to this reference in l1
    # bounds the change of EVERY eigenvalue, without computing a dual DFT.
    mass = [max(Q(0), rounded(z)) for z in dual.x]
    total = sum(mass)
    used = [(i,ball(z/total)) for i,z in enumerate(mass) if z]
    reference = [sum(w*cos[i][j] for i,w in used) for j in range(N)]
    pos = [rounded(x) for x in reference]
    pos[0] = Q(1)
    project_row(pos, mult, off[:N], mask[:N], kind)
    assert all(sum(z*m*v for z,m,v in zip(pos, mult, c)) == 0 for c in cols)
    error = sum(m*abs(ball(z)-w) for z,w,m in zip(pos,reference,mult))
    assert error < ball(SLACK)
    lower = sum(z*m*v for z,m,v in zip(pos,mult,base))/(n*q*(1+SLACK))
    assert ball(lower) <= upper and upper-ball(lower) < ball(Q(1,10**8))
    return lower, upper


def main():
    ctx.prec = 160
    for (p,degree), expected in FIELDS.items():
        q = p**degree
        graph = field_graph(p, degree)
        out = []
        for kind, center in zip(("zero","one","two","free"), expected):
            lo, hi = verify(q, graph, kind)
            radius = Q(1,10**6)
            mid = Q(str(center))
            assert mid-radius <= lo and hi <= ball(mid+radius)
            out.append((lo,hi))
        if q in (97,401):
            assert out[3][1] < ball(Q(1,8)) < ball(out[2][0])
        if q in (49,125,41,97,401):
            assert out[3][1] < ball(out[2][0])
        scale = 10**9
        # Report outward integer endpoints, independent of display rounding.
        outer = [(int(lo*scale//1),int((hi*scale).upper().ceil().unique_fmpz()))
                 for lo,hi in out]
        print(q, " ".join(f"[{lo},{hi}]/1e9" for lo,hi in outer), flush=True)


if __name__ == "__main__":
    main()
