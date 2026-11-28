"""Check the common two-block mask and its compressed-sector identities."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
NEARBY = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-nearby-time-modes-check.py"))
SHORT = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-short-block-resolvent-check.py"))
ORBIT, states, full, select_outputs = (NEARBY[name] for name in ("ORBIT", "states", "full", "select_outputs"))
block_loss = SHORT["block_loss"]


def compare(u, H, direction, length, f, state, positive, negative, floor, sign, T, args):
    n = len(sign)
    t = np.sort(u+direction*np.arange(length))
    blocks = (t, t+H)
    mean_pos = np.array([full(positive[s].mean(axis=0)) for s in blocks])
    mean_neg = np.array([full(negative[s].mean(axis=0)) for s in blocks])
    weights = np.full(len(floor), 2.0)
    weights[[0, -1]] = 1
    contact = np.empty((2, 2))
    contact_excess = 0.0
    for i in range(2):
        for j in range(2):
            contact[i, j] = np.dot(mean_pos[i, 1:], mean_neg[j, 1:])
            bound = block_loss(blocks[i], blocks[j], state, weights)/(2*length**2)
            bound += 2*np.dot(weights[1:], floor[1:])
            contact_excess = max(contact_excess, contact[i, j]-bound)

    f = full(f)
    G = f > 0
    maximum = mean_neg.max(axis=0)
    lower = args.negative_factor*T**(-17/16)
    upper = args.positive_factor*T**(-31/48)
    low_positive = mean_pos.max(axis=0) <= upper
    N = G|(low_positive & (maximum >= lower))
    N[0] = False
    E = ~N
    assert np.all(N[G]) and N.any() and E.any()
    pos_wrong = np.linalg.norm(mean_pos[:, N], axis=1)
    neg_wrong = np.linalg.norm(mean_neg[:, E], axis=1)
    for i in range(2):
        assert np.sum(mean_pos[i, N & ~G]**2) <= upper/lower*contact[i].sum()+1e-11

    def apply_q(row):
        return fft.ifft(sign*fft.fft(row)).real+row.mean()

    minus_residual = plus_residual = leakage_error = 0.0
    for i in range(2):
        for s in blocks[i]:
            V, U = full(negative[s]), full(positive[s])
            Vn, Ue = N*V, E*U
            r_v = np.linalg.norm((apply_q(Vn)+Vn)[N])
            r_u = np.linalg.norm((Ue-apply_q(Ue))[E])
            minus_residual = max(minus_residual, r_v)
            plus_residual = max(plus_residual, r_u)
            assert r_v <= np.linalg.norm(apply_q(V)+V)+np.linalg.norm(V[E])+1e-11
            assert r_u <= np.linalg.norm(apply_q(U)-U)+np.linalg.norm(U[N])+1e-11
            image = apply_q(Vn)
            identity = abs(np.dot(image[E], image[E])-
                           (np.dot(Vn, Vn)-np.dot(image[N], image[N])))
            leakage_error = max(leakage_error, identity)

    projected_error = projected_probe = None
    if np.count_nonzero(N) <= 512:
        indices = np.flatnonzero(N)
        kernel = fft.ifft(sign).real+1/n
        compressed = kernel[(indices[:, None]-indices) % n]
        values, vectors = np.linalg.eigh(compressed)
        epsilon = T**(-1/96)
        fast = vectors[:, values > -1+epsilon]
        slow = vectors[:, values <= -1+epsilon]
        displacement = (mean_neg[1]-mean_neg[0])[N]
        remainder = fast @ (fast.T @ displacement)
        projected_error = float(np.linalg.norm(remainder))
        assert projected_error <= np.linalg.norm(displacement+compressed@displacement)/epsilon+1e-11
        projected_probe = float(np.linalg.norm(slow.T @ f[N]))
    assert max(contact_excess, leakage_error) < 1e-10
    return dict(pair=[u, u+H], length=length, mask_size=int(N.sum()),
                contact_excess=contact_excess, leakage_error=leakage_error,
                mean_wrong_positive=float(pos_wrong.max()), mean_wrong_negative=float(neg_wrong.max()),
                max_negative_residual=minus_residual, max_positive_residual=plus_residual,
                projected_displacement_error=projected_error, projected_probe_norm=projected_probe,
                receiver_displacement=float(f @ (mean_neg[1]-mean_neg[0])))


def replay(prime, args):
    n, half_sign = ORBIT["field"](prime)
    T = round(n**(1/3))
    T += T**3 < n
    a, r = isqrt(T), 4*T-1
    apply_k = ORBIT["kernel"](n, half_sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, half_sign, T, a, r+1, apply_k, args)
    actual = [(row[1], row[2], row[3]) for row in states(n, floor, apply_k, r+1)]
    state, positive, negative = (np.stack(column) for column in zip(*actual))
    H = min(ceil(2*sqrt(T)), (r-a)//3)
    length = max(2, int(args.width_factor*T**(11/24)))
    reports = []
    for u, direction in ((a+1, 1), (r-H-1, -1)):
        f = np.where(negative[u+H] > negative[u], receiver, 0)
        f[0] = 0
        assert np.count_nonzero(f)
        room = r-H-u+1 if direction == 1 else u-a+1
        reports.append(compare(u, H, direction, min(room, length), f, state, positive,
                               negative, floor, full(half_sign), T, args))
    return dict(prime=prime, T=T, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--width-factor", type=float, default=0.8)
    parser.add_argument("--positive-factor", type=float, default=0.06)
    parser.add_argument("--negative-factor", type=float, default=0.2)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if min(args.width_factor, args.positive_factor, args.negative_factor) <= 0:
        parser.error("use a positive window factor and positive height cutoffs")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
