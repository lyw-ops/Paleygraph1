"""Bounded replay of R290 identities. Run from the repository root."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import re
from runpy import run_path

import numpy as np
from scipy.optimize import nnls


def check_sources():
    mission = Path("coordination/missions/round-290/signed-mark-interior-payment.md")
    source_pins = re.findall(r"^- (\S+) \(SHA-256 ([a-f0-9]{64})\)$", mission.read_text(), re.M)
    assert len(source_pins) == 6
    source_pins.extend([
        ("coordination/round-289.json", "6e71ce049f998c370be761bde37f19024f8f39315fe210ea6bf0ce8b0bcd332a"),
        ("coordination/checkpoints/round-289.md", "bdc46ed6081c9695d1f02923539533781b5c9a6e0ccc6000d828e50a9ba20e4a"),
        ("research/paley-289-audit-adjoint-float.py", "0cbb35c5d7c81b974790f0d421f42e946db4b3a19d20799c036bf559d2d921af"),
    ])
    for filename, digest in source_pins:
        assert sha256(Path(filename).read_bytes()).hexdigest() == digest, filename
    print("exact: 8 mission/checkpoint pins and 1 replay-helper pin match")


def check_scalar_match():
    count = 0
    for response in map(Fraction, (-3, -1, 0, 1, 3)):
        depth = max(0, -response)
        for charge in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(4)):
            for weight in (Fraction(0), Fraction(2, 3), Fraction(1)):
                test = weight * min(1, charge / depth) if depth else 0
                work = -response * test
                assert 0 <= test <= weight
                assert work == min(weight * depth, weight * charge)
                assert work + weight * max(0, charge - depth) == weight * charge
                count += 1
    print(f"exact: {count} rational row matches")


def check_frozen_timing():
    # The frozen module leaves the last *constructed* physical fixture in s.
    # The outer loop's p, M and eta names continue over unselected records.
    data = run_path("research/paley-289-audit-adjoint-float.py")
    state = data["s"]
    assert state["p"] == 181 and state["T"] == 5 and data["late"] == [2]
    a, b, n = (state[key] for key in ("a", "b", "n"))
    m = b - max(data["late"])
    x, slope, intercept, kernel = (data[key] for key in ("x", "slope", "r", "K"))
    xi, ub, receiver = (data[key] for key in ("xi", "ub", "v"))
    beta = np.asarray(state["beta"], dtype=float)
    assert not np.any(ub) and np.linalg.norm(xi) > 0

    def backward(start, end, test):
        result = test.copy()
        for s in reversed(range(start, end)):
            result = (result + slope[s] * kernel(result)) / 2
        return result

    def step(s, vector):
        return (vector + kernel(slope[s] * vector)) / 2

    def at_time(s, end, vector):
        for t in range(s, end):
            vector = step(t, vector)
        return vector

    basis = np.zeros(n)
    basis[0] = 1
    column = kernel(basis)
    z = np.zeros(n)
    pre = x[a].copy()
    bulk = np.zeros(n)
    for s in range(a, m):
        z = step(s, z) + (intercept[s, 0] / 2) * column
        pre = step(s, pre)
        bulk_r = intercept[s].copy()
        bulk_r[0] = 0
        bulk = step(s, bulk) + kernel(bulk_r) / 2
    zb = at_time(m, b, z)
    u = backward(m, b, ub) - np.mean(
        [backward(m, b-k, xi) for k in data["late"]], axis=0)
    depth = np.maximum(-zb, 0)
    h = receiver * np.minimum(1, np.divide(beta, depth, out=np.zeros(n), where=depth > 0))
    paid = receiver @ np.minimum(beta, depth)
    remaining = receiver @ np.maximum(beta - depth, 0)
    w = u + backward(m, b, h)
    atoms = np.column_stack([
        np.sqrt(1-slope[s, 0]**2) * at_time(s+1, m, column)
        for s in range(a, m)])
    mark_coeff = intercept[a:m, 0] / (2*np.sqrt(1-slope[a:m, 0]**2))
    fit, _ = nnls(atoms, w)
    projection = atoms @ fit
    polar = w - projection
    fw_prefix = x[a] @ backward(a, m, u)
    kernels = np.array([kernel(backward(s+1, m, u))[0] for s in range(a, m)])
    direct = intercept[a:m, 0] @ kernels / 2
    max_error = max(
        abs(direct - z @ u),
        np.linalg.norm(z - atoms @ mark_coeff),
        np.linalg.norm(x[m] - pre - z - bulk),
        abs(direct - (x[m] @ u - fw_prefix - bulk @ u)),
        abs(zb @ h + paid), abs(remaining + paid - receiver @ beta),
        abs(direct - receiver @ beta - (z @ w - remaining)),
        max(0., np.max(atoms.T @ polar)), abs(polar @ projection),
        max(0., z @ w - np.linalg.norm(z)*np.linalg.norm(projection)))
    assert max_error < 1e-11
    print(f"float64 p=181 inherited timing [{a},{m}) V={receiver @ beta:.8g} "
          f"W_int={direct:.8g} signed-prefix={-fw_prefix:.8g} "
          f"cone-upper={np.linalg.norm(z)*np.linalg.norm(projection):.8g} "
          f"max-residual={max_error:.3g}")


def check_nonzero_warm_payment():
    from flint import ctx

    ctx.prec = 1024
    build = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    state = build(dict(p=2069, T=11, eta="1/200"))
    n, a, b = (state[key] for key in ("n", "a", "b"))
    q = int(a / float(state["G"]))
    m = b-q
    x, y, receiver, beta, symbol = (
        np.asarray(state[key], dtype=float) for key in ("x", "z", "v", "beta", "symbol"))

    def kernel(vector):
        return np.fft.ifft(symbol*np.fft.fft(vector)).real

    marked = np.zeros(n)
    marked[0] = 1.
    column = kernel(marked)
    warm_floor = np.full(n, 1/(n*11))
    warm_floor[0] = 1.
    z = np.zeros(n)
    transported = x[a].copy()
    for s in range(a, b):
        cold = np.sqrt(x[s]**2 + 4*marked)
        warm = np.sqrt(y[s]**2 + 4*warm_floor)
        slope = (x[s]+y[s])/(cold+warm)
        z = (z+kernel(slope*z))/2
        transported = (transported+kernel(slope*transported))/2
        if s < m:
            z += (cold[0]-slope[0]*x[s, 0])*column/2

    depth = np.maximum(-z, 0)
    h = receiver*np.minimum(1, np.divide(beta, depth, out=np.zeros(n), where=depth > 0))
    paid = receiver @ np.minimum(beta, depth)
    rest = receiver @ np.maximum(beta-depth, 0)
    total = receiver @ beta
    surrogate = receiver @ np.maximum(beta-np.maximum(-x[b]+transported, 0), 0)
    assert total > 0 and paid > 0
    assert abs(-z @ h - paid) < 1e-13 and abs(total-paid-rest) < 1e-13
    assert abs(surrogate-rest) <= np.linalg.norm(x[b]-transported-z) + 1e-13
    print(f"float64 p=2069 warm rows={np.count_nonzero((beta>0)&(receiver>0))} "
          f"q={q} V={total:.10g} matched={paid:.10g} remaining={rest:.10g}")


if __name__ == "__main__":
    check_sources()
    check_scalar_match()
    check_frozen_timing()
    check_nonzero_warm_payment()
