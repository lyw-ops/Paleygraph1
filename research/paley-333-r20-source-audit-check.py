"""R333 source audit of research/parallel-rectangle-20.md (R20): finite checks.

Deterministic. Writes JSON lines to stdout only. Replay:

    .venv/bin/python -B research/paley-333-r20-source-audit-check.py \
        | cmp - research/paley-333-r20-source-audit-check.jsonl

All quantities are binary64 (numpy FFT) except the integer counts of
section 2, which are exact. Floats are printed rounded to 6 significant
digits so that the replay does not depend on last-bit FFT differences.
These are finite checks of identities and normalizations at moderate
primes. They do not estimate any asymptotic constant and prove nothing
about large p.
"""

import hashlib
import json
import math
import os

import numpy as np


def emit(row):
    def rnd(v):
        if isinstance(v, float):
            if v == 0.0 or not math.isfinite(v):
                return v
            return float(f"{v:.6g}")
        if isinstance(v, dict):
            return {k: rnd(w) for k, w in v.items()}
        if isinstance(v, (list, tuple)):
            return [rnd(w) for w in v]
        return v

    print(json.dumps(rnd(row), sort_keys=True))


def dev(v):
    """Report a floating deviation; values below 1e-9 are printed as a flag."""
    v = float(v)
    return "below_1e-9" if v < 1e-9 else v


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def prime_1mod4_at_least(n):
    while not (n % 4 == 1 and is_prime(n)):
        n += 1
    return n


def prim_root(p):
    fac = []
    m = p - 1
    d = 2
    while d * d <= m:
        if m % d == 0:
            fac.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        fac.append(m)
    g = 2
    while any(pow(g, (p - 1) // q, p) == 1 for q in fac):
        g += 1
    return g


def field(p):
    g = prim_root(p)
    powers = np.empty(p - 1, dtype=np.int64)
    x = 1
    for a in range(p - 1):
        powers[a] = x
        x = x * g % p
    dlog = np.full(p, -1, dtype=np.int64)
    dlog[powers] = np.arange(p - 1)
    chi = np.zeros(p, dtype=np.int64)
    chi[powers] = np.where(np.arange(p - 1) % 2 == 0, 1, -1)
    return g, powers, dlog, chi


def jacobi_data(p, powers, chi):
    """z_k = J(eta_k, chi)/sqrt(p), eta_k(g^a) = exp(2 pi i k a/(p-1))."""
    v = chi[(1 - powers) % p].astype(float)  # chi(1 - g^a), zero at a = 0
    J = np.fft.ifft(v) * (p - 1)  # sum_a v_a e^{+2 pi i k a/(p-1)}
    return J / math.sqrt(p)


def k_of_j(p, powers, chi):
    """k(j_k) = p^{-1/2} sum_{x in Q} s(x) j_k(x), j_k(g^{2b}) = e^{2 pi i k b/n}."""
    n = (p - 1) // 2
    s = chi[(1 - powers[0::2]) % p].astype(float)
    return (np.fft.ifft(s) * n).real / math.sqrt(p), (np.fft.ifft(s) * n).imag


# ---------------------------------------------------------------- header
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "parallel-rectangle-20.md"), "rb") as fh:
    r20_sha = hashlib.sha256(fh.read()).hexdigest()
emit({"row": "header", "audited_note": "research/parallel-rectangle-20.md",
      "audited_sha256": r20_sha,
      "note": "finite binary64 and exact integer checks; no asymptotic claim"})

