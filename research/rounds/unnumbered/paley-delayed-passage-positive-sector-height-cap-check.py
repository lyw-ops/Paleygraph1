"""Replay the positive-sector interpolation of high input sites."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TEMPORAL = runpy.run_path(str(HERE / "paley-delayed-passage-temporal-band-check.py"))
ORBIT, states, full = (TEMPORAL[key] for key in ("ORBIT", "states", "full"))
select_outputs = TEMPORAL["select_outputs"]
square_field_sign = TEMPORAL["square_field_sign"]


def replay(n, multipliers, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    a_k = ORBIT["kernel"](n, multipliers)
    floor, _, credit, _, maximum, _, _, _, growth, decline = select_outputs(
        n, multipliers, scale, a, b, a_k, args,
    )
    floor[1:] = 0
    eligible = credit >= args.split_factor*scale**(1/12)*maximum
    column = fft.irfft(multipliers, n=n)
    entry_bound = np.max(abs(column))
    site_budget = max(1, min(args.max_sites, int(0.45/(entry_bound+1/n))))
    raw_cutoff = args.height_factor*(b-a)/sqrt(n)
    colors = full(np.random.default_rng(0).choice((-1, 1), size=len(floor)))
    side = colors == 1

    def apply_k(row):
        return fft.irfft(multipliers*fft.rfft(row), n=n)

    def minus(row):
        return (row-row.mean()-apply_k(row))/2

    reports = []
    for t, _, positive, negative, _, _, _ in states(n, floor, a_k, b-1):
        if t not in (a+1, a+2, b-2, b-1):
            continue
        y = full(positive)/positive[0]
        marked_centered = y-y.mean()
        candidates = np.flatnonzero(positive[1:] > raw_cutoff)+1
        count = (site_budget-1)//2
        if len(candidates) > count:
            order = np.argsort(-positive[candidates], kind="stable")
            candidates = candidates[order[:count]]
        deleted = np.unique(np.r_[0, candidates, (-candidates) % n])
        kept = np.ones(n, dtype=bool)
        kept[deleted] = False
        effective_cutoff = max(raw_cutoff, np.max(y[kept])*positive[0])
        block = column[(deleted[:, None]-deleted) % n]-1/n
        block_norm = np.linalg.norm(block, ord=2)
        assert block_norm < 0.5
        coeff = np.linalg.solve((np.eye(len(deleted))+block)/2, marked_centered[deleted])
        lifted = np.zeros(n)
        lifted[deleted] = coeff
        correction = (lifted-lifted.mean()+apply_k(lifted))/2
        source = marked_centered-correction
        residual = max(np.max(abs(source[deleted])), abs(source.mean()),
                       np.linalg.norm(minus(source)-minus(y)))
        assert residual < 1e-9
        tail_bound = 0.5*(entry_bound+1/n)*np.linalg.norm(coeff, ord=1)
        assert np.max(abs(correction[kept])) <= tail_bound+1e-10
        assert np.max(abs(source)) <= effective_cutoff/positive[0]+abs(y.mean())+tail_bound+1e-9

        base = decline if t <= a+2 else growth
        height = np.divide(negative, maximum, out=np.zeros_like(maximum), where=maximum > 0)
        w = full(base*eligible*np.clip((height-args.theta)/args.theta, 0, 1))
        assert np.all(w*y == 0) and np.all(w[deleted] == 0)
        local_debit = 0.5*np.dot(w, source)
        assert abs(local_debit+0.5*np.dot(w, y.mean()+correction)) < 1e-9
        score = (local_debit-np.dot(w*side, apply_k(source*~side))
                 -np.dot(w*~side, apply_k(source*side)))
        direct = np.dot(w, minus(y))
        colored_error = 0.5*np.dot(w*colors, apply_k(source*colors))
        split_residual = abs(score-direct-colored_error)
        assert split_residual < 1e-9
        reports.append(dict(
            time=t, removed_sites=len(deleted), cutoff=effective_cutoff, block_norm=block_norm,
            min_coefficient=np.min(coeff), original_bulk_height=np.max(y[1:]),
            source_height=np.max(abs(source)), projection_residual=residual,
            score=score, signed_projection=direct, split_residual=split_residual,
        ))
    return dict(T=scale, sites=n, times=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--split-factor", type=float, default=0.15)
    parser.add_argument("--theta", type=float, default=0.15)
    parser.add_argument("--height-factor", type=float, default=0.04)
    parser.add_argument("--max-sites", type=int, default=96)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.height_factor, args.split_factor, args.theta, args.max_sites) <= 0:
        parser.error("use positive height and site cutoffs")
    for p in args.primes:
        n, multipliers = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, multipliers, args))), flush=True)
    for root in args.square_roots:
        multipliers = square_field_sign(root)
        n = len(multipliers)
        for orientation in (1, -1):
            result = replay(n, orientation*multipliers[:n//2+1], args)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
