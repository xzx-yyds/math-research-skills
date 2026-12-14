"""Exact modal checks for a two-mode input to the heat semigroup."""
from fractions import Fraction as F


def matches(x, y, gamma):
    return all(x.get(j, 0) == y.get(j, 0) for j in x.keys() | y.keys()
               if j*j < gamma)


x = {1: 2, 2: 1}
q = F(1, 4)  # exp(-T)
late = {j: v * q**(j*j) for j, v in x.items()}
assert late == {1: F(1, 2), 2: F(1, 256)}
assert matches(late, {1: late[1]}, 4)
assert abs(late[1]) < 1 and not abs(late[1]) < q
assert late[2] / q**4 == 1
assert matches(x, {}, 1) and not matches(x, {}, 4)
assert matches(x, {1: 2}, 4) and not matches(x, {1: 2}, 5)
print('PASS: late representative outside image; rates 1, 4 and 5 distinguished')