# ------------------------------------------------- section 1: (1) and (2)
S1_PRIMES = [prime_1mod4_at_least(N) for N in (100, 400, 1000, 4000, 10000, 100000)]
for p in S1_PRIMES:
    n = (p - 1) // 2
    g, powers, dlog, chi = field(p)
    z = jacobi_data(p, powers, chi)
    kk, kim = k_of_j(p, powers, chi)
    ks = np.arange(p - 1)
    mask = (ks != 0) & (ks != n)
    lift = np.abs(kk[1:n] - z[1:n].real).max()
    conj = np.abs(z[n + 1:] - np.conj(z[1:n])).max()
    unit = np.abs(np.abs(z[mask]) - 1).max()
    emit({"row": "s1_lift", "p": p,
          "max_abs_unit_dev": dev(float(unit)),
          "max_conj_dev_lifts": dev(float(conj)),
          "max_dev_k_equals_Re_z": dev(float(lift)),
          "max_abs_imag_k": dev(float(np.abs(kim).max())),
          "k0_times_sqrtp": float(kk[0] * math.sqrt(p)),
          "max_abs_k": float(np.abs(kk).max())})
    # display (2): off-identity moments, and the t = 1 moment against Xi Thm 1.3
    worst2 = 0.0
    worst2_l = None
    worst_t1 = 0.0
    for ell in range(1, 65):
        w = np.where(mask, z ** ell, 0)
        mom = np.fft.fft(w) / (p - 1)  # at x = g^b: (1/(p-1)) sum_k w_k conj(eta_k(x))
        bound = ell / math.sqrt(p) + 2 / (p - 1)
        r = float(np.abs(mom[1:]).max() / bound)
        if r > worst2:
            worst2, worst2_l = r, ell
        S = abs(mom[0]) * (p - 1)  # |sum_{eta in G(chi)} z^ell|
        worst_t1 = max(worst_t1, S / (3 * ell * math.sqrt(p)))
    emit({"row": "s1_display2", "p": p, "ell_range": [1, 64],
          "max_ratio_to_ell_p^-1/2_plus_2/(p-1)": worst2, "at_ell": worst2_l,
          "max_ratio_t1_moment_to_xi_thm1.3_bound_3ell_sqrtp": worst_t1})
    # display (1)
    for rho in (1, -1):
        for M in (1, 4, 16, 64):
            P = ((1 + rho * kk) / 2) ** M
            a = np.fft.fft(P) / n  # a_M(g^{2b})
            P2 = ((1 + rho * kk) / 2) ** (2 * M)
            a2_1 = float(P2.sum() / n)
            off = float(np.abs(a[1:]).max())
            offb = math.sqrt(M / (2 * p)) + 4 / (p - 1)
            c0 = math.comb(2 * M, M) / 4 ** M
            a1 = a[0].real
            expl = c0 + 3 * math.sqrt(M / 2) * math.sqrt(p) / (p - 1) + 2 / (p - 1)
            l2sq = float((np.abs(a) ** 2).sum())
            emit({"row": "s1_display1", "p": p, "rho": rho, "M": M,
                  "max_offidentity_abs_a": off,
                  "ratio_to_offidentity_bound": off / offb,
                  "a_M(1)": float(a1),
                  "constant_term_4^-M_binom": c0,
                  "abs_a1_minus_c0_times_p^1/4": dev(abs(a1 - c0) * p ** 0.25),
                  "ratio_a1_to_explicit_thm1.3_bound": float(a1) / expl,
                  "parseval_dev_l2sq_minus_a2M(1)": dev(abs(l2sq - a2_1)),
                  "l2_norm": math.sqrt(l2sq)})

# ------------------------------------------ section 2, 3: small dense checks
for p in (101, 401):
    n = (p - 1) // 2
    g, powers, dlog, chi = field(p)
    sq = math.sqrt(p)
    T = chi[(np.arange(p)[:, None] - np.arange(p)[None, :]) % p] / sq
    Q = powers[0::2]
    kk, _ = k_of_j(p, powers, chi)
    TQ = T[np.ix_(Q, Q)]
    b = np.arange(n)
    cdev = 0.0
    for kidx in range(n):
        jv = np.exp(2j * np.pi * kidx * b / n)  # j_k on Q[b] = g^{2b}
        cdev = max(cdev, float(np.abs(TQ @ jv - kk[kidx] * jv).max()))
    T2dev = float(np.abs(T @ T - (np.eye(p) - np.ones((p, p)) / p)).max())
    rdev = {}
    for sigma in (1, -1):
        a = next(x for x in range(1, p) if chi[x] == sigma)
        R = np.zeros((p, p))
        R[np.arange(p), (1 - a * np.arange(p)) % p] = 1.0  # (Rf)(x) = f(1 - a x)
        rdev[str(sigma)] = dev(np.abs(T @ R - sigma * R @ T).max())
    emit({"row": "s2_dense", "p": p,
          "max_dev_compression_multiplier_k": dev(cdev),
          "max_dev_T2_equals_I_minus_J_over_p": dev(T2dev),
          "max_dev_TR_equals_sigma_RT": rdev,
          "norm_T_minus_1": dev(abs(np.abs(np.linalg.eigvalsh(T)).max() - 1))})

