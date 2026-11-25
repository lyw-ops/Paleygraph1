"""Bounded floating checks of the R199 masked sparse-character LP. Run with .venv/bin/python -B."""

import importlib.util
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


source = Path(__file__).with_name("paley-194-audit-theta.py")
spec = importlib.util.spec_from_file_location("paley_194_field", source)
field_tools = importlib.util.module_from_spec(spec)
spec.loader.exec_module(field_tools)


def check_gauss_ratios(p, degree, generator, lambdas):
    q, _, multiply, _ = field_tools.field(p, degree)
    n = (q - 1) // 2
    powers = [1]
    for _ in range(q - 2):
        powers.append(multiply(powers[-1], generator))
    assert len(set(powers)) == q - 1
    # In the archive polynomial encoding, the constant coefficient x mod p
    # is an additive functional with value 1 at the field element 1.
    psi = np.exp(2j * np.pi * (np.array(powers) % p) / p)
    gauss = np.fft.ifft(psi) * (q - 1) / np.sqrt(q)
    assert abs(abs(gauss[n].real) - 1) < 1e-10
    assert abs(gauss[n].imag) < 1e-10
    for j in range(1, q - 1):
        if j != n:
            prediction = gauss[n].real * (gauss[j] / gauss[(j + n) % (q - 1)]).real
            assert abs(lambdas[j % n] / np.sqrt(q) - prediction) < 1e-10


def check_field(p, degree):
    q, n, _, generator, signs = field_tools.sign_sequence(p, degree)
    indices = np.arange(n)
    t = np.sqrt(q)
    mask = signs == -1
    assert not mask[0] and mask.sum() == n // 2
    assert np.array_equal(signs, signs[-indices])
    lambdas = np.fft.fft(signs).real
    assert abs(lambdas[0] + 1) < 1e-10
    check_gauss_ratios(p, degree, generator, lambdas)
    # One column per inversion orbit. A coefficient of a two-site orbit
    # multiplies eta_h + eta_{-h}. All frequencies constrain every LP.
    orbits = [tuple(sorted({j, (-j) % n})) for j in range(n // 2 + 1)]
    masked_columns = []
    for orbit in orbits:
        physical = sum(np.cos(2 * np.pi * ((h * indices) % n) / n) for h in orbit)
        masked_columns.append(mask * physical / t)
        exact_formula = sum(
            (n * ((indices + h) % n == 0) - 1 - lambdas[(indices + h) % n]) / (2 * t)
            for h in orbit
        )
        assert np.max(abs(np.fft.fft(masked_columns[-1]) - exact_formula)) < 1e-9
    physical_matrix = np.array(masked_columns).T
    matrix = np.fft.fft(physical_matrix, axis=0).real

    def max_mass(support):
        fft = matrix[:, support]
        opt = linprog(-fft[0], A_ub=-fft, b_ub=np.ones(n),
                      bounds=(None, None), method="highs")
        assert opt.success, opt.message
        row = physical_matrix[:, support] @ opt.x
        row[0] += 1
        assert row[0] == 1 and np.all(row[(~mask) & (indices != 0)] == 0)
        assert np.max(abs(row - row[-indices])) < 1e-9
        spectrum = np.fft.fft(row)
        assert np.max(abs(spectrum.imag)) < 1e-9
        assert spectrum.real.min() > -1e-8 and abs(row.sum() - (1 - opt.fun)) < 1e-8
        return row.sum()

    constant = max_mass([0])
    # All maximal inversion-stable supports of weight <= 3 are either the
    # two singletons together or a two-site orbit and one singleton.
    singles = [j for j, orbit in enumerate(orbits) if len(orbit) == 1]
    doubles = [j for j, orbit in enumerate(orbits) if len(orbit) == 2]
    supports = list(combinations(singles, 2)) + [(j, h) for j in singles for h in doubles]
    best3 = max(max_mass(list(support)) for support in supports)
    full = max_mass(list(range(len(orbits))))
    benchmark = (t + 1) / 2
    baseline_row = mask.astype(float) * 2 / (t + 1)
    baseline_row[0] = 1
    assert abs(baseline_row.sum() - benchmark) < 1e-10
    assert np.fft.fft(baseline_row).real.min() > -1e-9
    assert benchmark <= constant + 1e-8 <= best3 + 2e-8 <= full + 3e-8
    if degree == 2:
        assert abs(full - benchmark) < 1e-8
    print(f"{p}^{degree:1} {benchmark:12.7f} {constant:12.7f} {best3:12.7f} "
          f"{full:12.7f} {n / best3:12.7f}")


if __name__ == "__main__":
    print("field    explicit_M     constant           M3       full_M         n/M3")
    for field in ((5, 1), (13, 1), (17, 1), (29, 1), (41, 1), (101, 1),
                  (3, 2), (5, 2), (7, 2), (5, 3)):
        check_field(*field)
