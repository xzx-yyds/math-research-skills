"""Exact polynomial checks for fixed test data, not a general PDE solver or proof."""

from fractions import Fraction as Q
from typing import NamedTuple


class Side(NamedTuple):
    length: Q
    nu: Q
    weight: Q
    source: Q
    outer: Q


class Polynomial(NamedTuple):
    # Coefficients in z = x - s, with the same orientation on both sides.
    p: Q
    d: Q
    c: Q

    def value(self, z):
        return self.p + z * (self.d + z * self.c)


def flux(left, right, pair):
    u, v = pair
    return right.weight * v.d - left.weight * u.d


def solve(left, right, jump):
    for side in (left, right):
        if min(side.length, side.nu, side.weight) <= 0:
            raise ValueError('length, diffusion and weight must be positive')
    h, k = left.length, right.length
    c_l = -left.source / (2 * left.nu)
    c_r = -right.source / (2 * right.nu)
    d_l0 = -left.outer / h + c_l * h
    d_r0 = right.outer / k - c_r * k
    den = left.weight / h + right.weight / k
    assert den > 0
    p = (right.weight * d_r0 - left.weight * d_l0 - jump) / den
    u = Polynomial(p, d_l0 + p / h, c_l)
    v = Polynomial(p, d_r0 - p / k, c_r)
    assert u.value(-h) == left.outer and v.value(k) == right.outer
    assert u.value(0) == v.value(0) == p
    assert -2 * left.nu * u.c == left.source
    assert -2 * right.nu * v.c == right.source
    assert flux(left, right, (u, v)) == jump
    return u, v


def main():
    if not __debug__:
        raise RuntimeError('Run without optimization so assertions are active')
    mid = Side(Q(1, 2), Q(1), Q(1), Q(0), Q(0))
    target = Q(1)
    exact = solve(mid, mid, target)
    assert exact == ((Q(-1, 4), Q(-1, 2), 0), (Q(-1, 4), Q(1, 2), 0))
    lower = solve(mid, mid, Q(2))
    upper = solve(mid, mid, Q(0))
    assert flux(mid, mid, upper) <= target <= flux(mid, mid, lower)
    for i, outer_z in enumerate((-mid.length, mid.length)):
        # Affine differences: checking the two endpoints covers the whole side.
        assert lower[i].c == exact[i].c == upper[i].c == 0
        for z in (Q(0), outer_z):
            assert lower[i].value(z) <= exact[i].value(z) <= upper[i].value(z)
    print(f'midpoint: p={exact[0].p}, F={flux(mid, mid, exact)}, squeeze=ok')

    left = Side(Q(1), Q(2), Q(3), Q(-4), Q(1))
    right = Side(Q(2), Q(5), Q(4), Q(10), Q(2))
    pair = solve(left, right, Q(-8))
    assert pair == ((4, 4, 1), (4, 1, -1))  # Independent manufactured polynomials.
    wrong = right.nu * pair[1].d - left.nu * pair[0].d
    assert wrong == -3 and wrong != flux(left, right, pair)
    print(f'asymmetric: p={pair[0].p}, F={flux(left, right, pair)}, wrong_weights={wrong}')

    reversed_pair = solve(mid, mid, -target)
    actual = flux(mid, mid, reversed_pair)
    assert reversed_pair[0].p == Q(1, 4) and actual - target == -2
    assert actual <= flux(mid, mid, upper) and reversed_pair[0].p > upper[0].p
    print(f'reversed: p={reversed_pair[0].p}, F={actual}, residual={actual - target}')


if __name__ == '__main__':
    main()
