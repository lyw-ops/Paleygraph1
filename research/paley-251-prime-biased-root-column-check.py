"""Finite outward checks at biases -1, 0, 1. Run with PYTHONPATH=python."""
from flint import acb, arb, ctx
import numpy as np

from theta import paley_sign


def enclose(sign, width, bias):
    """Use a rounded numerical proposal and a Fourier residual for the true row."""
    n = len(sign)
    delta = arb(2 * width) / (2 * width + 1)
    row = np.zeros(n)
    for _ in range(100 * width):
        active = np.abs(row)
        active[0] = np.hypot(row[0], np.sqrt(4 - bias**2))
        update = float(delta) * np.fft.ifft(sign * np.fft.fft(active)).real
        update[0] += bias
        change = np.linalg.norm(update - row)
        row = update
        if change < 1e-14:
            break

    # Each numerator below is an integer, regardless of proposal roundoff.
    denominator = 10**15
    proposal = [arb(round(float(x) * denominator)) / denominator for x in row]
    active = [abs(x) for x in proposal]
    active[0] = (proposal[0]**2 + 4 - bias**2).sqrt()
    residual_sq = sum(
        abs(delta * int(s) * a + bias - w).upper()**2
        for s, a, w in zip(sign, acb.dft(active), acb.dft(proposal))
    ) / n
    error = (residual_sq.upper().sqrt() / (1 - delta)).upper()
    assert error < arb("1e-10")
    return proposal[0] + arb(0, error), error


def check(prime):
    sign = paley_sign(prime)
    width = 1
    while width**3 < len(sign):
        width += 1
    (minus, em), (mark, e0), (plus, ep) = [
        enclose(sign, width, bias) for bias in (-1, 0, 1)
    ]
    divided = (plus - minus) / 2 - 1
    difference = divided - mark**2 / 4
    assert difference.contains(0) and abs(difference) < arb("1e-9")
    print(f"p={prime} T={width} W_minus={minus.str(9)} m={mark.str(9)} "
          f"W_plus={plus.str(9)} B={divided.str(9)} "
          f"max_error={max(em, e0, ep).str(4)}")


if __name__ == "__main__":
    ctx.prec = 128
    for prime in (5, 13, 97, 997, 4093):
        check(prime)
