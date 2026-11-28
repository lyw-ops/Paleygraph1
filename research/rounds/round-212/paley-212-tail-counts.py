"""Reproduce the R212 ordered-pair tables; run with .venv/bin/python -B.

Small-field arithmetic and rational spectral brackets reuse the pinned R211
referee primitives. The large-root signed diagnostic alone uses floating point.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.linalg import eigh


source = Path(__file__).with_name("paley-211-audit-exact.py")
assert sha256(source.read_bytes()).hexdigest() == "26eaca8077685dafcaa1f604c7e852ac06b795634a0daa47962a00b1ab9da600"
audit = run_path(str(source))
Field = audit["Field"]
TICKS = audit["TICKS"]


@dataclass
class Counts:
    tails: tuple
    sizes: tuple
    sums: tuple
    endpoints: tuple
    energy: int

    @property
    def H(self):
        return sum(self.tails)

    @property
    def W(self):
        return sum(self.sums)


def counts(q, traces, multiplicity, k):
    assert multiplicity[1] == k and sum(multiplicity.values()) == k*k
    off = [(traces[a]**2, m) for a, m in multiplicity.items() if a != 1]
    tails = tuple(sum(m for s, m in off if s > j*q) for j in (1, 2, 3))
    endpoints = tuple(sum(m for s, m in off if s == j*q) for j in range(5))
    sizes, sums = [0]*4, [0]*4
    for s, m in off:
        assert 0 <= s <= 4*q
        i = max(0, (s-1)//q)
        sizes[i] += m
        sums[i] += m*s
    d = k*(k-1)
    assert sum(sizes) == d and sum(i*f for i, f in enumerate(sizes)) == sum(tails)
    assert not any(endpoints[:4])  # Here q=1 mod 4, nonsingular full rational 2-torsion.
    assert all(i*q*f <= w <= (i+1)*q*f for i, (f, w) in enumerate(zip(sizes, sums)))
    return Counts(tails, tuple(sizes), tuple(sums), endpoints, sum(m*m for m in multiplicity.values()))


def print_row(label, q, k, data, top):
    print(f"{label} q={q} k={k} N={data.tails} H/D={Fraction(data.H,k*(k-1))} "
          f"d={data.sizes} w={data.sums} W={data.W} E={data.energy} "
          f"eq4={data.endpoints[4]} top={top}")


def small_field(field, selected=()):
    q = field.q
    n = (q-1)//2
    group = field.cyclic_order()
    vertices = group[::2]
    squares = set(vertices)
    trace = audit["point_counts"](field)
    ratio_trace = [trace[a] for a in vertices]
    adjacency = [sum(1 << j for j, y in enumerate(vertices) if field.sub(x, y) in squares)
                 for x in vertices]
    degree = (q-5)//4
    edge_tail = sum(sum(trace[a]**2 > j*q for j in (1, 2, 3))
                    for a in vertices if field.sub(1, a) in squares)
    entries = [0]*n
    for j in range(1, n):
        if adjacency[0] & (1 << j):
            entries[j] = n*(adjacency[0] & adjacency[j]).bit_count()-degree**2
            assert 8*entries[j] == n*ratio_trace[j]-6*n-8

    def measure(K):
        assert all(i == j or adjacency[i] & (1 << j) for i in K for j in K)
        ratios = Counter(vertices[(j-i) % n] for i in K for j in K)
        data = counts(q, trace, ratios, len(K))
        for cap in (1, 2):
            excess = sum(max(0, m-cap) for a, m in ratios.items() if a != 1)
            assert data.H <= cap*edge_tail + 3*excess
        block = [[entries[(j-i) % n] for j in K] for i in K]
        assert block == list(map(list, zip(*block)))
        poly = audit["characteristic"](block)
        tick = audit["top_tick"](poly, n*q)
        return data, tick

    if selected:
        K = tuple(vertices.index(x) for x in selected)
        data, tick = measure(K)
        print_row(f"selected {selected}", q, len(K), data, tick)
        return

    # For a ratio H/D, maximal extension need not improve the objective.
    # Enumerate *all* cliques through the multiplicative identity once here.
    def extend(K, possible):
        if len(K) >= 2:
            yield K
        while possible:
            bit = possible & -possible
            possible -= bit
            i = bit.bit_length()-1
            yield from extend(K+(i,), possible & adjacency[i])

    # Finite lower cutoff .45 sqrt(q), exact integer comparison. For 125
    # it is a numerical size filter only. Retain all ties in the score bins.
    records = [(K, *measure(K)) for K in extend((0,), adjacency[0])
               if 400*len(K)**2 >= 81*q and 2*len(K)*(len(K)+1) <= q-1]
    if not records:
        print(f"q={q} no rooted cliques in the stated window")
        return
    print(f"q={q} rooted eligible={len(records)} k={sorted(set(len(v[0]) for v in records))}")
    objectives = [("tail", lambda z: Fraction(z[1].H, len(z[0])*(len(z[0])-1))),
                  ("W", lambda z: z[1].W), ("signed-tick", lambda z: z[2])]
    for label, score in objectives:
        best = max(map(score, records))
        leaders = [v for v in records if score(v) == best]
        K, data, tick = min(leaders, key=lambda z: z[0])
        values = tuple(vertices[i] for i in K)
        print_row(f"{label} {values} tied={len(leaders)}", q, len(K), data, tick)


def subfield(r):
    q = r*r
    k_max = (isqrt(2*q-1)-1)//2
    assert k_max*(k_max+1) <= (q-1)//2 < (k_max+1)*(k_max+2)
    base = audit["point_counts"](Field(r))
    trace = [0, 0]+[2*r-t*t for t in base[2:]]
    # Compare to an independent full extension-field character count at small roots.
    if r <= 19:
        assert trace == audit["square_traces"](r)
    assert all(t*t <= 4*q for t in trace)
    for k in sorted({k_max, min(k_max, 2*r//3), min(k_max, 3*r//5)}):
        if k < 2:
            continue
        K = range(1,k+1)
        inverse = {x: pow(x, -1, r) for x in K}
        ratios = Counter(y*inverse[x] % r for x in K for y in K)
        data = counts(q, trace, ratios, k)
        d = k*(k-1)
        assert (data.W-2*q*d)**2 <= 64*r*q*q*k*k
        assert (r % 4 != 1 or data.endpoints[-1] == 0)
        if r % 4 == 3:
            assert trace[r-1] == 2*r and data.endpoints[-1] >= max(0, 2*k-r+1)
        n = (q-1)//2
        # Integer matrix 8 n C, using the zero diagonal trace convention.
        block = [[0 if x == y else n*trace[y*inverse[x] % r]-6*n-8
                  for y in K] for x in K]
        assert block == list(map(list, zip(*block)))
        if r <= 19:
            tick = audit["top_tick"](audit["characteristic"](block), 8*n*q)
            top = f"{tick} exact tick"
        else:
            scaled = np.asarray(block, dtype=float)/(8*n*q)
            topvalue = eigh(scaled,
                            eigvals_only=True, subset_by_index=[k-1,k-1])[0]
            # Recover T/q off diagonal using C=T/8+bI-bJ.
            signed_trace = 8*scaled + (6+8/n)/q
            np.fill_diagonal(signed_trace, 0)
            abs_top = eigh(np.abs(signed_trace), eigvals_only=True, subset_by_index=[k-1,k-1])[0]
            top = f"{topvalue:.9f} floating, |T|/q top={abs_top:.9f} floating"
        print_row("subfield interval", q, k, data, top)


if __name__ == "__main__":
    for prime in (13, 17, 29, 37, 41, 61, 73, 97):
        small_field(Field(prime))
    small_field(Field(5, (1,1,0)))
    small_field(Field(229), (1,12,15,26,147,184,193))
    small_field(Field(457), (1,2,8,9,58,65,116,152,262,408))
    small_field(Field(853), (1,56,220,221,378,419))
    for root in (5,7,13,19,101,103,1009,1019):
        subfield(root)
    print("All exact assertions passed. Large-root signed tops are floating diagnostics.")
