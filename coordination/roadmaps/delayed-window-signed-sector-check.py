"""Finite checks of the signed sector split and the Walsh comparison orbit."""

from math import isqrt, log, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from smoothing import kernel_action
from theta import paley_sign


def window(n):
    steps = max(1, round(n ** (1 / 3)))
    if steps**3 < n:
        steps += 1
    assert (steps - 1)**3 < n <= steps**3
    return steps, isqrt(steps), 4 * steps


def sector_split(prime):
    sign = paley_sign(prime)
    n = len(sign)
    steps, a, b = window(n)
    tau = 1 / steps
    psi_weights = np.zeros((2, n))
    psi_weights[0] += 4 * tau
    psi_weights[:, 0] = 4 * n
    states = np.zeros_like(psi_weights)
    raw_sum = np.zeros(n)
    for t in range(b + 1):
        psi = np.sqrt(states**2 + psi_weights)
        if a <= t < b:
            raw_sum += (psi[0] + states[0]) / 2
        advance = np.array([kernel_action(sign, row) for row in psi])
        if t == b:
            break
        states = (states + advance) / 2

    y = states[1]
    delta = (advance[1] - y) / 2
    kdelta = kernel_action(sign, delta)
    cap = sqrt(steps) / log(2 + steps)**2
    sources = {}
    transforms = {}
    error = 0.0
    for s in (-1, 1):
        activation = (psi[1] + s * y) / 2
        lhs = kernel_action(sign, activation) - s * activation
        rhs = delta - s * kdelta - s * psi[1].mean() / 2
        error = max(error, np.max(np.abs(lhs - rhs)))
        np.testing.assert_allclose(lhs, rhs, rtol=1e-11, atol=1e-11)
        sources[s] = np.maximum(s * y - cap, 0)
        sources[s][0] = 0
        transforms[s] = kernel_action(sign, sources[s])

    raw = raw_sum / (b - a)
    projected = (raw + kernel_action(sign, raw) + raw.mean()) / 2
    probe = np.maximum(-projected - 0.005, 0)
    probe[0] = 0
    probe_norm = np.linalg.norm(probe)
    positive_charge = -np.dot(probe, transforms[1])
    positive_error = np.linalg.norm(transforms[1] - sources[1])
    assert positive_charge <= probe_norm * positive_error + 1e-11
    negative_charge = -np.dot(probe, transforms[-1])
    negative_error = np.linalg.norm(transforms[-1] + sources[-1])
    assert abs(negative_charge - np.dot(probe, sources[-1])) <= probe_norm * negative_error + 1e-11
    return error, positive_charge / (b - a), negative_charge / (b - a)


def reduced_comparison(m):
    n = 2 * m * m
    counts = np.array([1, m - 1, m, (n - 2 * m) // 2, (n - 2 * m) // 2])
    cells = np.sqrt(counts)
    a0 = np.array([1, 1, 0, 0, 0])
    a1 = np.array([0, 0, 1, 0, 0])
    root = np.array([1, 0, 0, 0, 0])
    constant = cells / sqrt(n)
    v = (a0 - m / n) * cells / sqrt(m * (1 - m / n))
    u = (root - a0 / m) * cells / sqrt(1 - 1 / m)
    w = np.array([0, 0, 0, 1, -1]) * cells / sqrt(n - 2 * m)
    v1 = (a1 - m / (n - m) * (1 - a0)) * cells
    v1 /= np.linalg.norm(v1)
    kernel = -np.outer(v, v) + np.outer(u, w) + np.outer(w, u) + np.outer(v1, v1)
    projection = np.outer(constant, constant)
    np.testing.assert_allclose(kernel @ kernel, np.eye(5) - projection, atol=1e-13)
    return counts, kernel, projection


def check_full_comparison(m, reduced_kernel):
    n = 2 * m * m
    i = np.arange(n)
    x_coord, y_coord, sheet = i % m, (i // m) % m, i // (m * m)
    parity = np.array([i.bit_count() % 2 for i in range(m)])
    phase = parity[x_coord[:, None] & y_coord] + parity[y_coord[:, None] & x_coord]
    phase += sheet[:, None] * sheet
    walsh = (-1.0) ** phase / sqrt(n)
    c = (-1.0) ** parity[x_coord & y_coord]
    axis = y_coord == 0
    root = axis & (x_coord == 0)
    outside = ~axis
    raw_cells = (root, axis & ~root, outside & (c > 0), outside & (c < 0))
    cell_rows = []
    root_swaps = []
    for j in (0, 1):
        for raw_cell in raw_cells:
            cell = raw_cell & (sheet == j)
            cell_rows.append(cell / sqrt(cell.sum()))
        root_swaps.append(((root & (sheet == j)) - (axis & (sheet == j)) / m)
                          / sqrt(1 - 1 / m))
    cells = np.column_stack(cell_rows)
    p_cells = cells @ cells.T
    np.testing.assert_allclose((np.eye(n) - p_cells) @ walsh @ cells, 0, atol=1e-13)
    a0 = (sheet == 0) & axis
    const = np.full(n, 1 / sqrt(n))
    v = (a0 - m / n) / sqrt(m * (1 - m / n))
    exterior = c * outside / sqrt(outside.sum())
    w_modes = (exterior, exterior * (-1.0)**sheet)
    used = np.column_stack((const, v, *root_swaps, *w_modes))
    np.testing.assert_allclose(used.T @ used, np.eye(6), atol=1e-13)
    kernel = walsh - p_cells @ walsh @ p_cells + p_cells - used @ used.T - np.outer(v, v)
    for u, w in zip(root_swaps, w_modes):
        kernel += np.outer(u, w) + np.outer(w, u)
    np.testing.assert_allclose(kernel @ kernel, np.eye(n) - np.outer(const, const), atol=1e-13)
    assert np.max(np.abs(kernel)) * sqrt(n) < 8

    merged = [
        a0 & root, a0 & ~root, (sheet == 1) & axis, outside & (c > 0), outside & (c < 0)
    ]
    modes = np.column_stack([cell / sqrt(cell.sum()) for cell in merged])
    np.testing.assert_allclose(modes.T @ kernel @ modes, reduced_kernel, atol=1e-13)
    np.testing.assert_allclose(kernel @ modes, modes @ reduced_kernel, atol=1e-13)


def comparison(m, eta):
    n = 2 * m * m
    steps, a, b = window(n)
    counts, kernel, projection = reduced_comparison(m)
    if m <= 8:
        check_full_comparison(m, kernel)
    weights = 4 * counts.astype(float) / (n * steps)
    weights[0] = 4
    z = np.zeros(5)
    raw = np.zeros_like(z)
    for t in range(b):
        phi = np.sqrt(z * z + weights)
        if a <= t:
            raw += (phi + z) / 2
        z = (z + kernel @ phi) / 2
    positive_projection = (np.eye(5) + projection + kernel) / 2
    row = sqrt(n) * (positive_projection @ raw) / ((b - a) * np.sqrt(counts))
    tail = np.dot(counts, np.maximum(-row - eta, 0)**2) / sqrt(n)
    return row[0] / sqrt(n), row[1], tail


def main():
    print("prime,sector_split_error,positive_charge_over_d,negative_charge_over_d")
    for p in (101, 9413, 37253):
        print(f"{p}," + ",".join(f"{value:.10g}" for value in sector_split(p)))
    print("model_m,root_ratio,small_block_row,tail_over_sqrt_n_at_0.1")
    for m in (4, 8, 64, 1024, 65536, 262144):
        print(f"{m}," + ",".join(f"{value:.10g}" for value in comparison(m, 0.1)))


if __name__ == "__main__":
    main()
