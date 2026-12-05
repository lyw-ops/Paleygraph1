"""Finite check of the block-inverse exterior test with the original credit."""
import argparse
import json
import math
import runpy

import numpy as np
from scipy.fft import irfft, rfft

source = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
warm_positive = source["R296"]["warm_positive"]


def run(kind, base):
    symbol = source["square_symbol" if kind == "square" else "prime_symbol"](base)
    n = len(symbol)
    q = 2*n+1
    T = source["window"](n)
    a, b = math.isqrt(T), 4*T
    width = b-a
    cap = max(1, math.floor(n/(4*math.sqrt(q))))
    assert cap*math.sqrt(q)/n <= 0.25
    tail = a
    kappa = (2*b+1)/(2*b-1)
    threshold = width/(200*math.sqrt(n))
    half = symbol[:n//2+1]
    floor = np.full(n, 1/(n*T))
    floor[0] = 1
    scale = 2*np.sqrt(floor)

    def apply(row):
        return irfft(half*rfft(row), n=n)

    def activation(row):
        active = np.abs(row)
        active[0] = math.hypot(2,row[0])
        return active

    cold = np.zeros(n)
    warm = np.zeros(n)
    credit = {1:np.zeros(n), -1:np.zeros(n)}
    mean_tail = np.zeros(n)
    for s in range(b):
        active = np.hypot(warm, scale)
        if s >= b-tail:
            mean_tail += active/tail
        for side in (1,-1):
            if s == a:
                credit[side] += np.abs(cold)
            elif s>a:
                credit[side] += warm_positive(side*warm, active, floor)
        cold = (cold+apply(activation(cold)))/2
        warm = (warm+apply(active))/2
    w = cold.copy()
    for step in range(35*b):
        image = apply(activation(w))/kappa
        if step % 32 == 0 and np.linalg.norm(image-w) < 2e-12:
            break
        w = image
    residual = float(np.linalg.norm(apply(activation(w))/kappa-w))
    terminal_delta = (apply(activation(cold))-cold)/2
    source_delta = activation(cold)-activation(w)
    e0 = np.zeros(n)
    e0[0] = 1
    column = apply(e0)
    results = []
    for side in (1,-1):
        R = np.maximum(0,-side*cold - credit[side] - threshold)
        R[0] = 0
        original_count = int((R>0).sum())
        for gamma in (0.125,1.0,2.0):
            sites = np.flatnonzero(np.abs(w)<gamma*R)
            if not len(sites):
                continue
            mask = np.zeros(n)
            mask[sites] = R[sites]
            p = np.zeros(n)
            internal = np.zeros(n)
            correction = 0.0
            transfer_direct = 0.0
            for start in range(0,len(sites),cap):
                ids = sites[start:start+cap]
                A = side*column[(ids[:,None]-ids)%n]
                density = np.linalg.solve(np.eye(len(ids))+A,R[ids])
                p[ids] = density
                internal[ids] = A@density
                outside_source = source_delta.copy()
                outside_source[ids] = 0
                transfer_direct -= side*float(density@apply(outside_source)[ids])
                raw = 2*side*terminal_delta[ids]-kappa*side*w[ids]+A@np.abs(w[ids])
                correction += float(density@raw)
            psi = side*apply(p)-internal
            transfer = -float(psi@source_delta)
            price = float(mask@(credit[side]+threshold))
            energy = float(mask@mask)
            error = abs(transfer + correction - energy - price)
            assert abs(transfer_direct-transfer)<1e-10
            assert error<2e-9
            assert np.linalg.norm(psi) <= (5/3)*np.sqrt(energy)+1e-12
            warm_transfer = -float(psi@(mean_tail-activation(w)))
            results.append(dict(side=side,gamma=gamma,receivers=original_count,selected=len(sites),
                                energy=energy,price=price,transfer=transfer,
                                warm_transfer=warm_transfer,correction=correction,
                                absolute_identity_error=error,blocks=math.ceil(len(sites)/cap)))
    print(json.dumps(dict(kind=kind,base=base,T=T,b=b,cap=cap,tail=tail,
                          residual=residual,results=results)),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("fields", nargs="+")
    args = parser.parse_args()
    for field in args.fields:
        kind, base = field.split(":")
        run(kind, int(base))
