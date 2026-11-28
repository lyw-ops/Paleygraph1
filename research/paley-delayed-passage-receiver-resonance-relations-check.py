"""Enumerate common-product frequency slices on small prime Paley kernels."""

from itertools import product
import json
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-double-distinct-sixth-check.py"))
GRAPH_CASES = (
    ((0, 0),),
    ((0, 0), (0, 1)),
    ((0, 0), (0, 1), (0, 2)),
    ((0, 0), (0, 1), (1, 0), (1, 1)),
    ((0, 0), (0, 1), (1, 1), (2, 1), (2, 2)),
    tuple(product(range(3), repeat=2)),
)


def sum_by_slots(triples, slots, coefficients):
    values, index = np.unique(triples[:, slots], return_inverse=True, axis=0)
    grouped = np.zeros(len(values), dtype=complex)
    np.add.at(grouped, index, coefficients)
    return values, grouped


def replay(prime):
    n, half_sign = BASE["ORBIT"]["field"](prime)
    sign = BASE["FULL"](half_sign)
    triples = np.array(list(product(range(n), repeat=3)))
    orbits = np.minimum(triples, -triples % n)
    keep = np.all(np.diff(np.sort(orbits, axis=1), axis=1) != 0, axis=1)
    triples = triples[keep]
    modes = triples.sum(axis=1) % n
    kernel_factors = np.prod(sign[triples], axis=1) / n**2.5
    left = kernel_factors * np.exp(-2j * np.pi * (triples @ [1, 2, 4]) / n)
    right = kernel_factors * np.exp(-2j * np.pi * (triples @ [0, 5, 7]) / n)
    error = 0.0
    max_degree = 0
    largest_intersection = 0
    for d in range(n):
        local = triples[modes == d]
        u, v = left[modes == d], right[modes == d]
        terms = np.outer(u, v.conj())
        z = np.arange(n)[:, None]
        w = z.T
        difference = (w - z) % n
        inverse_difference = (w + z) % n
        relation = (difference == 0) | (difference == d)
        relation |= (inverse_difference == 0) | (inverse_difference == (2 * d) % n)
        degree = max(relation.sum(axis=0).max(), relation.sum(axis=1).max())
        max_degree = max(max_degree, degree)
        edges = {(a, b): relation[local[:, a, None], local[None, :, b]]
                 for a, b in product(range(3), repeat=2)}
        for graph in GRAPH_CASES:
            direct_mask = np.logical_and.reduce([edges[edge] for edge in graph])
            largest_intersection = max(largest_intersection, int(direct_mask.sum()))
            direct = terms[direct_mask].sum()
            left_slots = sorted({a for a, _ in graph})
            right_slots = sorted({b for _, b in graph})
            lvals, first = sum_by_slots(local, left_slots, u)
            rvals, second = sum_by_slots(local, right_slots, v)
            adjacency = np.logical_and.reduce([
                relation[lvals[:, left_slots.index(a), None], rvals[None, :, right_slots.index(b)]]
                for a, b in graph
            ])
            assert adjacency.sum(axis=0).max() <= degree**min(len(left_slots), 2)
            assert adjacency.sum(axis=1).max() <= degree**min(len(right_slots), 2)
            grouped = first @ adjacency @ second.conj()
            error = max(error, abs(direct - grouped))
    assert error < 1e-12 and largest_intersection > 0
    return {"prime": prime, "max_degree": int(max_degree), "graphs": len(GRAPH_CASES),
            "grouping_error": float(error), "largest_intersection": largest_intersection}


if __name__ == "__main__":
    for p in (29, 37, 41):
        print(json.dumps(replay(p)), flush=True)
