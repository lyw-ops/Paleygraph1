"""Check the critical parallel-coset compression and ordinary doubling signs."""

from runpy import run_path

from flint import acb, arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    control = run_path("coordination/drafts/round-296-square-order-control-check.py")

    def equal(left, right):
        error = left-right
        assert error.contains(0) and abs(error) < tolerance, error

    def check_doubling(signs):
        d = len(signs)
        assert d % 2 == 0
        for j, sign in enumerate(signs):
            assert sign*signs[(j+d//2) % d] == signs[2*j % d]

    def check_compression(signs):
        d = len(signs)
        kernel = [value/d for value in acb.dft(signs)]
        checked = 0
        for shift in range(1, d):
            equal(kernel[shift].imag, zero)
            for a, b in ((one, one), (one, -one), (one, arb(2))):
                term = (a*a+b*b)*(1+kernel[0].real)+2*a*b*kernel[shift].real
                weights = ((a*a+b*b)+2*a*b*(2*arb.pi()*shift*j/d).cos() for j in range(d))
                raw = sum(((1+sign)*weight
                           for sign, weight in zip(signs, weights, strict=True)), zero)/d
                equal(term, raw)
                checked += 1
        return [value.real for value in kernel], checked

    totals = 0
    for p, m in ((181, 6), (433, 9), (401, 10), (601, 10), (2161, 18)):
        symbol = control["prime_symbol"](p)
        assert len(symbol) % m == 0
        signs = [int(value) for value in symbol[::m]]
        d = len(signs)
        if d % 2 == 0:
            check_doubling(signs)
        kernel, checked = check_compression(signs)
        totals += checked
        smallest_entry = zero
        for entry in kernel[1:]:
            smallest_entry = smallest_entry.min(entry)
        gap = 1+kernel[0]+smallest_entry
        print(f"p={p} m={m} d={d} minimum nonnegative two-coset defect={gap.str(12)}")

    for base in (5, 13, 41, 101):
        symbol = control["square_symbol"](base)
        m = (base-1)//2
        signs = [int(value) for value in symbol[::m]]
        d = len(signs)
        assert d == base+1 and d % 4 == 2
        assert signs == [0]+[(-1)**(j+1) for j in range(1, d)]
        check_doubling(signs)
        kernel, checked = check_compression(signs)
        totals += checked
        equal(1+kernel[0]+kernel[d//2], arb(2)/d)

    for d in (12, 20, 36):
        signs = [0]+[1 if j % 4 == 2 else -1 for j in range(1, d)]
        check_doubling(signs)
        kernel, checked = check_compression(signs)
        totals += checked
        equal(1+kernel[0]+kernel[d//4], arb(2)/d)
    print(f"{totals} Arb compression identities, exact doubling signs, "
          "four square norm-one controls and three abstract quartic controls")

    case = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()(
        dict(p=181, T=5, eta="1/200"))
    m, d = 6, 15
    n, K, dot = (case[key] for key in ("n", "K", "dot"))
    assert m*d == n
    quotient = acb.dft(case["symbol"][::m])
    core = min(case["S"]) % d
    for t in (case["a"], case["b"]):
        state = case["neg"][t]
        means = [sum(state[i::d], zero)/m for i in range(d)]
        for shift in (1, 3, 5):
            companion = (core+shift) % d
            a, b = means[core]*arb(m).sqrt(), means[companion]*arb(m).sqrt()
            f = [means[i % d] if i % d in (core, companion) else zero for i in range(n)]
            value = dot(f, f)+dot(f, K(f))
            predicted = (a*a+b*b)*(1+quotient[0].real/d)+2*a*b*quotient[shift].real/d
            equal(value, predicted)
    print("Six genuine early and late projected-factor compressions checked against the physical kernel")


if __name__ == "__main__":
    main()