# --------------------------------- section 2: subgroups, (3), (4), Mit'kin
S2_PRIMES = [prime_1mod4_at_least(N) for N in (1000, 2000, 4000, 8000, 16000)] + [30241, 65521]
assert all(is_prime(q) and q % 4 == 1 for q in S2_PRIMES)
for p in S2_PRIMES:
    n = (p - 1) // 2
    g, powers, dlog, chi = field(p)
    sq = math.sqrt(p)
    divs = [d for d in range(1, p) if (p - 1) % d == 0 and sq / 2 <= d <= 2 * sq]
    for bsz in divs:
        step = (p - 1) // bsz
        B = powers[0::step]
        assert len(B) == bsz
        Y = (1 - B) % p
        Y = Y[Y != 0]
        ly = dlog[Y]
        ratio = (ly[:, None] - ly[None, :]) % (p - 1)
        r_by_log = np.bincount(ratio.ravel(), minlength=p - 1)  # r(g^e)
        r = r_by_log[1:]  # u != 1
        # identity r(u) + 1 = N(alpha B, beta B), exact; all u != 0, 1 when
        # p < 20000, else every stride-th u (about 4096 values)
        us_all = powers[1:]  # all u != 0, 1  (powers[0] = 1)
        stride = 1 if p < 20000 else (p - 2) // 4096
        us = us_all[::stride]
        inv = lambda v: pow(int(v), p - 2, p)
        alpha = np.array([inv((1 - int(u)) % p) for u in us], dtype=np.int64)
        beta = (1 - alpha) % p
        lhs = (1 - (alpha[:, None] * B[None, :]) % p) % p  # beta * y for x in B
        binv = np.array([inv(int(v)) for v in beta], dtype=np.int64)
        yv = (lhs * binv[:, None]) % p
        inB = np.zeros(p, dtype=bool)
        inB[B] = True
        N = (inB[yv] & (lhs != 0)).sum(axis=1)
        ident_ok = bool(np.all(N == r[::stride] + 1))
        # cell partition: each cell (alpha B, beta B) holds exactly N values of u
        Nall = r + 1
        alpha_all = np.array([inv((1 - int(u)) % p) for u in us_all], dtype=np.int64)
        beta_all = (1 - alpha_all) % p
        cell = (dlog[alpha_all] % step) * step + (dlog[beta_all] % step)
        cnt = np.bincount(cell, minlength=step * step)
        Ncell = np.zeros(step * step, dtype=np.int64)
        Ncell[cell] = Nall
        cell_ok = bool(np.all(cnt[cell] == Nall)) and int(cnt.sum()) == p - 2
        # tail constant of (3): max_t t^2 #{u != 1 : r(u) >= t} / p
        rmax = int(r.max())
        hist = np.bincount(r, minlength=rmax + 2)
        ge = np.cumsum(hist[::-1])[::-1]  # ge[t] = #{r >= t}
        A_emp = max(t * t * int(ge[t]) / p for t in range(1, rmax + 1))
        # Mit'kin diagnostic: sum_{Theta_t} N / (b |Theta_t|)^{2/3}
        L = min(bsz ** 2, p ** 3 / bsz ** 4)
        Nh = np.bincount(Ncell[cnt > 0], minlength=rmax + 3)
        K_emp = 0.0
        for t in range(1, rmax + 2):
            cells_t = int(Nh[t:].sum())
            if cells_t == 0 or cells_t > L:
                continue
            mass = int((np.arange(len(Nh))[t:] * Nh[t:]).sum())
            K_emp = max(K_emp, mass / (bsz * cells_t) ** (2 / 3))
        d4 = {}
        for R in (1, 4, 16, 64):
            low = int((r[r <= R].astype(np.int64) ** 2).sum())
            high = int(r[r > R].sum())
            d4[str(R)] = [low / (p * math.log(2 * R)), R * high / p]
        row = {"row": "s2_subgroup", "p": p, "b": bsz,
               "b_over_sqrtp": bsz / sq,
               "identity_r_plus_1_equals_N": ident_ok, "identity_u_checked": int(len(us)),
               "cell_count_equals_N_and_total_p_minus_2": cell_ok,
               "max_r": rmax,
               "tail_const_max_t2_count_over_p": A_emp,
               "mitkin_cutoff_over_p": L / p,
               "mitkin_ratio_max_over_admissible_t": K_emp,
               "display4_R:[lowsum/(p log 2R), R*highsum/p]": d4}
        # X2 / Proposition N diagnostic for subgroups of Q
        if n % bsz == 0:
            s_vals = chi[Y]  # chi(1 - u), u in B minus {1}
            plus = int((s_vals == 1).sum())
            minus = int((s_vals == -1).sum())
            sig = 1 if plus >= minus else -1
            S = Y[s_vals == sig]
            dif = chi[(S[:, None] - S[None, :]) % p]
            pair = int(dif.sum())  # diagonal is chi(0) = 0
            gap = 1 - sig * pair / (sq * len(S))
            row.update({"subgroup_of_Q": True, "defects_minority": min(plus, minus),
                        "gap_ratio_<g,(I-T)g>/||g||^2_majority_class": gap})
        emit(row)

