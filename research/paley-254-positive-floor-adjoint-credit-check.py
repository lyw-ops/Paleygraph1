"""R254 double-precision replay in orthonormal counting coordinates."""
import argparse
import importlib.util
from math import isqrt, sqrt
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
from theta import paley_sign


def compare(label, counts, kernel, eta, symbol=None):
    # In a cell of size N the orthonormal coefficient is sqrt(N) times its value.
    n = sum(map(int, counts))
    T = round(n ** (1 / 3))
    T += int(T**3 < n)
    assert (T - 1)**3 < n <= T**3
    a, b = isqrt(T), 4*T
    d = b-a
    sizes = np.sqrt(counts)
    j = sizes / sqrt(n)
    e = np.zeros(len(j))
    e[0] = 1
    k = kernel(e)
    width = 2*sizes / sqrt(n*T)
    width[0] = 2
    cold = np.zeros_like(j)
    warm = cold.copy()
    states = []
    occupation = cold.copy()
    first_activation = None
    lag = 0.0
    for t in range(b):
        states.append(warm)
        phi = np.hypot(warm, width)
        if t == a:
            start = cold.copy()
            warm_start = warm.copy()
            phi_start = phi.copy()
            first_activation = (phi+warm)/2
        if t == a+1:
            prefix_row = warm.copy()
        if t > a:
            occupation += (phi+warm)/2
        if t:
            lag += (warm[0]-prev_z)**2 - (phi[0]-prev_phi)**2
        prev_z, prev_phi = warm[0], phi[0]
        warm = (warm + kernel(phi))/2
        cold = (cold + kernel(np.hypot(cold, 2*e)))/2
    lag += (warm[0]-prev_z)**2 - (np.hypot(warm[0], 2)-prev_phi)**2
    assert -1e-10 <= lag <= 2*np.dot(states[1], states[1])+1e-9
    # Original scaled spectrum and its exact projection with shifted time endpoints.
    phi_end = np.hypot(warm, width)
    last_activation = (phi_end+warm)/2
    full_window = (first_activation+occupation)*sqrt(n)/d
    row = (kernel(warm-warm_start)+phi_end-phi_start)/2-occupation-last_activation
    projected = (full_window + kernel(full_window) + j*(j@full_window))/2
    np.testing.assert_allclose(row*sqrt(n)/d, -projected, atol=1e-8)

    hinge = np.maximum(-cold - abs(start) - occupation - eta*d*j, 0)
    hinge[0] = 0
    H = np.linalg.norm(hinge)
    v = hinge/H if H else hinge
    inside = v > 0
    outside = ~inside
    outside[0] = False
    u = v-j*(j@v)
    end_norm = u@u
    loss = source = bulk = loss_err = weak = 0.
    xp = np.zeros(3)  # mark, inside, exterior
    ym = np.zeros(3)
    plus_abel = minus_abel = 0.
    physical = np.zeros_like(j)
    sector = derivative = mean_piece = 0.
    sector_minus = derivative_minus = mean_minus = 0.
    weak_factor = weak_loss = 0.
    row_err = 0.
    for t in reversed(range(b)):
        phi = np.hypot(states[t], width)
        slope = states[t]/phi
        eps = width/phi
        h = kernel(u)
        mh = slope*h
        const = j@mh
        prev = (u+mh-const*j)/2
        delta = u-prev
        step_loss = delta@delta + (eps*h)@(eps*h)/2 + const**2/2
        loss_err = max(loss_err, abs(u@u-prev@prev-step_loss))
        loss += step_loss
        positive = (phi+states[t])/2
        negative = (phi-states[t])/2
        q, qbar = negative[0], positive[0]
        root = eps[0]*h[0]
        plus = 2*q*k*(positive/phi)*h
        minus = -2*qbar*k*(negative/phi)*h
        dr, ds = k@delta, delta[0]
        plus_diff = q*(2*(dr-ds)+const*j[0])
        minus_diff = qbar*(2*(dr+ds)-const*j[0])
        row_err = max(row_err, abs(root-plus.sum()-plus_diff),
                      abs(root-minus.sum()-minus_diff))
        if a < t:
            source += root
            bulk += (width[1:]/2*eps[1:])@h[1:]
            plus_abel += plus_diff
            minus_abel += minus_diff
            xp += [plus[0], plus[inside].sum(), plus[outside].sum()]
            ym += [minus[0], minus[inside].sum(), minus[outside].sum()]
            small = inside & (positive <= sizes*T**0.125/sqrt(n*T))
            weak += np.sum(abs(plus[small]))
            second = 2*q*k[small]*positive[small]/width[small]
            weak_factor += second@second
            weak_loss += np.sum((eps[small]*h[small])**2)
            physical[outside] += 2*q*(positive/phi*h)[outside]
            sector += q*(k[outside]@(u+h)[outside])
            derivative -= 2*q*(k[outside]@delta[outside])
            mean_piece += q*const*(k[outside]@j[outside])
            sector_minus += qbar*(k[outside]@(u-h)[outside])
            derivative_minus -= 2*qbar*(k[outside]@delta[outside])
            mean_minus += qbar*const*(k[outside]@j[outside])
        if t == a+1:
            warm_prefix = prefix_row@prev
            B = start@prev + abs(start)@v
        u = prev
    threshold = eta*d*(j@v)
    credit = occupation@v
    assert row_err < 1e-9 and loss_err < 1e-9
    assert abs(end_norm-u@u-loss) < 1e-8
    assert weak_loss <= 2+1e-9 and weak <= sqrt(weak_factor*weak_loss)+1e-9
    np.testing.assert_allclose([xp.sum()+plus_abel, ym.sum()+minus_abel],
                               source, atol=1e-8, rtol=1e-10)
    np.testing.assert_allclose(warm@v, warm_prefix+bulk+source, atol=1e-8)
    np.testing.assert_allclose(H, -cold@v-abs(start)@v-credit-threshold, atol=1e-8)
    np.testing.assert_allclose(xp[2], sector+derivative+mean_piece, atol=1e-8)
    np.testing.assert_allclose(ym[2], sector_minus+derivative_minus+mean_minus, atol=1e-8)
    if symbol is not None:
        field_sum = symbol @ np.fft.ifft(physical, norm="ortho").real/sqrt(n)
        np.testing.assert_allclose(field_sum, xp[2], atol=1e-8)
    scale = T**0.25
    values = [H, B, threshold, credit, xp[1], xp[2], ym[1], ym[2], weak]
    print(f"{label} {eta:g} {T} {int(counts[inside].sum())} "
          + " ".join(f"{s/scale:.7f}" for s in values)
          + f" {row_err:.2e}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[5, 53, 997, 9413, 65537])
    parser.add_argument("--walsh", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=.005)
    args = parser.parse_args()
    if args.eta <= 0:
        parser.error("eta must be positive")
    print("field eta T support H B threshold credit X_in X_ext Y_in Y_ext weak_abs row_error")
    for p in args.primes:
        symbol = paley_sign(p)
        def kernel(x):
            return np.fft.fft(symbol*np.fft.ifft(x)).real
        compare(f"p{p}", np.ones(len(symbol), dtype=int), kernel, args.eta, symbol)
    if args.walsh:
        module_path = ROOT / "coordination/roadmaps/delayed-window-signed-sector-check.py"
        spec = importlib.util.spec_from_file_location("walsh_control", module_path)
        control = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(control)
        for m in args.walsh:
            if m < 4 or m & (m-1):
                parser.error("Walsh m must be a power of two >= 4")
            counts, matrix, _ = control.reduced_comparison(m)
            if m <= 8:
                control.check_full_comparison(m, matrix)
            compare(f"m{m}", counts, matrix.__matmul__, args.eta)


if __name__ == "__main__":
    main()
