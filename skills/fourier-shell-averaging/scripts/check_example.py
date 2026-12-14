"""Finite Fourier shell: integer tests of two multiplication blocks."""
from itertools import product
from math import isqrt


def shell(center, twice_halfwidth):
    bound = isqrt((2 * center + twice_halfwidth) // 2)
    return {(i, j) for i, j in product(range(-bound, bound + 1), repeat=2)
            if abs(2 * (i*i + j*j - center)) <= twice_halfwidth}


def images(k, p):
    return {(k[0] + s*p[0], k[1] + s*p[1]) for s in (-1, 1)}


J = shell(5, 1)
assert len(J) == 8
assert min((i-k)**2 + (j-l)**2 for i, j in J for k, l in J
           if (i, j) != (k, l)) == 2
assert all(not (images(k, (1, 0)) & J) for k in J)
assert images((2, 1), (1, 0)) - J == {(3, 1), (1, 1)}
assert images((1, 2), (1, -1)) & J == {(2, 1)}
print('PASS: 8 modes; minimum squared separation 2; diagonal shift survives')
