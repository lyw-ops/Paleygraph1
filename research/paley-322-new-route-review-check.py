"""Binary64 controls for the R322 static Fourier dispersion question."""

import json
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import linprog


construction_a = runpy.run_path(
    str(Path(__file__).with_name("paley-194-nsuniv-field.py"))
)["construction_a"]


def cells(p, degree, side):
    q = p**degree
    n = (q - 1) // 2
    _, exp, log = construction_a(p, degree)
    powers = np.array([p**i for i in range(degree)])
    digits = (exp[:, None] // powers) % p
    diff = (-digits) % p
    diff[:, 0] = (1 - digits[:, 0]) % p
    complement = log[diff @ powers]
    allowed = {
        j for j in range(1, n)
        if (-1)**int(complement[2*j] % 2) == side
    }
    # The six-element orbit is in the ambient field. Intersect it with
    # the allowed support, including when reversal splits the orbit.
    remaining = set(allowed)
    groups = []
    while remaining:
        j = min(remaining)
        orbit = {2*j}
        front = list(orbit)
        while front:
            h = front.pop()
            for g in ((-h) % (q - 1), int(complement[h])):
                assert g > 0
                if g not in orbit:
                    orbit.add(g)
                    front.append(g)
        group = sorted(h // 2 for h in orbit if h % 2 == 0 and h // 2 in allowed)
        assert set(group) <= remaining and len(orbit) <= 6
        groups.append(group)
        remaining.difference_update(group)
    return groups


def packet_dictionary(n, root):
    modes = np.arange(1, n)
    folded = np.minimum(modes, n - modes)
    columns = []
    for h in range(1, int(1.01 * root) + 1):
        if n % h:
            continue
        for t in range(h // 2 + 1):
            selected = folded[modes % h == t]
            if selected.size:
                weights = np.bincount(selected, minlength=n // 2 + 1)[1:]
                columns.append(weights / selected.size)
    return np.column_stack(columns)


def minimum_dispersion(orbit_means, sizes, root):
    signed_sum = sizes @ orbit_means / root
    if min(signed_sum) > -0.49:
        return None
    nvars = len(signed_sum)
    count = len(sizes)
    eye = np.eye(count)
    cols = np.ones(count)
    rows = np.block([[orbit_means, -cols[:, None], -eye],
                     [-orbit_means, cols[:, None], -eye]])
    rows = np.vstack([rows, np.r_[signed_sum, np.zeros(1 + count)]])
    rhs = np.r_[np.zeros(2 * count), -0.49]
    mass = np.r_[np.ones(nvars), np.zeros(1 + count)]
    objective = np.r_[np.zeros(nvars + 1), sizes / root]
    fit = linprog(objective, A_ub=rows, b_ub=rhs, A_eq=[mass], b_eq=[1],
                  bounds=[(0, None)] * nvars + [(None, None)] + [(0, None)] * count,
                  method="highs")
    if not fit.success:
        raise RuntimeError(fit.message)
    assert np.max(rows @ fit.x - rhs) < 1e-7 and abs(mass @ fit.x - 1) < 1e-7
    return float(fit.fun)


def diagnostic(p, degree, side):
    q = p**degree
    n = (q - 1) // 2
    groups = cells(p, degree, side)
    sizes = np.array([len(group) for group in groups])
    assert sum(sizes) == (n - 1 - side) // 2
    k = np.arange(1, n // 2 + 1)
    table = np.cos(2 * np.pi * np.arange(n) / n)
    orbit_means = np.stack([
        table[(k[:, None] * group) % n].mean(axis=1) for group in groups
    ])
    root = np.sqrt(q)
    signed_sum = (sizes @ orbit_means) / root
    packet_means = orbit_means @ packet_dictionary(n, root)
    # A computable subclass of the proposed hybrid law. The exceptional
    # pair minimizes the uncorrected character sum, independently of the LP.
    hybrid_means = np.column_stack([packet_means, orbit_means[:, np.argmin(signed_sum)]])
    result = dict(p=p, degree=degree, q=q, side=side, cells=len(groups),
                  minimum_character_sum=float(min(signed_sum)),
                  packet_minimum_character_sum=float(min(sizes @ packet_means / root)),
                  packet_minimum_dispersion=minimum_dispersion(packet_means, sizes, root),
                  hybrid_subclass_minimum=minimum_dispersion(hybrid_means, sizes, root))
    if min(signed_sum) > -0.49:
        return dict(result, minimum_dispersion=None, status="empty strip")

    # One explicit separating vector, chosen without the LP optimizer.
    # Unfold conjugate pairs so the starting measure is uniform on modes.
    weights = np.where(2*k == n, 1, 2) * (signed_sum <= -0.45)
    seed = orbit_means @ (weights / weights.sum())
    raw = np.sign(seed - np.average(seed, weights=sizes))
    probe = (raw - np.average(raw, weights=sizes)) / 2
    response = (sizes * probe) @ orbit_means / root
    probe_fit = linprog(response, A_ub=[signed_sum], b_ub=[-0.49],
                        A_eq=[np.ones(len(k))], b_eq=[1], method="highs")
    assert probe_fit.success
    result["fixed_probe_margin"] = float(probe_fit.fun)

    return dict(result, minimum_dispersion=minimum_dispersion(orbit_means, sizes, root),
                status="binary64 optimum")


if __name__ == "__main__":
    for p, degree in [(101, 1), (401, 1), (1009, 1), (11, 2), (19, 2),
                      (29, 2), (31, 2), (5, 3)]:
        for side in (1, -1):
            print(json.dumps(diagnostic(p, degree, side), sort_keys=True))
