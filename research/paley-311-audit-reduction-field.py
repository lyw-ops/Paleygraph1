"""Round 311 audit helper: finite fields and the Paley symbol, written from scratch.

No code is imported from the candidate report, from the round-296 control
script or from python/square_control.py.  Elements of F_(p^e) are integers in
[0, p^e) read as base-p digit strings (low digit = constant coefficient).  The
field is F_p[x]/(f) with f a monic polynomial for which x has multiplicative
order p^e-1.  An element of that order can only exist if the quotient ring has
p^e-1 units, so f is irreducible and x is a generator; no separate
irreducibility test is needed.
"""


def factor_prime_power(q):
    """Return (p, e) with q = p^e, p prime, or raise ValueError."""
    p = 2
    while p * p <= q:
        if q % p == 0:
            e, rest = 0, q
            while rest % p == 0:
                rest //= p
                e += 1
            if rest != 1:
                raise ValueError(f"{q} is not a prime power")
            return p, e
        p += 1
    return q, 1


def prime_divisors(value):
    out, d = [], 2
    while d * d <= value:
        if value % d == 0:
            out.append(d)
            while value % d == 0:
                value //= d
        d += 1
    if value > 1:
        out.append(value)
    return out


def _digits(value, p, e):
    out = []
    for _ in range(e):
        out.append(value % p)
        value //= p
    return out


def _undigits(digits, p):
    value = 0
    for c in reversed(digits):
        value = value * p + c
    return value


def power_table(q):
    """Return (p, e, low, exp) where exp[a] encodes x^a for 0 <= a < q-1.

    low holds the low coefficients f_0..f_(e-1) of the chosen monic f.
    For e == 1 the field is Z/p and a primitive root g replaces x.
    """
    p, e = factor_prime_power(q)
    if e == 1:
        primes = prime_divisors(p - 1)
        g = 2
        while any(pow(g, (p - 1) // ell, p) == 1 for ell in primes):
            g += 1
        exp = [1] * (p - 1)
        for a in range(1, p - 1):
            exp[a] = exp[a - 1] * g % p
        return p, 1, [g], exp
    shift = p ** (e - 1)
    for code in range(q):
        low = _digits(code, p, e)
        if low[0] == 0:
            continue
        # x * (c_0..c_(e-1)) = (0, c_0, .., c_(e-2)) - c_(e-1) * low
        cur = [0] * e
        cur[0] = 1
        exp = []
        ok = True
        for a in range(q - 1):
            exp.append(_undigits(cur, p))
            top = cur[e - 1]
            nxt = [0] * e
            nxt[0] = (-top * low[0]) % p
            for i in range(1, e):
                nxt[i] = (cur[i - 1] - top * low[i]) % p
            cur = nxt
            if a < q - 2 and cur[0] == 1 and not any(cur[1:]):
                ok = False
                break
        if ok and cur[0] == 1 and not any(cur[1:]):
            if len(set(exp)) == q - 1:
                return p, e, low, exp
    raise ArithmeticError("no primitive polynomial found")


def one_minus(value, p, e):
    """Encode 1 - value in F_(p^e)."""
    digits = _digits(value, p, e)
    digits = [(-c) % p for c in digits]
    digits[0] = (digits[0] + 1) % p
    return _undigits(digits, p)


def full_sequence(q):
    """Return P with P[a] = chi(1 - g^a) for a in Z/(q-1); chi is the quadratic character.

    chi(0) = 0, so P[0] = 0.  Also return the tables (p, e, exp, log).
    """
    p, e, _low, exp = power_table(q)
    log = {value: a for a, value in enumerate(exp)}
    seq = [0] * (q - 1)
    for a in range(q - 1):
        w = one_minus(exp[a], p, e)
        if w != 0:
            seq[a] = 1 if log[w] % 2 == 0 else -1
    return seq, (p, e, exp, log)


def paley_symbol(q):
    """Ordinary symbol s(h) = chi(1 - g^(2h)), h in Z/n, n = (q-1)/2."""
    if q % 4 != 1:
        raise ValueError("need q = 1 mod 4")
    seq, tables = full_sequence(q)
    return seq[::2], seq, tables


def window(n):
    T = 1
    while T ** 3 < n:
        T += 1
    return T
