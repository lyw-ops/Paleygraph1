"""Outward check of a non-Paley centered reflection with negative mass drift."""

from flint import arb, arb_mat, ctx


ctx.prec = 192

BULK_NUMERATORS = (
    -16262, -5896, 28021, 33707, 64482, 30537, -4861,
    -6751, 20533, -220756, -7518, 21646, 15727,
)
RAW_COLUMNS = (
    (849, 6725, -3769, -2831, -1693, 2071, 1379, 3291, -1189, 782, -792,
     -1394, 369, -1893, -1907),
    (2144, 157, 863, 1598, 945, 2089, -1481, 1120, 5390, -4399, -1157,
     -2908, -1290, 1529, -4601),
    (160, 3787, -2385, 6358, 2665, -1906, -3324, -2287, -1764, 1810,
     -187, -36, -2306, 253, -838),
    (214, -793, 2339, 2036, 926, -566, -1972, 2389, 1182, 1014, -130,
     -1920, 2756, -8054, 580),
)


def diagonal(entries):
    size = len(entries)
    return arb_mat(size, size, [value if i == j else 0
                                for i, value in enumerate(entries)
                                for j in range(size)])


def main():
    n = 15
    identity = diagonal([1] * n)
    ones = arb_mat(n, 1, [1] * n)
    center = identity - (ones * ones.transpose()) / n
    j = ones / arb(n).sqrt()

    root_factor = arb(9413) / 10000
    u_root = root_factor + 1 / root_factor
    w_root = root_factor - 1 / root_factor
    bulk = [arb(value) / 100000 for value in BULK_NUMERATORS]
    bulk.append(-w_root - sum(bulk))
    assert all(abs(value) > arb(48) / 1000 for value in bulk)
    w = arb_mat(n, 1, [w_root, *bulk])
    u = arb_mat(n, 1, [u_root, *map(abs, bulk)])
    h = center * u
    delta = ((w.transpose() * w)[0, 0] / (h.transpose() * h)[0, 0]).sqrt()
    assert arb(9699) / 10000 < delta < arb(9701) / 10000

    positive = h + w / delta
    negative = h - w / delta
    complement = center - (negative * negative.transpose()) / (
        negative.transpose() * negative
    )[0, 0]
    projected = [complement * arb_mat(n, 1, raw) for raw in RAW_COLUMNS]
    columns = [positive, *projected]
    basis = arb_mat(n, len(columns), [column[i, 0]
                                      for i in range(n) for column in columns])
    transpose = basis.transpose()
    gram = transpose * basis
    assert gram.det() > 0
    k = 2 * basis * gram.inv() * transpose - center

    signs = [1 if value > 0 else -1 for value in bulk]
    derivative = diagonal([w_root / u_root, *signs])
    response = (identity - delta * k * derivative).solve(w / delta)
    mass_slope = (j.transpose() * derivative * response)[0, 0] / 2
    assert -arb(91) / 10000 < mass_slope < -arb(88) / 10000

    print(f"delta = {delta.str(13)}")
    print(f"g = {((j.transpose() * u)[0, 0] / 2).str(13)}")
    print(f"dg/delta = {mass_slope.str(13)}")


if __name__ == "__main__":
    main()
