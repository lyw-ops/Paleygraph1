"""Fixed controls for the two compressed trace tests and the common-link count."""

from collections import Counter
from fractions import Fraction
from pathlib import Path
from runpy import run_path

import numpy as np


FIELD = run_path(str(Path(__file__).with_name("paley-194-nsuniv-field.py")))
ORDERS = ((3, 2), (13, 1), (17, 1), (5, 2), (29, 1), (41, 1), (7, 2), (5, 3))


def check(p, k):
    q = p**k
    n = (q - 1) // 2
    degree = (q - 5) // 4
    sign, _ = FIELD["sign_a"](p, k)
    other, _ = FIELD["sign_b"](p, k)
    assert FIELD["find_multiplier"](sign, other) is not None
    assert int(sum(map(int, sign))) == -1
    edges = {i for i, s in enumerate(sign) if s == 1}
    assert len(edges) == degree and edges == {(-i) % n for i in edges}
    common = {i: sum((j - i) % n in edges for j in edges) for i in edges}
    total = sum(common.values())
    # Exact comparison of the constant-edge witness at T=sqrt(q)-1 after (4).
    left = degree**2 - total
    right = 3 * degree**2 - 2 * total
    assert left > 0 and right >= 0 and q * left**2 >= right**2
    if k == 2:
        # The subfield is the unique multiplicative subgroup of order p-1.
        index = n // (p - 1)
        square_lhs = degree + sum(c for i, c in common.items() if i % index == 0)
        assert square_lhs <= degree * (p - 2)
    else:
        square_lhs = None

    # The spectral column and these direct matrix pairings are floating diagnostics.
    t = np.sqrt(q)
    differences = (np.arange(n)[None, :] - np.arange(n)[:, None]) % n
    s_matrix = sign[differences].astype(float)
    identity = np.eye(n)
    ones = np.ones((n, n))
    complement = (s_matrix == -1).astype(float)
    ell = -np.linalg.eigvalsh(complement)[0]
    hoffman = n * ell / (n / 2 + ell)
    for T in (1.0, hoffman, t - 1, t):
        gram_trial = identity + (T - 1) / degree * (s_matrix == 1)
        for sigma in (-1, 1):
            projector = (identity - ones / q + sigma * s_matrix / t) / 2
            raw = np.sum(projector * gram_trial) / n
            assert abs(raw - (1 - T / q + sigma * (T - 1) / t) / 2) < 1.e-11
            h = (t - sigma)**2 / (4 * q)
            centered = 2 * np.sum((projector - h * ones / n) * gram_trial) / n
            expected = (t - sigma) / t * (1 + sigma * T / (t + sigma))
            assert abs(centered - expected) < 1.e-11
    print(q, n, degree, sorted(Counter(common.values()).items()),
          Fraction(total, degree), square_lhs, f"{hoffman:.9f}")


if __name__ == "__main__":
    print("q n d edge-codegree-histogram mean square-witness-link-sum Hoffman(float)")
    for p, k in ORDERS:
        check(p, k)
