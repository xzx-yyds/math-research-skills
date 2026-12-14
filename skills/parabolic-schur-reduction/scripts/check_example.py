"""Schur reduction at zero temporal frequency, checked against all rows."""
from fractions import Fraction as F


def apply(v):
    a, x, b = v
    return -3*a - x, -3*a - 10*b, 5*b - x


g = (3, 2, 5)
first, third = F(1, -3), F(1, 5)
feedback = 3*first + 10*third
assert -feedback == -1 and -feedback != 0
rhs = g[1] + 3*first*g[0] + 10*third*g[2]
x = rhs / (-feedback)


def rebuild(x):
    return first*(x + g[0]), x, third*(x + g[2])


assert rebuild(x) == (2, -9, F(-4, 5))
assert apply(rebuild(x)) == g
assert apply(rebuild(g[1] / (-feedback))) != g
assert apply((0, x, 0)) != g
print('PASS: reduced coefficient -1; all rows match; two omissions detected')
