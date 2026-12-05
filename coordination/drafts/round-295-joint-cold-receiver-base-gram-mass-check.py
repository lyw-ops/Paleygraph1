"""Replay the receiver-side Gram mass and cold-lag lower bound on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-two-block-gram-overlap-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    fields = ("n", "a", "b", "ell", "states", "state", "persistent_negative", "masks", "minus",
              "identity", "column", "dot", "check_zero")
    with redirect_stdout(StringIO()):
        data = observe(prior["main"], fields)
    n, a, b, ell, states, state, Z, masks, Q, identity, column, dot, check_zero = (data[key] for key in fields)
    assert (n, a, b, len(Z)) == (90, 2, 20, 40)
    complement = identity-Q
    sites = sorted(Z)
    # Positive pivots of the compression certify that no negative Fourier
    # vector is supported in this fixture's persistent negative set.
    schur = [[complement[i, j] for j in sites] for i in sites]
    for offset in range(len(sites)):
        pivot = schur[offset][offset]
        assert pivot.lower() > 0
        for row in range(offset+1, len(sites)):
            coefficient = schur[row][offset]/pivot
            for col in range(offset+1, len(sites)):
                schur[row][col] -= coefficient*schur[offset][col]

    receiver = column(state["v"])
    f = Q*receiver
    check_zero(dot(receiver, receiver)-1)
    lam = one/arb(5).sqrt()
    masses, amplitudes, norm_squares, dissipations = [], [], [], []
    for s, mask in zip((1, 0), masks, strict=True):
        lag = states[s+ell]-states[s]
        velocity = states[s+ell+1]-states[s+1]-lag
        y = Q*lag
        dissipation = -dot(lag, velocity)
        gram = Q*mask*Q
        shifted_mass = lam*dot(f, (gram+lam*identity).solve(f))
        actual_energy = dot(y, gram*y)
        assert (2*dissipation-actual_energy).lower() > 0
        amplitude = -dot(f, y)
        assert amplitude.lower() > 0
        exact_denominator = dot(y, y)+actual_energy/lam
        dynamic_denominator = dot(lag, lag)+2*dissipation/lam
        assert shifted_mass.lower() > (amplitude*amplitude/exact_denominator).upper()
        assert dynamic_denominator.lower() > exact_denominator.upper()

        negative_sites = [i for i in range(n) if mask[i, i] == 0]
        assert set(state["S"]).issubset(negative_sites)
        receiver_subvector = column([receiver[i, 0] for i in negative_sites])
        shifted_physical = arb_mat([[complement[i, j]+(lam if i == j else zero) for j in negative_sites]
                                    for i in negative_sites])
        physical_mass = lam*dot(receiver_subvector, shifted_physical.solve(receiver_subvector))
        check_zero(shifted_mass-(1+lam)*physical_mass+lam)
        masses.append(shifted_mass)
        amplitudes.append(amplitude)
        norm_squares.append(dot(lag, lag))
        dissipations.append(dissipation)
        print("start", s, "receiver mass", shifted_mass.str(13),
              "actual lag lower bound", (amplitude*amplitude/dynamic_denominator).str(13))

    average = sum(masses, zero)/len(masses)
    amplitude_floor = min(value.lower() for value in amplitudes)
    state_ceiling = max(value.upper() for value in norm_squares)
    mean_loss = sum(dissipations, zero)/len(dissipations)
    common_bound = amplitude_floor*amplitude_floor/(state_ceiling+2*mean_loss/lam)
    assert average.lower() > common_bound.upper()
    print("persistent zero dimension", 0)
    print("mean shifted receiver mass", average.str(13))
    print("mean certified lower bound", common_bound.str(13))


if __name__ == "__main__":
    main()
