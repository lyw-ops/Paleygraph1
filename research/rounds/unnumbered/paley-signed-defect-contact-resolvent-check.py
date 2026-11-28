"""Check the complementary support inverse on the pinned numerical contacts."""

import json
from math import sqrt
from pathlib import Path
import runpy

from flint import arb, ctx
import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
TRANSPORT = runpy.run_path(str(HERE / "paley-signed-defect-contact-transport-check.py"))
PROFILE = TRANSPORT["PROFILE"]


def check(sign, side, a, steps):
    n = len(sign)
    b, q, u, f, m = TRANSPORT["contact"](sign, side, a, steps)
    x = u[0]
    on_support = b > 1e-10
    S, C = np.flatnonzero(on_support), np.flatnonzero(~on_support)
    assert C[0] == 0
    column = fft.ifft(sign == -side).real
    projector = column[(np.arange(n)[:, None] - np.arange(n)) % n]
    A = projector[np.ix_(S, S)]
    L = projector[np.ix_(C, S)]
    G = np.eye(len(C)) - projector[np.ix_(C, C)]
    e = np.zeros(len(C))
    e[0] = 1
    j_C, j_S = np.full(len(C), 1 / sqrt(n)), np.full(len(S), 1 / sqrt(n))
    eigen_A, vectors_A = np.linalg.eigh(A)
    null = vectors_A[:, eigen_A <= 1e-9]
    homogeneous = null @ (null.T @ j_S)
    eigen_G, vectors_G = np.linalg.eigh(G)
    present = eigen_G > 1e-9
    values, basis = eigen_G[present], vectors_G[:, present]
    root_coordinates = basis.T @ e
    mass_coordinates = basis.T @ j_C
    inverse_root = basis @ (root_coordinates / values)
    rooted = np.dot(root_coordinates**2, (1 - values) / values)
    mass = np.dot(homogeneous, homogeneous)
    predicted = -x * (L.T @ inverse_root) - (a / m) * homogeneous
    Q = q[C] + (1 + m*x) * e
    B0 = np.dot(j_C, inverse_root)
    residuals = {
        "support_error": np.linalg.norm(f[S] - predicted),
        "energy_error": abs(np.dot(f, f) - x**2 * rooted - (a/m)**2 * mass),
        "block_error": max(np.linalg.norm(G @ Q - a*j_C - m*x*e),
                           np.linalg.norm(L.T @ Q + a*j_S + m*f[S])),
        "mark_error": abs(a * B0 + m*x*rooted - 1),
        "mass_error": abs(np.dot(mass_coordinates**2, 1 / values) - (1 - mass)),
    }
    assert max(residuals.values()) < 1e-5 and np.linalg.norm(vectors_G[:, ~present].T @ e) < 1e-10
    return {**{name: float(value) for name, value in residuals.items()},
            "support_size": len(S), "kernel_dimension": null.shape[1],
            "rooted_energy": float(x*x*rooted), "homogeneous_energy": float((a/m)**2*mass)}


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in saved if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    scale = PROFILE["cube_ceiling"](len(sign))
    for side in (1, -1):
        lo = PROFILE["rational_ball"](theta[side][0]) / root_n
        hi = root_n / PROFILE["rational_ball"](theta[-side][0])
        endpoint = float(lo.union(hi).mid())
        for offset in (.25, .5):
            result = check(sign, side, endpoint - offset / sqrt(scale), 8192)
            print(json.dumps({"prime": prime, "side": side, "offset": offset, **result}), flush=True)
