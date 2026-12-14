"""Exact squared window bounds for T = m*pi and a Dirichlet heat spectrum."""
from fractions import Fraction as F
from math import isqrt


def heat(beta, m):
    # The closest positive square lies on either side of beta.
    j = max(1, isqrt(max(0, int(beta))))
    gap2 = min((k*k - beta)**2 for k in (j, j+1))
    return F(1, m*m) + gap2, gap2


def certified_lower2(window_lower2, m):
    return max(0, window_lower2 - F(1, m*m))


assert heat(4, 2) == (F(1, 4), 0)
assert heat(F(9, 2), 2) == (F(1, 2), F(1, 4))
for m in (1, 2, 10, 100):
    for beta in (4, F(9, 2), F(15, 4)):
        rho2, mu2 = heat(beta, m)
        assert certified_lower2(rho2, m) == mu2
assert certified_lower2(F(1, 5), 2) == 0 < heat(F(9, 2), 2)[1]
print('PASS: exact threshold, strict excess and inconclusive lower bound')
