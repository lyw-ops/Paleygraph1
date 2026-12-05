"""Outward enclosure for the clipped, signed, instantaneous p=37 control."""
from flint import arb, ctx


def main():
    ctx.prec = 192
    p, n, T, a = 37, 18, 3, 3
    assert all(pow(2, (p - 1) // d, p) != 1 for d in (2, 3))
    residues = {i * i % p for i in range(1, p)}
    differences = [(1 - pow(2, 2 * h, p)) % p for h in range(n)]
    sign = [0 if d == 0 else 1 if d in residues else -1 for d in differences]
    k = [sum(s * (arb(2 * h * i) / n).cos_pi()
             for h, s in enumerate(sign)) / n for i in range(n)]
    cap_sq = arb(T) / n
    x = [arb(0) for _ in range(n)]
    distinct_total = clip_total = arb(0)
    for t in range(a):
        mass = (4 + x[0] ** 2).sqrt()
        v = [arb(0)] + [abs(z) for z in x[1:]]
        mean = sum(v) / n
        w = [z - mean for z in v]
        y = [sum(k[(i-j) % n] * v[j] for j in range(n)) for i in range(n)]
        distinct = arb(0)
        for i in range(n):
            # Coefficient of u^4 in the product of (1 + u*k(i-j)*w(j)).
            coeff = [arb(1)] + [arb(0) for _ in range(4)]
            for j in range(n):
                term = k[(i-j) % n] * w[j]
                for degree in range(4, 0, -1):
                    coeff[degree] += term * coeff[degree-1]
            distinct += 24 * n * coeff[4]
        loss = n * sum(z ** 2 * (z ** 2 - cap_sq).max(arb(0)) for z in y)
        print(f"t={t} ordered_distinct={distinct.str(15)} loss={loss.str(15)}")
        distinct_total += distinct
        clip_total += loss
        x = [(x[i] + y[i] + mass*k[i]) / 2 for i in range(n)]
    avg_loss = clip_total / (a + 1)
    normalized = (distinct_total - clip_total) / ((a + 1) * arb(T).sqrt())
    assert arb(5137)/100000 < avg_loss < arb(5139)/100000
    assert arb(3325)/100000 < normalized < arb(3326)/100000
    print(f"average loss={avg_loss.str(15)}  D/sqrt(T)={normalized.str(15)}")


if __name__ == "__main__":
    main()
