"""Round 311 screen: one-sided cold energy on ordinary and reversed controls.

Binary64 diagnostics only. Nothing here is a proof.

Objects. q = 1 mod 4 an odd prime power, n = (q-1)/2, H the squares of F_q^*
in cyclic order u_j = g^(2j). The genuine symbol is s(j) = chi_q(1 - u_j),
s(0) = 0. K is the Fourier multiplier with symbol s on the cyclic group of
order n: K f = irfft(s * rfft(f)). Any symmetric symbol with s(0) = 0 and other
values +1 or -1 gives a real symmetric K with K1 = 0 and K^2 = I - J. The
reversed operator is the symbol with every sign flipped.

Cold orbit. x_0 = 0, x_{t+1} = (x_t + K phi_t)/2, phi_t(0) = sqrt(4 + x_t(0)^2),
phi_t(i) = |x_t(i)| for i != 0, T = ceil(n^(1/3)), b = 4T.

Readouts at time b. E_b = ||x_b||^2; N_b and P_b are the squared counting norms
over i != 0 of the negative and positive parts of x_b, so
E_b = N_b + P_b + x_b(0)^2.

An operator is described by a JSON spec:
  {"base": {"kind": "prime", "q": p} or {"kind": "square", "r": r},
   "side": 1 or -1,
   "mods": [ ... ]}
The symbol is side * genuine symbol, then the modifications in order:
  {"op": "plant", "d": d, "sign": e}       set e on every nonzero multiple of n/d
  {"op": "defect", "d": d, "count": k, "seed": z}
                                           negate k random symmetric pairs of
                                           the subgroup of order d
  {"op": "interval", "L": L, "sign": e}    set e on every h with 0 < |h| <= L
  {"op": "band", "d": d, "j": j, "sign": e} set e on every nonzero h = u + c with
                                           u a multiple of n/d and |c| <= j
  {"op": "flip", "pairs": [h, ...]}        negate the symbol at h and n-h
  {"op": "randflip", "count": k, "seed": z} negate k random symmetric pairs
Every modified symbol is an artificial reflection, not the Paley operator of
any field.

Subcommands: selfcheck, row, table, planted, threshold, shapes, budget,
bands, search, structure, replay. Every saved row carries its spec; `replay FILE` recomputes
each row from the spec and compares the stored numbers.
"""
import argparse
import json
import multiprocessing
import sys
import time
from math import isqrt, sqrt
from pathlib import Path

import numpy as np
from scipy.fft import irfft, rfft

ROOT = Path(__file__).resolve().parents[1]


# ---------------------------------------------------------------- arithmetic

def is_prime(x):
    if x < 2:
        return False
    if x % 2 == 0:
        return x == 2
    k = 3
    while k * k <= x:
        if x % k == 0:
            return False
        k += 2
    return True


def prime_factors(x):
    out, k = [], 2
    while k * k <= x:
        if x % k == 0:
            out.append(k)
            while x % k == 0:
                x //= k
        k += 1
    if x > 1:
        out.append(x)
    return out


