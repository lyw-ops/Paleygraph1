"""Replay the mixed-coset Fourier and signed exterior identities."""

from runpy import run_path

from flint import acb, arb, ctx


def replay(case, classes):
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    p, n, K, gen, s, dot = (case[key] for key in ("p", "n", "K", "gen", "symbol", "dot"))
    sqp = arb(p).sqrt()
    m0 = n/sqp
    first, second = classes
    overlap = first & second
    cover = first | second
    m, anchor = len(cover), min(cover)

    def equal(left, right):
        error = left-right
        assert error.contains(0) and abs(error) < tolerance, error

    def anchored_transform(sites):
        return [value.conjugate()/m for value in acb.dft(
            [one if (i+anchor) % n in sites else zero for i in range(n)])]

    first_transform = anchored_transform(first)
    second_transform = anchored_transform(second)
    intersection_transform = anchored_transform(overlap)
    combined = anchored_transform(cover)
    for sites, transform in ((first, first_transform), (second, second_transform),
                             (overlap, intersection_transform)):
        if sites:
            for i, value in enumerate(transform):
                if i % len(sites):
                    equal(abs(value), zero)
    for observed, a, b, both in zip(combined, first_transform, second_transform,
                                    intersection_transform, strict=True):
        equal(abs(observed-a-b+both), zero)
    overlap_error = sum((abs(value)**2 for value in intersection_transform), zero)
    equal(overlap_error, arb(n*len(overlap))/m**2)

    residues = [pow(gen, 2*j, p) for j in range(n)]
    character = [int(pow(j, n, p)) for j in range(p)]
    character = [-1 if value == p-1 else value for value in character]
    additive = [sum((character[(x-y) % p]*value
                     for y, value in zip(residues, combined, strict=True)), acb(0))/sqp
                for x in residues]
    norm2 = sum((abs(value)**2 for value in combined), zero)
    equal(norm2, arb(n)/m)
    rayleigh = sum(((x.conjugate()*y).real for x, y in zip(combined, additive, strict=True)), zero)/norm2
    kernel = case["ker"]
    row = m0*sum((kernel[(i-anchor) % n] for i in cover), zero)/m
    equal(rayleigh, row)
    rectangle = m0*sum((kernel[(i-j) % n] for i in cover for j in cover), zero)/m**2
    for sign in (-1, 1):
        defect = 1-sign*rectangle
        multiplicative = sum(((1-sign*s_i)*abs(value)**2
                              for s_i, value in zip(s, combined, strict=True)), zero)/norm2
        equal(multiplicative, 1-(m/m0)*(1-defect))

    def restrict(vector, sites):
        return [entry if i in sites else zero for i, entry in enumerate(vector)]

    def exterior_return(field, sites):
        core = restrict(field, sites)
        outside = restrict(field, set(range(n))-sites)
        assert any(x > zero for x in core)
        positive = [(c+k-sum(core, zero)/n)/2 for c, k in zip(core, K(core), strict=True)]
        phase = [x+k for x, k in zip(field, K(field), strict=True)]
        coherent_energy = 2*dot(positive, positive)+(sum(core, zero)**2)/n
        exact_return = -dot(K(core), outside)
        equal(exact_return, coherent_energy-dot(core, phase))
        return exact_return, coherent_energy, dot(core, phase)

    terminal = exterior_return(case["neg"][case["b"]], cover)
    receiver = cover.intersection(case["S"])
    assert receiver
    for i in receiver:
        equal(case["U"][i], case["gap"][i]+case["theta"]+case["omega"][i]
              +case["x"][case["a"]][i].max(zero))
    displacement = exterior_return(case["U"], receiver)
    print("p=181 mixed cover", len(cover), "intersection", len(overlap), "receiver rows", len(receiver),
          "relative overlap error", (overlap_error/norm2).str(9))
    print("terminal return, gap term, phase correction:", *(v.str(11) for v in terminal))
    print("displacement return, gap term, phase correction:", *(v.str(11) for v in displacement))


if __name__ == "__main__":
    ctx.prec = 1024
    build = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    case = build(dict(p=181, T=5, eta="1/200"))
    n = case["n"]
    for first_offset, second_offset in ((3, 3), (8, 29)):
        replay(case, (set(range(first_offset, n, 18)), set(range(second_offset, n, 30))))
