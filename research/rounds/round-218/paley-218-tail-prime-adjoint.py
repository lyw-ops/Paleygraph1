"""Round 218. Exact additive-mask identities and floating adjoint/occupation checks."""

from fractions import Fraction
from math import isqrt, lcm, log, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from smoothing import kernel_action
from theta import paley_sign, prime_field_generator


def character(p):
    chi = np.full(p, -1, dtype=np.int64)
    chi[0] = 0
    chi[[i * i % p for i in range(1, p)]] = 1
    return chi


def prime_partition(c, direction):
    """Minimize exact squared block-projection norm over *all* cyclic offsets."""
    p = len(c)
    m = max(1, int(sqrt(p) / log(2 + p)))
    ends = np.arange(m + 1) * p // m
    lengths = np.diff(ends)
    denominator = lcm(*map(int, lengths))
    ordering = np.arange(p) * direction % p
    prefix = np.r_[0, np.cumsum(np.tile(c[ordering], 2), dtype=np.int64)]
    start = np.arange(p)
    scores = np.zeros(p, dtype=np.int64)
    for left, right in zip(ends[:-1], ends[1:]):
        block_sum = prefix[start + right] - prefix[start + left]
        scores += block_sum**2 * (denominator // int(right - left))
    assert int(scores.sum()) == p * denominator * (m - 1)
    shift = int(scores.argmin())
    score = Fraction(int(scores[shift]), denominator)
    assert score <= m - 1
    return np.roll(ordering, -shift), ends, score


def haar_parts(c, f, ends, count):
    """Compute coarse pairing and fine products by orthonormal interval bisection."""
    coarse = 0.0
    fine = []
    for left, right in zip(ends[:-1], ends[1:]):
        coarse += c[left:right].sum() * f[left:right].sum() / (right - left)
        nodes = [(left, right)]
        while nodes:
            lo, hi = nodes.pop()
            if hi - lo == 1:
                continue
            mid = (lo + hi) // 2
            a, b = mid - lo, hi - mid
            scale = sqrt(a * b / (a + b))
            c_detail = scale * (c[lo:mid].mean() - c[mid:hi].mean())
            f_detail = scale * (f[lo:mid].mean() - f[mid:hi].mean())
            fine.append(c_detail * f_detail)
            nodes.extend(((lo, mid), (mid, hi)))
    ordered = sorted(fine, key=abs, reverse=True)
    return coarse, sum(ordered[:count]), sum(ordered[count:])


def terminal_partition(chi, c, T):
    """Find a finite partition usable for the contrast, independently of the orbit."""
    p = len(c)
    count = p // T
    ends = np.arange(count + 1) * p // count
    indices = np.arange(p)
    for h in range(1, min(p, 129)):
        for offset in (0, 1):
            ordering = (h * indices + offset) % p
            hits = (chi[ordering] == 1) & (c[ordering] == 1)
            if np.all(np.add.reduceat(hits.astype(int), ends[:-1]) > 0):
                blocks = np.split(ordering, ends[1:-1])
                return [block[chi[block] == 1] for block in blocks], (h, offset)
    return [], None


def sixth_moment_check(chi, length):
    """Direct integer check of conditioning and independent endpoints for small p."""
    p = len(chi)
    j = np.arange(length)
    direct = sum(int(np.prod(
        [chi[(offset + h*j) % p], chi[(1-offset-h*j) % p]], axis=0).sum())**6
        for offset in range(p) for h in range(1, p))
    independent = 0
    excluded = 0
    for origin in range(p):
        first = chi[(origin + j) % p]
        for other in range(p):
            term = int(first @ chi[(other-j) % p])**6
            independent += term
            if (origin + other) % p == 0:
                excluded += term
    assert direct == independent - excluded
    return direct


def run_prime(p):
    n = (p - 1) // 2
    T = round(n ** (1 / 3))
    T += int(T**3 < n)
    assert (T - 1)**3 < n <= T**3
    a, b = isqrt(T), 4 * T
    d = b - a
    sign = paley_sign(p)
    g = pow(prime_field_generator(p), 2, p)
    positions = [pow(g, j, p) for j in range(n)]
    chi = character(p)
    c = chi[(1 - np.arange(p)) % p]
    if p <= 101:
        moment = sixth_moment_check(chi, T)
        print(f"p={p} H={T} exact_unnormalized_affine_sixth_moment_sum={moment}")
    np.testing.assert_array_equal(c[positions], sign)
    order, ends, score = prime_partition(c, 1)
    prime_partition(c, 3)
    weights = np.zeros((2, n))
    weights[1, :] = 4 / T
    weights[:, 0] = 4 * n
    y = np.zeros_like(weights)
    diagonals, gamma = [], []
    occupation = np.zeros(n)
    raw = np.zeros(n)
    shifted = np.zeros(n)
    for t in range(b + 1):
        psi = np.hypot(y, np.sqrt(weights))
        pos = (psi[1] + y[1]) / 2
        if t == a:
            y_start, psi_start = y[1].copy(), psi[1].copy()
            cold_start = np.abs(y[0])
        if a <= t < b:
            raw += pos / d
        if a < t <= b:
            shifted += pos / d
        if a < t < b:
            occupation += pos
        if t == b:
            break
        diag = np.sign(y[0]).astype(np.int8)
        diag[0] = 0
        diagonals.append(diag)
        gamma.append(psi[0, 0])
        y = (y + np.array([kernel_action(sign, row) for row in psi])) / 2

    C = cold_start + occupation
    R = (raw + kernel_action(sign, raw) + raw.mean()) / 2
    E = (kernel_action(sign, y[1] - y_start) + psi[1] - psi_start) / (2 * d)
    r_end = kernel_action(sign, y[1]) - psi[1] + psi[1].mean()
    r_start = kernel_action(sign, y_start) - psi_start + psi_start.mean()
    terminal = ((psi[1] - y[1]) / 2 - psi_start - occupation
                - (psi[1].mean() - psi_start.mean()) / 2 + (r_end - r_start) / 2) / d
    endpoint_err = max(np.max(abs(E - shifted + R)), np.max(abs(terminal + R)))
    assert endpoint_err < 2e-11

    eta = 0.005
    hinge = np.maximum(-(y[0] + C) / d - eta, 0)
    hinge[0] = 0
    receiver = hinge / np.linalg.norm(hinge) if hinge.any() else hinge
    # Also exercise phases with a non-even, nonnegative receiver.
    generic = np.linspace(0, 1, n)
    adjoint_err = 0
    decomposition_err = 0
    contrast_err = 0
    tests = [receiver, generic / np.linalg.norm(generic)]
    terminal_blocks, affine = terminal_partition(chi, c, T)
    X = (psi[0] - y[0]) / 2
    u_pos = np.zeros(p, dtype=complex)
    u_pos[positions] = np.fft.ifft(X, norm="ortho")
    delta = (kernel_action(sign, psi[0]) - y[0]) / 2
    delta_pos = np.fft.ifft(delta, norm="ortho")
    np.testing.assert_allclose(u_pos[np.asarray(positions)[sign == 1]],
                               delta_pos[sign == 1], atol=2e-12, rtol=2e-12)
    if affine is not None:
        for v in list(tests):
            v_pos = np.zeros(p, dtype=complex)
            v_pos[positions] = np.fft.ifft(v, norm="ortho")
            contrasted = u_pos.copy()
            adj = v_pos.copy()
            max_ratio = 0
            for block in terminal_blocks:
                hits = block[c[block] == 1]
                contrasted[block] -= u_pos[hits].mean()
                adj[hits] -= v_pos[block].sum() / len(hits)
                max_ratio = max(max_ratio, len(block) / len(hits))
            norm_bound = sqrt(max_ratio) * np.linalg.norm(u_pos[c == 1])
            assert np.linalg.norm(contrasted - u_pos) <= norm_bound + 2e-12
            adj_bulk = np.fft.fft(adj[positions], norm="ortho").real
            w = adj_bulk * (y[0] < 0)
            w[0] = 0
            tests.append(w)
            measured = np.vdot(contrasted, v_pos).real
            predicted = -np.dot(y[0], w) + X[0] * adj_bulk[0]
            contrast_err = max(contrast_err, abs(measured - predicted) / d)
    for v in tests:
        u = v.copy()
        total = np.zeros(n)
        for diag, weight in reversed(list(zip(diagonals, gamma))):
            total += weight * u / (2 * sqrt(n) * d)
            u = (u + diag * kernel_action(sign, u)) / 2
        f = np.zeros(p)
        f[positions] = np.fft.ifft(total, norm="ortho").real
        pairing = np.dot(c, f)
        adjoint_err = max(adjoint_err, abs(pairing - np.dot(y[0], v) / d))
        parts = haar_parts(c[order], f[order], ends, int(p**0.1))
        decomposition_err = max(decomposition_err, abs(sum(parts) - pairing))
        if v is receiver:
            np.testing.assert_allclose(-pairing - np.dot(C / d + eta, v),
                                       np.linalg.norm(hinge), atol=2e-12, rtol=2e-12)
    assert max(adjoint_err, decomposition_err, contrast_err) < 2e-11
    contrast_receipt = (f"{contrast_err:.3g}/{affine[0]}/{affine[1]}"
                        if affine is not None else "no_partition_in_finite_search")
    print(f"{p},{len(ends)-1},{score},{endpoint_err:.3g},"
          f"{adjoint_err:.3g},{decomposition_err:.3g},{contrast_receipt}")


def square_lines(r):
    chi = character(r)
    nonresidue = int(np.flatnonzero(chi == -1)[0])
    u = np.arange(r)
    totals = [int(chi[((1 - u)**2 - nonresidue * v**2) % r].sum()) for v in range(r)]
    assert totals == [r - 1] + [-1] * (r - 1)
    assert sum(x*x for x in totals) == r * (r - 1)
    print(f"r={r} line_sums={r-1},-1 (multiplicities 1,{r-1}); projection_sq={r-1}")


if __name__ == "__main__":
    print("prime,blocks,exact_min_projection_sq,endpoint_err,adjoint_err,haar_pair_err,contrast_err/h/offset")
    for prime in (5, 13, 101, 401, 1009, 9413):
        run_prime(prime)
    for r in (5, 13, 47, 97):
        square_lines(r)
