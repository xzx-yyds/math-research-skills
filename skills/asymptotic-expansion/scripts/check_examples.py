#!/usr/bin/env python3
"""Finite checks only. Use rational arithmetic AFTER sampling the exponentials."""

from fractions import Fraction as Q
from math import exp


def check(ok, label):
    if not ok:
        raise AssertionError(label)


def tail(distance, h):
    check(distance >= 0 and h > 0, 'invalid layer coordinate')
    # The conversion preserves a rounded sample, not the exact exponential.
    return Q(exp(-float(distance / h)))


def jet(x, h, constant, slope, *modes):
    """Value and first two x derivatives of c + m*x + sum a*E, E' = sign*E/h."""
    u, du, ddu = constant + slope * x, slope, 0
    for a, E, sign in modes:
        u += a * E
        du += a * E * sign / h
        ddu += a * E / h**2
    return u, du, ddu


def residual(j, eps, b, c, rhs):
    u, du, ddu = j
    return -eps * ddu + b * du + c * u - rhs


def points(length, h):
    grid = {length * k / 8 for k in range(9)}
    for distance in (h / 4, h, 3 * h):
        if distance < length:
            grid.update((distance, length - distance))
    return sorted(grid)


def reaction(h):
    t = tail(1, h)
    errors = []
    for x in points(Q(1), h):
        p, q = tail(x, h), tail(1 - x, h)
        a = -1 / (1 + t)
        u = jet(x, h, 1, 0, (a, p, -1), (a, q, 1))
        A = jet(x, h, 1, 0, (-1, p, -1), (-1, q, 1))
        for j in (u, A):
            check(residual(j, h**2, 0, 1, 1) == 0, 'reaction residual')
        if x in (0, 1):
            check((u[0], A[0]) == (0, -t), 'reaction endpoints')
        errors.append(u[0] - A[0])
        check(errors[-1] == t * (p + q) / (1 + t), 'reaction remainder')
    check(max(map(abs, errors)) == t, 'reaction maximum')


def convection(h):
    t = tail(1, h)
    errors = []
    for x in points(Q(1), h):
        q = tail(1 - x, h)
        u = jet(x, h, t / (1 - t), 1, (-1 / (1 - t), q, 1))
        A = jet(x, h, 0, 1, (-1, q, 1))
        for j in (u, A):
            check(residual(j, h, 1, 0, 1) == 0, 'convection residual')
        if x in (0, 1):
            check((u[0], A[0]) == (0, -t if x == 0 else 0), 'convection endpoints')
        errors.append(u[0] - A[0])
        check(errors[-1] == t * (1 - q) / (1 - t), 'convection remainder')
    check(max(map(abs, errors)) == t, 'convection maximum')
    # Wrong endpoint: x - exp(-x/h) at an interior point with nonzero mode.
    x = h / 2
    p = tail(x, h)
    wrong = jet(x, h, 0, 1, (-1, p, -1))
    check(residual(wrong, h, 1, 0, 1) == 2 * p / h > 0, 'wrong layer not detected')


def transmission(h):
    d = Q(1, 2)
    t = tail(d, h)
    a = 1 / (2 * (1 - t))
    errors = []
    for r in points(d, h):  # distance to the interface on either side
        E = tail(r, h)
        L = jet(d - r, h, -a * t, 0, (a, E, 1))
        R = jet(d + r, h, 1 + a * t, 0, (-a, E, -1))
        AL = jet(d - r, h, 0, 0, (d, E, 1))
        AR = jet(d + r, h, 1, 0, (-d, E, -1))
        for left, right in ((L, R), (AL, AR)):
            check(residual(left, h, 1, 0, 0) == 0, 'left residual')
            check(residual(right, h, -1, 0, 0) == 0, 'right residual')
            if r == 0:
                check(left[0] == right[0] == d, 'interface value')
                check(left[1] == right[1] > 0, 'x derivative jump')
                # Incorrectly equating the two stretched derivatives must fail.
                check(-h * left[1] != h * right[1], 'orientation error not detected')
        if r == 0:
            check(L[1] == a / h and AL[1] == d / h, 'interface slopes')
        if r == d:
            check((L[0], R[0]) == (0, 1), 'exact outer values')
            check((AL[0], AR[0]) == (t / 2, 1 - t / 2), 'approximate outer values')
        err = a * t * (1 - E)
        check((L[0] - AL[0], R[0] - AR[0]) == (-err, err), 'interface remainder')
        errors.append(abs(err))
    check(max(errors) == t / 2, 'interface maximum')


def main():
    denominators = (1, 2, 4, 10, 25, 100, 10**3, 10**6)
    for n in denominators:
        h = Q(1, n)
        eps = h**2
        reaction(h)
        convection(eps)
        transmission(eps)
    print(f'PASS: 3 examples x {len(denominators)} epsilon values (1 to 1e-12); '
          'wrong layer and wrong interface orientation detected.')
    print('Rounded exponential samples can underflow to zero; not a uniform proof.')


if __name__ == '__main__':
    main()
