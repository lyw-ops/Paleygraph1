"""Check finite phase growth and enumerate the refined split moments."""

import json
from itertools import product
from pathlib import Path
import runpy

from flint import arb, ctx


HERE = Path(__file__).resolve().parent
ENDPOINT = runpy.run_path(str(HERE / "paley-signed-defect-endpoint-gram-check.py"))
OVERLAP = ENDPOINT["OVERLAP"]
PROFILE = ENDPOINT["PROFILE"]
TRANSFORM = ENDPOINT["TRANSFORM"]


def check_exact_bad_squares():
    prime, x = 113, 18
    n = (prime - 1) // 2

    def sign(value):
        if value % prime == 1:
            return 0
        return 1 if pow((1 - value) % prime, n, prime) == 1 else -1

    a = x * x % prime
    subgroup = {pow(a, j, prime) for j in range(4)}
    receivers = {pow(x, j, prime) for j in (1, 3, 5, 7)}
    if not (len(subgroup) == len(receivers) == 4 and
            all(pow(value, n, prime) == 1 for value in subgroup | receivers) and
            all(sign(value) == 1 for value in subgroup - {1}) and
            all(sign(value) == -1 for value in receivers)):
        raise ValueError("the exact opposite-phase signs do not certify")

    # The opposite probability is uniform on the phase-minus-one coset for a.
    psi = {pow(a, j, prime): (-1) ** j for j in range(4)}
    squares = {value * value % prime for value in receivers}
    if not all(psi.get(value, 0) == -1 for value in squares):
        raise ValueError("a synthetic squared coefficient differs from minus one")
    quotient = {x1 * pow(x2, -1, prime) % prime for x1 in squares for x2 in squares}
    # The same-sign row has coefficients 1/4 on the four receivers.
    scaled_energy = len(receivers)
    current = quotient
    sizes = [len(current)]
    for _ in range(4):
        images = {h * value % prime for h in current for value in receivers}
        next_set = {h * h2 * q % prime for h in current for h2 in current for q in quotient}
        squared_images = {value * value % prime for value in images}
        if not (all(psi.get(h, 0) == 1 for h in current | next_set) and
                16 * len(images) >= len(current) * scaled_energy and
                squared_images <= {a * h % prime for h in next_set} and
                32 * len(next_set) >= len(current) * scaled_energy):
            raise ValueError("an exact growth inequality failed")
        current = next_set
        sizes.append(len(current))
    return {"synthetic_prime": prime, "receiver_size": len(receivers), "layer_sizes": sizes}


def check_moments(sign, side, v, early, later, root_n):
    n = len(sign)
    _, u_s, x_s, tau_s = early
    _, u_d, x_d, tau_d = later
    phi_s, phi_d = [TRANSFORM(row, n, root_n) for row in (u_s, u_d)]
    early_cut, late_cut = arb(1) / 50, arb(1) / 5
    z_s = [root_n * tau_s / x_s * value for value in phi_s]
    z_d = [root_n * tau_d / x_d * abs(value) for value in phi_d]
    reps = [i for i in range(1, n // 2) if sign[i] == side and
            z_s[i] > early_cut and z_d[i] > late_cut][:6]
    if len(reps) != 6:
        raise ValueError("too few certified two-element orbits")
    q_sites = {i: value for i, value in v.items() if i != 0}
    waves = [[2 * phi_d[i] / root_n * (arb.pi() * (2 * i * h % (2 * n)) / n).cos()
              for h in q_sites] for i in reps]
    orbit_columns = list(zip(*waves))
    q_weights = list(q_sites.values())
    amplitude = sum(q * sum(value * value for value in column).sqrt()
                    for q, column in zip(q_weights, orbit_columns))

    samples = []
    for bits in product((-1, 1), repeat=len(reps)):
        samples.append(sum(q * abs(sum(bit * value for bit, value in zip(bits, column)))
                           for q, column in zip(q_weights, orbit_columns)))
    mean = sum(samples) / len(samples)
    second = sum(sample * sample for sample in samples) / len(samples)
    if not (mean > amplitude / arb(3).sqrt() and second < amplitude * amplitude):
        raise ValueError("the refined first and second moment bounds are unverified")
    successes = sum(sample > amplitude / (2 * arb(3).sqrt()) for sample in samples)
    if not 12 * successes > len(samples):
        raise ValueError("the uniform probability allowance is unverified")
    return {
        "mean_over_amplitude": str(mean / amplitude),
        "second_over_amplitude_squared": str(second / (amplitude * amplitude)),
        "certified_splits": successes,
        "enumerated_splits": len(samples),
    }


if __name__ == "__main__":
    ctx.prec = 192
    print(json.dumps(check_exact_bad_squares()), flush=True)
    prime = 997
    witnesses = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((row for row in witnesses if row["p"] == prime), key=lambda row: row["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](len(sign))).sqrt()
    for side, denominator in ((1, 4096), (-1, 1024)):
        guess = float(theta[side][0]) / float(root_n) - 1 / (denominator * float(root_T))
        endpoint, v = ENDPOINT["certify_endpoint"](sign, side, guess, root_n)
        rows = [OVERLAP["SHIFTS"]["contact"](sign, side, endpoint - offset / root_T, root_n)
                for offset in (arb(1) / 16, arb(1) / 2)]
        print(json.dumps({"prime": prime, "sign": side,
                          **check_moments(sign, side, v, *rows, root_n)}), flush=True)