def divisors(x):
    small = [k for k in range(1, isqrt(x) + 1) if x % k == 0]
    return sorted(set(small + [x // k for k in small]))


def window(n):
    """T = ceil(n^(1/3)) in exact integer arithmetic."""
    T = round(n ** (1 / 3))
    while T ** 3 < n:
        T += 1
    while (T - 1) ** 3 >= n:
        T -= 1
    return T


def geometric(g, count, mod):
    """g^0, ..., g^(count-1) mod `mod`, by doubling."""
    assert mod < 2 ** 31
    out = np.ones(count, dtype=np.int64)
    k, gk = 1, g % mod
    while k < count:
        take = min(k, count - k)
        out[k:k + take] = out[:take] * gk % mod
        gk = gk * gk % mod
        k *= 2
    return out


def prime_symbol(p):
    """s(j) = chi_p(1 - g^(2j)) for the least primitive root g of the prime p = 1 mod 4."""
    assert p % 4 == 1 and is_prime(p)
    n = (p - 1) // 2
    factors = prime_factors(p - 1)
    g = next(g for g in range(2, p) if all(pow(g, (p - 1) // l, p) != 1 for l in factors))
    u = geometric(g * g % p, n, p)
    # Quadratic residues from the squares of 1..n, independent of the generator.
    residue = np.zeros(p, dtype=bool)
    base = np.arange(1, n + 1, dtype=np.int64)
    residue[base * base % p] = True
    assert int(residue.sum()) == n
    seen = np.zeros(p, dtype=bool)
    seen[u] = True
    assert np.array_equal(seen, residue), "g^2 does not enumerate the squares"
    symbol = np.where(residue[(1 - u) % p], 1.0, -1.0)
    symbol[0] = 0.0
    return symbol


def square_symbol(r):
    """s(j) = chi_{r^2}(1 - g^(2j)) on the squares of F_{r^2}, r an odd prime.

    F_{r^2} = F_r[w], w^2 = nu a non-residue. chi_{r^2}(z) = chi_r(norm z) and
    norm(a + b w) = a^2 - nu b^2.
    """
    assert r % 2 == 1 and is_prime(r)
    order = r * r - 1
    n = order // 2
    chi = np.zeros(r, dtype=np.int64)
    chi[1:] = -1
    base = np.arange(1, r, dtype=np.int64)
    chi[base * base % r] = 1
    nu = int(np.flatnonzero(chi == -1)[0])

    def mul(x, y):
        return ((x[0] * y[0] + nu * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)

    def power(x, e):
        out = (1, 0)
        while e:
            if e & 1:
                out = mul(out, x)
            x = mul(x, x)
            e >>= 1
        return out

    factors = prime_factors(order)
    gen = next((a, c) for c in range(1, r) for a in range(r)
               if all(power((a, c), order // l) != (1, 0) for l in factors))
    step = mul(gen, gen)
    A = np.ones(n, dtype=np.int64)
    B = np.zeros(n, dtype=np.int64)
    k, gk = 1, step
    while k < n:
        take = min(k, n - k)
        a, c = A[:take], B[:take]
        A[k:k + take] = (a * gk[0] + nu * c * gk[1]) % r
        B[k:k + take] = (a * gk[1] + c * gk[0]) % r
        gk = mul(gk, gk)
        k *= 2
    assert len(np.unique(A * r + B)) == n, "g^2 does not enumerate n distinct elements"
    norm = ((1 - A) ** 2 - nu * B * B) % r
    symbol = chi[norm].astype(float)
    assert symbol[0] == 0.0
    return symbol


def check_symbol(symbol):
    n = len(symbol)
    assert n % 2 == 0
    assert symbol[0] == 0.0
    assert np.all(np.abs(symbol[1:]) == 1.0)
    assert np.array_equal(symbol[1:], symbol[:0:-1])


# ------------------------------------------------------------------ operators

def pair_indices(n, lower):
    """Both members of the symmetric pairs {h, n-h} for h in `lower`."""
    lower = np.asarray(lower, dtype=np.int64)
    return np.unique(np.concatenate([lower, (n - lower) % n]))


def subgroup_lower(n, d):
    """Representatives 0 < h <= n/2 of the nonzero frequencies of the subgroup of order d."""
    assert n % d == 0
    m = n // d
    idx = np.arange(1, d) * m
    return idx[idx <= n // 2]


def build(spec):
    base = spec["base"]
    if base["kind"] == "prime":
        symbol = prime_symbol(base["q"])
    elif base["kind"] == "square":
        symbol = square_symbol(base["r"])
    else:
        raise ValueError(base)
    check_symbol(symbol)
    genuine = symbol.copy()
    side = spec.get("side", 1)
    assert side in (1, -1)
    symbol = side * symbol
    symbol[0] = 0.0
    n = len(symbol)
    for mod in spec.get("mods", []):
        op = mod["op"]
        if op == "plant":
            idx = pair_indices(n, subgroup_lower(n, mod["d"]))
            symbol[idx] = float(mod["sign"])
        elif op == "defect":
            lower = subgroup_lower(n, mod["d"])
            rng = np.random.default_rng(mod["seed"])
            chosen = rng.choice(lower, size=mod["count"], replace=False)
            idx = pair_indices(n, chosen)
            symbol[idx] = -symbol[idx]
        elif op == "interval":
            idx = pair_indices(n, np.arange(1, mod["L"] + 1))
            symbol[idx] = float(mod["sign"])
        elif op == "band":
            m = n // mod["d"]
            assert n % mod["d"] == 0
            idx = (np.arange(mod["d"])[:, None] * m + np.arange(-mod["j"], mod["j"] + 1)[None, :]) % n
            idx = np.unique(idx)
            symbol[idx[idx != 0]] = float(mod["sign"])
        elif op == "flip":
            pairs = np.asarray(mod["pairs"], dtype=np.int64)
            assert len(np.unique(np.minimum(pairs, n - pairs))) == len(pairs)
            idx = pair_indices(n, pairs)
            symbol[idx] = -symbol[idx]
        elif op == "randflip":
            rng = np.random.default_rng(mod["seed"])
            chosen = rng.choice(np.arange(1, n // 2 + 1), size=mod["count"], replace=False)
            idx = pair_indices(n, chosen)
            symbol[idx] = -symbol[idx]
        else:
            raise ValueError(op)
    check_symbol(symbol)
    return symbol, genuine


# ---------------------------------------------------------------------- orbit

def cold_orbit(symbol, record=()):
    """x_b for b = 4T and (E, N, P) at the requested earlier times."""
    n = len(symbol)
    half = symbol[: n // 2 + 1]
    T = window(n)
    b = 4 * T
    x = np.zeros(n)
    kept = {}
    for t in range(b):
        if t in record:
            kept[t] = one_sided(x)
        phi = np.abs(x)
        phi[0] = sqrt(4.0 + x[0] ** 2)
        x = (x + irfft(half * rfft(phi), n=n)) / 2
    return T, b, x, kept


def one_sided(x):
    """E, N, P with N and P over i != 0."""
    rest = x[1:]
    neg = np.minimum(rest, 0.0)
    pos = np.maximum(rest, 0.0)
    return float(x @ x), float(neg @ neg), float(pos @ pos)


def measure(spec, d=None, interval=None):
    """One table row for the operator `spec`.

    d: order of a subgroup of the frequency group; adds comb readouts for the
       sites i = 0 mod d (m = n/d points) and the subgroup mean of the symbol.
    interval: L; adds the readouts on the window of sites |i| <= n/(2L).
    """
    start = time.time()
    symbol, genuine = build(spec)
    n = len(symbol)
    T = window(n)
    T, b, x, kept = cold_orbit(symbol, record=(T, 2 * T, 3 * T))
    E, N, P = one_sided(x)
    row = {"spec": spec, "n": n, "T": T, "b": b, "E_b": E, "N_b": N, "P_b": P,
           "x_b0": float(x[0]), "N_b_over_sqrt_T": N / sqrt(T), "P_b_over_sqrt_T": P / sqrt(T),
           "N_at_T_2T_3T": [kept[t][1] for t in (T, 2 * T, 3 * T)],
           "P_at_T_2T_3T": [kept[t][2] for t in (T, 2 * T, 3 * T)],
           "changed_frequencies": int(np.count_nonzero(symbol != spec.get("side", 1) * genuine)),
           "symbol_sum": float(symbol.sum())}
    impulse = np.zeros(n)
    impulse[0] = 1.0
    column = irfft(symbol[: n // 2 + 1] * rfft(impulse), n=n)
    row["flatness_sqrt_n_max_entry"] = float(sqrt(n) * np.max(np.abs(column)))
    if d:
        m = n // d
        lower = subgroup_lower(n, d)
        idx = pair_indices(n, lower)
        comb = x[::d]
        power = np.abs(rfft(x)) ** 2 / n
        weight = np.where(2 * lower == n, 1.0, 2.0)
        row.update({"d": d, "m": m, "d_over_sqrt_n": d / sqrt(n),
                    "subgroup_mean_symbol": float(symbol[idx].mean()),
                    "genuine_subgroup_mean_symbol": float(genuine[idx].mean()),
                    "comb_mean_times_m": float(comb.sum()),
                    "N_comb": float(np.minimum(comb[1:], 0.0) @ np.minimum(comb[1:], 0.0)),
                    "P_comb": float(np.maximum(comb[1:], 0.0) @ np.maximum(comb[1:], 0.0)),
                    "E_sub": float((power[lower] * weight).sum())})
    if interval:
        w = max(1, n // (2 * interval))
        near = np.concatenate([x[1:w + 1], x[n - w:]])
        row.update({"L": interval, "two_L_over_sqrt_n": 2 * interval / sqrt(n), "window_half_width": w,
                    "window_sum": float(near.sum() + x[0]),
                    "N_window": float(np.minimum(near, 0.0) @ np.minimum(near, 0.0)),
                    "P_window": float(np.maximum(near, 0.0) @ np.maximum(near, 0.0))})
    row["seconds"] = round(time.time() - start, 2)
    return row


def emit(row):
    print(json.dumps(row), flush=True)


# -------------------------------------------------------------------- finders

def next_prime_1mod4(lower):
    p = lower + ((1 - lower) % 4)
    while not is_prime(p):
        p += 4
    return p


def find_prime_with_divisor(target_n, ratio):
    """A prime p = 1 mod 4 with n = (p-1)/2 = d*m, d nearest to ratio*sqrt(target_n), n near target_n."""
    d0 = max(2, round(ratio * sqrt(target_n)))
    for spread in range(0, 400):
        for d in sorted({d0 + spread, max(2, d0 - spread)}):
            m0 = round(target_n / d)
            for shift in range(0, 60):
                for m in sorted({m0 + shift, max(2, m0 - shift)}):
                    n = d * m
                    if n % 2 == 0 and is_prime(2 * n + 1):
                        return 2 * n + 1, d, m
    raise ValueError((target_n, ratio))


# ---------------------------------------------------------------- subcommands

def cmd_selfcheck(args):
    """Independent checks of the symbol constructions and of the readouts."""
    sys.path.insert(0, str(ROOT / "python"))
    out = {"case": "selfcheck"}
    # Brute force chi(1-u) by Euler's criterion at small primes.
    worst = 0
    for p in (13, 29, 101, 173, 10009):
        symbol = prime_symbol(p)
        check_symbol(symbol)
        n = (p - 1) // 2
        g = next(g for g in range(2, p) if all(pow(g, (p - 1) // l, p) != 1 for l in prime_factors(p - 1)))
        for j in range(1, n):
            u = pow(g, 2 * j, p)
            euler = pow((1 - u) % p, n, p)
            assert euler in (1, p - 1)
            worst += int((1.0 if euler == 1 else -1.0) != symbol[j])
        assert symbol.sum() == -1.0
    out["prime_brute_force_mismatches"] = worst
    # Square fields: compare with the repository construction and with the invariants.
    from square_control import square_field_sign
    equal = {}
    for r in (7, 11, 103):
        mine = square_symbol(r)
        check_symbol(mine)
        theirs = square_field_sign(r).astype(float)
        equal[r] = bool(np.array_equal(mine, theirs))
        assert mine.sum() == -1.0
        n = len(mine)
        sub = pair_indices(n, subgroup_lower(n, r - 1))
        assert np.all(mine[sub] == 1.0), "subfield frequencies are not all +1"
    out["square_equals_repository_construction"] = equal
    # Flatness sqrt(n) max |K e_0| <= sqrt(q/n) for genuine fields.
    flat = {}
    for label, symbol, q in (("prime 100049", prime_symbol(100049), 100049), ("square 103", square_symbol(103), 103 ** 2)):
        n = len(symbol)
        impulse = np.zeros(n)
        impulse[0] = 1.0
        column = irfft(symbol[: n // 2 + 1] * rfft(impulse), n=n)
        flat[label] = [float(sqrt(n) * np.max(np.abs(column))), sqrt(q / n)]
        assert flat[label][0] <= flat[label][1] * (1 + 1e-9)
    out["flatness_and_bound"] = flat
    # Reflection identities through a dense matrix at a small size.
    symbol, _ = build({"base": {"kind": "prime", "q": 173}, "side": -1, "mods": [{"op": "randflip", "count": 5, "seed": 1}]})
    n = len(symbol)
    Kmat = np.array([irfft(symbol[: n // 2 + 1] * rfft(row), n=n) for row in np.eye(n)])
    out["dense_K_symmetry_error"] = float(np.max(np.abs(Kmat - Kmat.T)))
    out["dense_K_square_error"] = float(np.max(np.abs(Kmat @ Kmat - np.eye(n) + 1.0 / n)))
    out["dense_K_one_error"] = float(np.max(np.abs(Kmat @ np.ones(n))))
    # Orbit by dense matrices against the FFT orbit, and E = N + P + x0^2.
    T, b, x, _ = cold_orbit(symbol)
    y = np.zeros(n)
    for _ in range(b):
        phi = np.abs(y)
        phi[0] = sqrt(4 + y[0] ** 2)
        y = (y + Kmat @ phi) / 2
    out["dense_orbit_error"] = float(np.max(np.abs(x - y)))
    E, N, P = one_sided(x)
    out["energy_split_error"] = abs(E - N - P - float(x[0]) ** 2)
    # Agreement with the unreviewed round-309 rows at one genuine prime and one square.
    row = measure({"base": {"kind": "square", "r": 103}, "side": 1, "mods": []}, d=102)
    out["square_103_E_b"] = row["E_b"]
    out["square_103_E_sub"] = row["E_sub"]
    emit(out)


def cmd_row(args):
    emit(measure(json.loads(args.spec), d=args.d, interval=args.interval))


def cmd_table(args):
    """Genuine primes and squares, ordinary and reversed."""
    for r in args.square:
        for side in (1, -1):
            row = measure({"base": {"kind": "square", "r": r}, "side": side, "mods": []}, d=r - 1)
            row["case"] = "square ordinary" if side == 1 else "square reversed"
            emit(row)
    primes = list(args.prime)
    for target in args.target_n:
        p = 2 * target + 1
        for _ in range(args.count):
            p = next_prime_1mod4(p + 1)
            primes.append(p)
    for p in primes:
        for side in (1, -1):
            row = measure({"base": {"kind": "prime", "q": p}, "side": side, "mods": []})
            row["case"] = "prime ordinary" if side == 1 else "prime reversed"
            emit(row)


def cmd_planted(args):
    """Primes with one coherent subgroup of either sign."""
    for target in args.target_n:
        for ratio in args.ratios:
            p, d, m = find_prime_with_divisor(target, ratio)
            base = {"kind": "prime", "q": p}
            if not args.skip_genuine:
                row = measure({"base": base, "side": 1, "mods": []}, d=d)
                row["case"] = "prime ordinary"
                emit(row)
            for sign in args.sign:
                row = measure({"base": base, "side": 1, "mods": [{"op": "plant", "d": d, "sign": sign}]}, d=d)
                row["case"] = "planted +1" if sign == 1 else "planted -1"
                emit(row)


def saturation_model(n, T, d, lam):
    """Heuristic comb-mean model of the round-309 note for a subgroup of symbol mean lam.

    m*y_{t+1} = ((1+|lam|)/2) m*y_t + |lam| (1 - m/sqrt n), y_0 = 0, sign of lam.
    Returns m*|y_b| and the comb energy m*y_b^2.
    """
    m = n // d
    b = 4 * T
    lam = abs(lam)
    slope = max(0.0, 1 - m / sqrt(n))
    if lam >= 1:
        my = b * slope
    else:
        my = 2 * lam / (1 - lam) * slope * (1 - ((1 + lam) / 2) ** b)
    return my, my * my / m


def cmd_threshold(args):
    """Planted negative subgroup with k random defect pairs."""
    p, d, m = find_prime_with_divisor(args.target_n, args.ratio)
    base = {"kind": "prime", "q": p}
    n = d * m
    T = window(n)
    if not args.skip_genuine:
        row = measure({"base": base, "side": 1, "mods": []}, d=d)
        row["case"] = "prime ordinary"
        emit(row)
    pairs = len(subgroup_lower(n, d))
    for count in args.defects:
        if count > pairs:
            continue
        for seed in args.seeds if count else args.seeds[:1]:
            mods = [{"op": "plant", "d": d, "sign": -1}]
            if count:
                mods.append({"op": "defect", "d": d, "count": count, "seed": seed})
            row = measure({"base": base, "side": 1, "mods": mods}, d=d)
            lam = row["subgroup_mean_symbol"]
            my, energy = saturation_model(n, T, d, lam)
            row.update({"case": "planted -1 with defects", "defect_pairs": count, "seed": seed if count else None,
                        "subgroup_pairs": pairs, "one_minus_abs_lambda": 1 - abs(lam),
                        "one_minus_abs_lambda_times_T": (1 - abs(lam)) * T,
                        "model_comb_mean_times_m": -my, "model_comb_energy": energy})
            emit(row)


def cmd_shapes(args):
    """Sets that are not subgroups, forced to one sign: frequency intervals and random pairs."""
    for p in list(args.p) + [next_prime_1mod4(2 * target + 2) for target in args.target_n]:
        base = {"kind": "prime", "q": p}
        n = (p - 1) // 2
        if not args.skip_genuine:
            row = measure({"base": base, "side": 1, "mods": []})
            row["case"] = "prime ordinary"
            emit(row)
        for ratio in args.ratios:
            L = max(1, round(ratio * sqrt(n) / 2))
            for sign in args.sign:
                row = measure({"base": base, "side": 1, "mods": [{"op": "interval", "L": L, "sign": sign}]}, interval=L)
                row["case"] = "interval +1" if sign == 1 else "interval -1"
                emit(row)
                if args.random and sign == -1:
                    count = row["changed_frequencies"] // 2
                    for seed in args.seeds:
                        other = measure({"base": base, "side": 1, "mods": [{"op": "randflip", "count": count, "seed": seed}]})
                        other["case"] = "random flips"
                        other["matched_to_L"] = L
                        emit(other)


def cmd_budget(args):
    """Equal-cost competitors on one prime: planted -1 subgroups, intervals, random flips.

    Cost is the number of symmetric frequency pairs whose sign differs from the
    genuine symbol. For each divisor d of n with lo <= d/sqrt(n) <= hi the row
    of the planted -1 subgroup is followed by the -1 interval 0 < |h| <= L with
    the largest L of the same cost and by random flips of the same cost.
    """
    p = args.p
    base = {"kind": "prime", "q": p}
    genuine = prime_symbol(p)
    n = len(genuine)
    row = measure({"base": base, "side": 1, "mods": []})
    row["case"] = "prime ordinary"
    emit(row)
    plus = np.cumsum(genuine[1: n // 2 + 1] == 1.0)       # plus[L-1] = pairs h <= L with s(h) = +1
    for d in divisors(n):
        if not args.lo <= d / sqrt(n) <= args.hi:
            continue
        row = measure({"base": base, "side": 1, "mods": [{"op": "plant", "d": d, "sign": -1}]}, d=d)
        cost = int(np.count_nonzero(genuine[subgroup_lower(n, d)] == 1.0))
        row.update({"case": "planted -1", "cost_pairs": cost})
        emit(row)
        L = int(np.flatnonzero(plus == cost)[-1]) + 1
        other = measure({"base": base, "side": 1, "mods": [{"op": "interval", "L": L, "sign": -1}]}, interval=L)
        other.update({"case": "interval -1", "cost_pairs": cost, "matched_to_d": d})
        emit(other)
        for seed in args.seeds:
            other = measure({"base": base, "side": 1, "mods": [{"op": "randflip", "count": cost, "seed": seed}]})
            other.update({"case": "random flips", "cost_pairs": cost, "matched_to_d": d, "seed": seed})
            emit(other)


def cmd_bands(args):
    """A subgroup of order d thickened by |c| <= j, forced to -1 (difference set of U + {0..j})."""
    base = {"kind": "prime", "q": args.p}
    genuine = prime_symbol(args.p)
    n = len(genuine)
    for d in args.d:
        for j in args.j:
            spec = {"base": base, "side": 1, "mods": [{"op": "band", "d": d, "j": j, "sign": args.sign}]}
            row = measure(spec, d=d)
            row.update({"case": "band -1" if args.sign == -1 else "band +1", "j": j,
                        "cost_pairs": row["changed_frequencies"] // 2,
                        "forced_frequencies": d * (2 * j + 1) - 1,
                        "set_size_over_sqrt_n": d * (j + 1) / sqrt(n)})
            emit(row)


# --------------------------------------------------------------------- search

def _batch_N(job):
    """N_b, P_b, E_b for the current symbol with one extra pair flipped, for a batch of pairs."""
    half, n, b, hs = job
    halves = np.repeat(half[None, :], len(hs), axis=0)
    halves[np.arange(len(hs)), hs] *= -1.0
    x = np.zeros((len(hs), n))
    for _ in range(b):
        phi = np.abs(x)
        phi[:, 0] = np.sqrt(4.0 + x[:, 0] ** 2)
        x = (x + irfft(halves * rfft(phi, axis=1), n=n, axis=1)) / 2
    rest = x[:, 1:]
    neg = np.minimum(rest, 0.0)
    pos = np.maximum(rest, 0.0)
    return np.stack([np.einsum("ij,ij->i", neg, neg), np.einsum("ij,ij->i", pos, pos),
                     np.einsum("ij,ij->i", x, x)], axis=1)


def evaluate_flips(pool, half, n, b, hs, chunk):
    jobs = [(half, n, b, hs[k:k + chunk]) for k in range(0, len(hs), chunk)]
    if pool is None:
        parts = [_batch_N(job) for job in jobs]
    else:
        parts = pool.map(_batch_N, jobs)
    return np.concatenate(parts, axis=0)


def gradient(symbol):
    """dN_b/ds for each symmetric pair 1 <= h <= n/2 by the adjoint orbit.

    The orbit map is piecewise smooth; this is the derivative on the current piece.
    """
    n = len(symbol)
    half = symbol[: n // 2 + 1]
    T = window(n)
    b = 4 * T
    x = np.zeros(n)
    phis, slopes = [], []
    for _ in range(b):
        phi = np.abs(x)
        phi[0] = sqrt(4.0 + x[0] ** 2)
        slope = np.sign(x)
        slope[0] = x[0] / phi[0]
        phis.append(rfft(phi))
        slopes.append(slope)
        x = (x + irfft(half * phis[-1], n=n)) / 2
    adj = 2.0 * np.minimum(x, 0.0)
    adj[0] = 0.0
    weight = np.full(n // 2 + 1, 2.0 / n)
    weight[n // 2] = 1.0 / n
    grad = np.zeros(n // 2 + 1)
    for t in range(b - 1, -1, -1):
        A = rfft(adj)
        grad += 0.5 * weight * (np.conj(A) * phis[t]).real
        adj = (adj + slopes[t] * irfft(half * A, n=n)) / 2
    grad[0] = 0.0
    return grad, x


def cmd_search(args):
    """Greedy search over symmetric sign flips for the largest N_b.

    Rule. State: the genuine symbol of the prime with a set F of flipped pairs.
    One step evaluates N_b exactly (full cold orbit to b) for the candidates,
    each being the current symbol with one more pair flipped, and adds the
    candidate with the largest N_b to F, also when N_b decreases. Ties go to
    the smallest h. Candidates: every pair not in F (mode exhaustive), or the
    `top` pairs not in F with the largest first-order gain -2 s(h) dN_b/ds(h)
    from the adjoint orbit (mode screened). Mode batch is a cheaper variant
    for large budgets, described where it is implemented.
    """
    p = args.p
    base = {"kind": "prime", "q": p}
    start_mods = json.loads(args.start) if args.start else []
    symbol, genuine = build({"base": base, "side": 1, "mods": start_mods})
    n = len(symbol)
    T = window(n)
    b = 4 * T
    flipped = []
    pool = multiprocessing.get_context("fork").Pool(args.workers) if args.workers > 1 and args.mode != "batch" else None
    E, N, P = one_sided(cold_orbit(symbol)[2])
    emit({"case": "search start", "p": p, "n": n, "T": T, "mode": args.mode, "top": args.top,
          "start_mods": start_mods, "k": 0, "N_b": N, "P_b": P, "E_b": E,
          "spec": {"base": base, "side": 1, "mods": start_mods}})
    if args.mode == "batch":
        # Rule: each round flips at once the `batch` pairs not in F with the largest
        # first-order gain -2 s(h) dN_b/ds(h); the result is evaluated by one exact orbit
        # and kept whatever its N_b.
        k = 0
        while k < args.budget:
            tick = time.time()
            half = symbol[: n // 2 + 1].copy()
            grad, _ = gradient(symbol)
            score = -2.0 * half * grad
            score[0] = -np.inf
            score[flipped] = -np.inf
            chosen = [int(h) for h in np.argsort(-score, kind="stable")[: min(args.batch, args.budget - k)]]
            predicted = float(score[chosen].sum())
            idx = pair_indices(n, chosen)
            symbol[idx] = -symbol[idx]
            flipped.extend(chosen)
            k = len(flipped)
            before = N
            E, N, P = one_sided(cold_orbit(symbol)[2])
            emit({"case": "search step", "p": p, "n": n, "T": T, "mode": "batch", "top": args.batch, "k": k,
                  "N_b": N, "P_b": P, "E_b": E, "gain": N - before, "first_order_gain": predicted,
                  "seconds": round(time.time() - tick, 2),
                  "spec": {"base": base, "side": 1, "mods": start_mods + [{"op": "flip", "pairs": list(flipped)}]}})
        return
    for k in range(1, args.budget + 1):
        tick = time.time()
        half = symbol[: n // 2 + 1].copy()
        grad, _ = gradient(symbol)
        score = -2.0 * half * grad
        available = np.ones(n // 2 + 1, dtype=bool)
        available[0] = False
        available[flipped] = False
        order = np.argsort(-score, kind="stable")
        order = order[available[order]]
        cands = np.sort(order if args.mode == "exhaustive" else order[: args.top])
        values = evaluate_flips(pool, half, n, b, cands, args.chunk)
        best = int(np.argmax(values[:, 0]))
        h = int(cands[best])
        rank = int(np.flatnonzero(order == h)[0])
        predicted = float(score[h])
        gain = float(values[best, 0] - N)
        old = float(symbol[h])
        symbol[h] = -symbol[h]
        symbol[(n - h) % n] = symbol[h]
        flipped.append(h)
        N, P, E = (float(v) for v in values[best])
        emit({"case": "search step", "p": p, "n": n, "T": T, "mode": args.mode, "top": args.top, "k": k, "h": h,
              "old_sign": old, "N_b": N, "P_b": P, "E_b": E, "gain": gain, "first_order_gain": predicted,
              "first_order_rank": rank, "candidates": int(len(cands)),
              "best_first_order_candidate_N_b": float(values[np.flatnonzero(cands == order[0])[0], 0]),
              "seconds": round(time.time() - tick, 2),
              "spec": {"base": base, "side": 1, "mods": start_mods + [{"op": "flip", "pairs": list(flipped)}]}})
    if pool is not None:
        pool.close()
        pool.join()


def structure(n, genuine, pairs, seed=0, trials=200):
    """Divisor and Fourier structure of a set of flipped pairs."""
    pairs = np.asarray(pairs, dtype=np.int64)
    full = pair_indices(n, pairs)
    size = len(full)
    out = {"flipped_pairs": int(len(pairs)), "flipped_frequencies": int(size),
           "from_plus_to_minus": int(np.count_nonzero(genuine[full] == 1.0)),
           "from_minus_to_plus": int(np.count_nonzero(genuine[full] == -1.0))}
    flipped = genuine.copy()
    flipped[full] = -flipped[full]
    rows = []
    for d in divisors(n):
        if d in (1, n):
            continue
        m = n // d
        inside = int(np.count_nonzero(full % m == 0))
        expected = size * (d - 1) / (n - 1)
        # Hypergeometric standard deviation of the overlap of a random set of the same size.
        frac = (d - 1) / (n - 1)
        sd = sqrt(size * frac * (1 - frac) * (n - 1 - size) / max(1, n - 2))
        sub = np.arange(1, d) * m
        rows.append({"d": d, "overlap": inside, "expected": expected,
                     "z": (inside - expected) / sd if sd > 0 else 0.0,
                     "mean_before": float(genuine[sub].mean()), "mean_after": float(flipped[sub].mean())})
    out["divisors"] = rows
    out["largest_overlap_z"] = max(rows, key=lambda r: r["z"]) if rows else None
    out["most_negative_mean_after"] = min(rows, key=lambda r: r["mean_after"] * sqrt(r["d"] - 1)) if rows else None
    # Fourier transform of the indicator of the flipped set over the sites.
    indicator = np.zeros(n)
    indicator[full] = 1.0
    spectrum = np.abs(rfft(indicator))
    spectrum[0] = 0.0
    site = int(np.argmax(spectrum))
    rng = np.random.default_rng(seed)
    null = []
    energy_null = []

    def additive_energy(ind):
        conv = irfft(np.abs(rfft(ind)) ** 2, n=n)
        return float(conv @ conv)

    for _ in range(trials):
        chosen = rng.choice(np.arange(1, n // 2), size=len(pairs), replace=False)
        ind = np.zeros(n)
        ind[pair_indices(n, chosen)] = 1.0
        spec = np.abs(rfft(ind))
        spec[0] = 0.0
        null.append(float(spec.max()))
        energy_null.append(additive_energy(ind))
    out["max_fourier_coefficient_over_size"] = float(spectrum[site] / size)
    out["max_fourier_site"] = site
    out["null_max_fourier_over_size_mean_max"] = [float(np.mean(null) / size), float(np.max(null) / size)]
    out["additive_energy_over_null_mean"] = additive_energy(indicator) / float(np.mean(energy_null))
    out["additive_energy_null_max_over_mean"] = float(np.max(energy_null) / np.mean(energy_null))
    # Position structure: smallest and largest h, gaps.
    lower = np.sort(np.minimum(pairs, n - pairs))
    out["lower_representatives_sorted"] = [int(h) for h in lower]
    out["gcd_with_n_histogram"] = {str(int(g)): int(c) for g, c in zip(*np.unique(np.gcd(lower, n), return_counts=True))}
    return out


def cmd_structure(args):
    """Structure report for the flipped set at each requested budget of a saved search."""
    steps = {}
    for line in Path(args.file).read_text().splitlines():
        row = json.loads(line)
        if row.get("case") == "search step":
            steps[row["k"]] = row
    for k in args.budget:
        if k not in steps:
            continue
        row = steps[k]
        _, genuine = build({"base": row["spec"]["base"], "side": 1, "mods": []})
        pairs = row["spec"]["mods"][-1]["pairs"]
        out = structure(row["n"], genuine, pairs)
        out.update({"case": "structure", "p": row["p"], "k": k, "N_b": row["N_b"], "source": Path(args.file).name})
        emit(out)


# --------------------------------------------------------------------- replay

def cmd_replay(args):
    """Recompute every row that carries a spec and compare E_b, N_b, P_b."""
    worst, count = 0.0, 0
    for name in args.files:
        for line in Path(name).read_text().splitlines():
            row = json.loads(line)
            if "spec" not in row or "N_b" not in row:
                continue
            if args.max_n and row["n"] > args.max_n:
                continue
            if args.every > 1 and row.get("case") == "search step" and row["k"] % args.every:
                continue
            symbol, _ = build(row["spec"])
            E, N, P = one_sided(cold_orbit(symbol)[2])
            err = max(abs(E - row["E_b"]), abs(N - row["N_b"]), abs(P - row["P_b"]))
            worst = max(worst, err)
            count += 1
            if err > args.tolerance:
                emit({"case": "replay mismatch", "file": name, "spec": row["spec"], "error": err})
    emit({"case": "replay", "files": args.files, "rows": count, "max_abs_error": worst, "tolerance": args.tolerance})


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("selfcheck").set_defaults(run=cmd_selfcheck)

    q = sub.add_parser("row")
    q.add_argument("--spec", required=True)
    q.add_argument("--d", type=int)
    q.add_argument("--interval", type=int)
    q.set_defaults(run=cmd_row)

    q = sub.add_parser("table")
    q.add_argument("--square", type=int, nargs="*", default=[])
    q.add_argument("--target-n", type=int, nargs="*", default=[])
    q.add_argument("--count", type=int, default=1)
    q.add_argument("--prime", type=int, nargs="*", default=[])
    q.set_defaults(run=cmd_table)

    q = sub.add_parser("planted")
    q.add_argument("--target-n", type=int, nargs="*", default=[])
    q.add_argument("--ratios", type=float, nargs="*", default=[0.7, 0.85, 1.0, 1.1, 1.2, 1.41, 2.0])
    q.add_argument("--sign", type=int, nargs="*", default=[1, -1])
    q.add_argument("--skip-genuine", action="store_true")
    q.set_defaults(run=cmd_planted)

    q = sub.add_parser("threshold")
    q.add_argument("--target-n", type=int, required=True)
    q.add_argument("--ratio", type=float, required=True)
    q.add_argument("--defects", type=int, nargs="*", default=[0, 1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64])
    q.add_argument("--seeds", type=int, nargs="*", default=[311, 312, 313])
    q.add_argument("--skip-genuine", action="store_true")
    q.set_defaults(run=cmd_threshold)

    q = sub.add_parser("shapes")
    q.add_argument("--target-n", type=int, nargs="*", default=[])
    q.add_argument("--ratios", type=float, nargs="*", default=[0.7, 1.0, 1.2, 1.41, 2.0, 2.83, 4.0])
    q.add_argument("--sign", type=int, nargs="*", default=[1, -1])
    q.add_argument("--random", action="store_true")
    q.add_argument("--p", type=int, nargs="*", default=[])
    q.add_argument("--skip-genuine", action="store_true")
    q.add_argument("--seeds", type=int, nargs="*", default=[311, 312, 313])
    q.set_defaults(run=cmd_shapes)

    q = sub.add_parser("budget")
    q.add_argument("--p", type=int, required=True)
    q.add_argument("--lo", type=float, default=0.9)
    q.add_argument("--hi", type=float, default=2.3)
    q.add_argument("--seeds", type=int, nargs="*", default=[311, 312, 313])
    q.set_defaults(run=cmd_budget)

    q = sub.add_parser("bands")
    q.add_argument("--p", type=int, required=True)
    q.add_argument("--d", type=int, nargs="+", required=True)
    q.add_argument("--j", type=int, nargs="+", default=[1])
    q.add_argument("--sign", type=int, default=-1)
    q.set_defaults(run=cmd_bands)

    q = sub.add_parser("search")
    q.add_argument("--p", type=int, required=True)
    q.add_argument("--budget", type=int, required=True)
    q.add_argument("--mode", choices=["exhaustive", "screened", "batch"], default="exhaustive")
    q.add_argument("--batch", type=int, default=8)
    q.add_argument("--top", type=int, default=256)
    q.add_argument("--workers", type=int, default=1)
    q.add_argument("--chunk", type=int, default=64)
    q.add_argument("--start", default="")
    q.set_defaults(run=cmd_search)

    q = sub.add_parser("structure")
    q.add_argument("file")
    q.add_argument("--budget", type=int, nargs="*", default=[])
    q.set_defaults(run=cmd_structure)

    q = sub.add_parser("replay")
    q.add_argument("files", nargs="+")
    q.add_argument("--tolerance", type=float, default=1e-9)
    q.add_argument("--max-n", type=int, default=0)
    q.add_argument("--every", type=int, default=1)
    q.set_defaults(run=cmd_replay)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
