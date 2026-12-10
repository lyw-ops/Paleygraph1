"""R341 audit, line A: square control for Theorem W
(research/claude-weighted-stepanov-341.md, sections 4.2 and 5).

Field F_q, q = r^2, r = 5, 7, 11 (q = 25, 49, 121), built as F_r[i]/(i^2 - g)
with g a nonsquare of F_r. d = (q - 1)/2, chi(x) = x^d. Exact arithmetic.

For Y = A = F_r (a clique of size r = sqrt(q)) and rho = 0, 1, 2:
  - the inequality (W) itself (it must fail somewhere, as the subfield is a
    clique of size sqrt(q) > sqrt(q/2) + 1);
  - the hypothesis d + kappa <= char - 1 of Theorem W (must fail);
  - the polynomials f_s (zero, or degree), the Wronskian W (zero or not),
    its degree against (rho+1)(d-rho), and the orders at the points of A
    against the bound of Step 2.
Also a random search over subsets of F_25 and F_49 for violations of (W),
to show the inequality is false at squares beyond the subfield.
"""
import itertools
import json
import random


class Fq:
    def __init__(self, r):
        self.r = r
        self.q = r * r
        g = next(x for x in range(2, r) if pow(x, (r - 1) // 2, r) == r - 1)
        self.g = g
        self.elts = [(a, b) for a in range(r) for b in range(r)]

    def add(self, x, y):
        return ((x[0] + y[0]) % self.r, (x[1] + y[1]) % self.r)

    def sub(self, x, y):
        return ((x[0] - y[0]) % self.r, (x[1] - y[1]) % self.r)

    def mul(self, x, y):
        r = self.r
        return ((x[0] * y[0] + self.g * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)

    def pw(self, x, e):
        res = (1, 0)
        b = x
        while e:
            if e & 1:
                res = self.mul(res, b)
            b = self.mul(b, b)
            e >>= 1
        return res

    def inv(self, x):
        return self.pw(x, self.q - 2)

    def sc(self, k, x):
        return ((k * x[0]) % self.r, (k * x[1]) % self.r)


Z = (0, 0)
ONE = (1, 0)


def padd(F, P, Q):
    n = max(len(P), len(Q))
    P = P + [Z] * (n - len(P))
    Q = Q + [Z] * (n - len(Q))
    return trim([F.add(a, b) for a, b in zip(P, Q)])


def psub(F, P, Q):
    n = max(len(P), len(Q))
    P = P + [Z] * (n - len(P))
    Q = Q + [Z] * (n - len(Q))
    return trim([F.sub(a, b) for a, b in zip(P, Q)])


def pmul(F, P, Q):
    if not P or not Q:
        return []
    out = [Z] * (len(P) + len(Q) - 1)
    for i, a in enumerate(P):
        if a == Z:
            continue
        for j, b in enumerate(Q):
            out[i + j] = F.add(out[i + j], F.mul(a, b))
    return trim(out)


def pder(F, P):
    return trim([F.sc(i, P[i]) for i in range(1, len(P))])


def trim(P):
    P = list(P)
    while P and P[-1] == Z:
        P.pop()
    return P


def binom_mod(n, k, r):
    # Lucas
    res = 1
    while n or k:
        a, b = n % r, k % r
        if b > a:
            return 0
        num = 1
        den = 1
        for t in range(b):
            num = num * (a - t) % r
            den = den * (t + 1) % r
        res = res * num * pow(den, r - 2, r) % r
        n //= r
        k //= r
    return res


def pow_lin(F, y, N):
    # (t - y)^N
    r = F.r
    out = []
    my = F.sub(Z, y)
    for i in range(N + 1):
        c = binom_mod(N, i, r)
        out.append(F.sc(c, F.pw(my, N - i)) if c else Z)
    return trim(out)


def order_at(F, P, x):
    if not P:
        return None
    o = 0
    while True:
        # evaluate
        v = Z
        for c in reversed(P):
            v = F.add(F.mul(v, x), c)
        if v != Z:
            return o
        # divide by (t - x): synthetic division
        n = len(P) - 1
        Qc = [Z] * n
        acc = Z
        for i in range(n, 0, -1):
            acc = F.add(F.mul(acc, x), P[i])
            Qc[i - 1] = acc
        P = trim(Qc)
        o += 1


def instance(F, Y, X, rho):
    d = (F.q - 1) // 2
    n = len(Y)
    kappa = n - 1 - rho
    N = d + kappa
    fs = []
    for s in range(rho + 1):
        f = []
        for y in Y:
            w = ONE
            for z in Y:
                if z != y:
                    w = F.mul(w, F.sub(y, z))
            c = F.mul(F.pw(y, s), F.inv(w))
            f = padd(F, f, pmul(F, [c], pow_lin(F, y, N)))
        if s == rho:
            f = psub(F, f, [F.sc((-1) ** kappa % F.r, ONE)])
        fs.append(f)
    D = [[f] for f in fs]
    for s in range(rho + 1):
        for j in range(1, rho + 1):
            D[s].append(pder(F, D[s][-1]))
    W = []
    for perm in itertools.permutations(range(rho + 1)):
        inv = sum(1 for i in range(rho + 1) for j in range(i + 1, rho + 1) if perm[i] > perm[j])
        t = [ONE]
        for s in range(rho + 1):
            t = pmul(F, t, D[s][perm[s]])
        W = psub(F, W, t) if inv % 2 else padd(F, W, t)
    Yset = set(Y)
    lhs = 0
    orders_ok = True
    for x in X:
        delta = sum(1 for y in Y if y != x and F.pw(F.sub(x, y), d) != ONE)
        tau = 0 if x in Yset else 1
        r = max(0, rho + 1 - delta)
        pred = r * max(0, kappa + tau - rho - 1 + r)
        lhs += pred
        o = order_at(F, W, x)
        if o is not None and o < pred:
            orders_ok = False
    return {"q": F.q, "rho": rho, "n": n, "d": d, "kappa": kappa,
            "hypothesis_d_plus_kappa_le_char_minus_1": d + kappa <= F.r - 1,
            "deg_f": [len(f) - 1 if f else None for f in fs],
            "prime_field_degrees_would_be": [d - rho + s for s in range(rho + 1)],
            "W_zero": not W, "deg_W": (len(W) - 1) if W else None,
            "bound_rho1_d_minus_rho": (rho + 1) * (d - rho),
            "lhs_W": lhs, "inequality_W_holds": lhs <= (rho + 1) * (d - rho),
            "orders_ge_step2_bound_where_W_nonzero": orders_ok if W else None}


def ineq_lhs(F, A, rho, d):
    n = len(A)
    kappa = n - 1 - rho
    lhs = 0
    for x in A:
        delta = sum(1 for y in A if y != x and F.pw(F.sub(x, y), d) != ONE)
        r = max(0, rho + 1 - delta)
        lhs += r * max(0, kappa - rho - 1 + r)
    return lhs


def main():
    out = []
    for r in (5, 7, 11):
        F = Fq(r)
        Y = [(a, 0) for a in range(r)]
        for rho in (0, 1, 2):
            out.append({"kind": "subfield", **instance(F, Y, Y, rho)})
    # random subsets of F_25 and F_49: count violations of (W) (inequality only)
    rng = random.Random(341025)
    for r in (5, 7):
        F = Fq(r)
        d = (F.q - 1) // 2
        viol = 0
        tested = 0
        example = None
        for _ in range(3000):
            n = rng.randrange(2, r + 3)
            A = rng.sample(F.elts, n)
            for rho in range(0, n):
                if n - 1 - rho > d:
                    continue
                tested += 1
                if ineq_lhs(F, A, rho, d) > (rho + 1) * (d - rho):
                    viol += 1
                    if example is None:
                        example = {"A": A, "rho": rho}
        out.append({"kind": "random_square_subsets", "q": F.q, "instances": tested,
                    "violations_of_W": viol, "first_example": example})
    for row in out:
        print(json.dumps(row, sort_keys=True))


if __name__ == "__main__":
    main()
