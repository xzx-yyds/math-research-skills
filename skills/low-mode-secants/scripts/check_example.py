"""Exact spectral ratios, not a simulation of the nonlinear PDE."""
from fractions import Fraction as F


def ratios(w, n):
    total = sum(v*v for v in w.values())
    low = sum(v*v for j, v in w.items() if j <= n)
    energy = sum(j*j*v*v for j, v in w.items())
    return F(low, total), F(energy, total)


lam = (1+1)**2
assert lam - 2 == 2 and 1 - F(3, lam) == F(1, 4)
low, quotient = ratios({1: 1, 2: 1}, 1)
assert quotient == F(5, 2)
assert low == F(1, 2) and 1 - quotient / lam == F(3, 8)
for n in (1, 2, 8, 64, 512):
    j = n + 1
    assert ratios({j: F(1, 2**j)}, n) == (0, j*j)
print('PASS: history decay 2; low fraction 1/2; five short chords missed')
