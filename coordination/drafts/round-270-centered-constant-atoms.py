"""Outward orbit and constant-atom checks for six actual Paley primes."""

from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import arb, arb_mat, ctx
import numpy as np


PRIMES = (53, 97, 181, 389, 997, 2417)
ROOT = Path(__file__).resolve().parents[2]
prime_field_generator = run_path(str(ROOT / "python/theta.py"))["prime_field_generator"]


def column(values):
    return arb_mat([[value] for value in values])


def modular_ranks(matrix, prime):
    """Return the ranks before and after the last column is included."""
    modulus_array = np.array(matrix, dtype=np.int64)
    rank = 0
    for index in range(modulus_array.shape[1]):
        previous_rank = rank
        pivots = np.flatnonzero(modulus_array[rank:, index])
        if len(pivots) == 0:
            continue
        pivot = rank + pivots[0]
        modulus_array[[rank, pivot]] = modulus_array[[pivot, rank]]
        pivot_inverse = pow(int(modulus_array[rank, index]), -1, prime)
        modulus_array[rank, index:] *= pivot_inverse
        modulus_array[rank, index:] %= prime
        correction = modulus_array[rank+1:, index, None] * modulus_array[rank, index:]
        modulus_array[rank+1:, index:] -= correction
        modulus_array[rank+1:, index:] %= prime
        rank += 1
    return previous_rank, rank


def check(prime):
    n = (prime-1)//2
    half = n//2
    generator = prime_field_generator(prime)
    T = next(time for time in range(1, n+1) if time**3 >= n)
    subgroup = [pow(generator, 2*i, prime) for i in range(n)]
    assert len(set(subgroup)) == n
    multiplier = [0] + [
        1 if pow((1-subgroup[k]) % prime, n, prime) == 1 else -1
        for k in range(1, n)
    ]
    assert multiplier[1:] == multiplier[:0:-1]
    cosine = [(arb(2*i)/n).cos_pi() for i in range(n)]
    kernel = [
        sum(value*cosine[(i*k) % n] for k, value in enumerate(multiplier))/n
        for i in range(n)
    ]
    even_kernel = arb_mat([
        [kernel[(i-k) % n] + (kernel[(i+k) % n] if 0 < k < half else 0)
         for k in range(half+1)]
        for i in range(half+1)
    ])
    state = column([0]*(half+1))
    warm = column([0]*(half+1))
    occupations = column([0]*(half+1))
    prefix_time = isqrt(T)
    cold_history = []
    for time in range(4*T):
        cold_history.append(state)
        activation = column([(state[0, 0]**2+4).sqrt()] +
                            [abs(state[i, 0]) for i in range(1, half+1)])
        state = (state + even_kernel*activation)/2
        warm_activation = column([(warm[0, 0]**2+4).sqrt()] + [
            (warm[i, 0]**2+arb(4)/(n*T)).sqrt() for i in range(1, half+1)
        ])
        if time > prefix_time:
            occupations += (warm+warm_activation)/2
        warm = (warm + even_kernel*warm_activation)/2
    assert all(state[i, 0] > 0 or state[i, 0] < 0 for i in range(1, half+1))
    negative_sites = [i for i in range(1, half+1) if state[i, 0] < 0]
    plus_frequencies = [k for k in range(1, half+1) if multiplier[k] > 0]
    prefix = cold_history[prefix_time]
    threshold = arb(4*T-prefix_time)/(200*arb(n).sqrt())
    untruncated = [-state[i, 0]-abs(prefix[i, 0])-occupations[i, 0]-threshold
                   for i in range(1, half+1)]
    assert all(value > 0 or value < 0 for value in untruncated)
    hinge = [arb(0)] + [value if value > 0 else arb(0) for value in untruncated]
    support = [i for i in range(1, half+1) if hinge[i] > 0]
    assert set(support) <= set(negative_sites)
    hinge_norm = sum(arb(1 if i == half else 2)*hinge[i]**2 for i in support).sqrt()
    assert hinge_norm > 0
    visits = [cold_history[time][i, 0]
              for time in range(prefix_time+1, 4*T) for i in support]
    assert all(value > 0 or value < 0 for value in visits)
    positive_visits = sum(value > 0 for value in visits)

    # The unweighted entries are twice the corresponding real cosine entries.
    modular = [
        [(subgroup[i*k % n]+subgroup[-i*k % n]) % prime for k in plus_frequencies] + [1]
        for i in negative_sites
    ]
    rank, augmented = modular_ranks(modular, prime)
    assert rank == min(len(negative_sites), len(plus_frequencies))
    if rank == len(negative_sites):
        assert augmented == rank
        atom = arb(0)
        pairing = arb(0)
    else:
        assert augmented == rank+1
        row_weights = [arb(1 if i == half else 2).sqrt() for i in negative_sites]
        frequency_weights = [(arb(1 if k == half else 2)/n).sqrt()
                             for k in plus_frequencies]
        constant = column(w/arb(n).sqrt() for w in row_weights)
        restricted = arb_mat([
            [row_weights[i]*cosine[(site*k) % n]*frequency_weights[j]
             for j, k in enumerate(plus_frequencies)]
            for i, site in enumerate(negative_sites)
        ])
        coefficients = (restricted.transpose()*restricted).solve(restricted.transpose()*constant)
        residual = constant-restricted*coefficients
        atom = (residual.transpose()*residual)[0, 0]
        assert atom > 0
        receiver = column(weight*hinge[i]/hinge_norm
                          for weight, i in zip(row_weights, negative_sites))
        pairing = (residual.transpose()*receiver)[0, 0]
        assert pairing > 0 or pairing < 0

    print(f"{prime=} {T=} rows={len(negative_sites)} cols={len(plus_frequencies)} "
          f"{rank=} {augmented=} atom={atom.str(15)} "
          f"scaled_atom={(atom*arb(T)*arb(T).sqrt()).str(13)} "
          f"{positive_visits=} hinge={hinge_norm.str(13)} "
          f"hinge_pairing={pairing.str(13)}", flush=True)


if __name__ == "__main__":
    ctx.prec = 384
    for p in PRIMES:
        check(p)