# --------------------------- explicit X1 constant (from Xi Theorem 1.3)
for C in (1, 2, 10, 100):
    M = math.ceil(16 * C * C)
    p = 1e8 * C ** 4
    a1 = (1 / math.sqrt(math.pi * M) + 3 * math.sqrt(M / 2) * math.sqrt(p) / (p - 1)
          + 2 / (p - 1))
    l2 = ((2 * math.pi * M) ** -0.25
          + math.sqrt(3 * math.sqrt(M) * math.sqrt(p) / (p - 1) + 2 / (p - 1)))
    emit({"row": "x1_explicit", "C": C, "M": M, "p_min": p,
          "bound_|a_M(1)|+sqrt(C)||a_M||_2": a1 + math.sqrt(C) * l2,
          "below_one_half": a1 + math.sqrt(C) * l2 < 0.5})
# ------------- M for X2 as a function of the Mit'kin constant K (p -> oo)
# Lambda(M) = 1/sqrt(pi M) + 2 (2 pi M)^(-1/4) sqrt(2 A ln(R+1)) + 4 A sqrt(M/2)/R
# with R = M^2 and A = max(4 K^3, 256); see the report, section 5.
def lam(M, A):
    R = M * M
    return (1 / math.sqrt(math.pi * M)
            + 2 * (2 * math.pi * M) ** -0.25 * math.sqrt(2 * A * math.log(R + 1))
            + 4 * A * math.sqrt(M / 2) / R)


for K in (1, 2, 4, 10):
    A = max(4 * K ** 3, 256)
    lo, hi = 1, 2
    while lam(hi, A) > 0.49:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if lam(mid, A) > 0.49:
            lo = mid
        else:
            hi = mid
    emit({"row": "x2_M_in_terms_of_mitkin_K", "K": K, "A": A,
          "least_M_with_limit_Lambda_le_0.49": hi,
          "note": "valid only if Mit'kin's implied constant is at most K; "
                  "the source gives no value"})
emit({"row": "end"})
