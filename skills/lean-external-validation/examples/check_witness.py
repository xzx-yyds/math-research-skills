"""Exact affine witness checks only; no Lean compilation or uniqueness test."""

from fractions import Fraction as Q


def residuals(left, right):
    """For u = m*x + c, return boundary, trace and right-minus-left jump errors."""
    ml, cl = left
    mr, cr = right
    x = Q(1, 2)
    return cl, mr + cr, (ml * x + cl) - (mr * x + cr), mr - ml - 1


def main():
    if not __debug__:
        raise SystemExit("Run without optimization so assertions are active.")
    h = Q(1, 2)
    left, right = (-h, 0), (h, -h)
    assert residuals(left, right) == (0, 0, 0, 0)
    assert left[0] * h + left[1] == right[0] * h + right[1] == Q(-1, 4)
    # Negation preserves both endpoint conditions and the common trace, not J = +1.
    wrong_left, wrong_right = (h, 0), (-h, h)
    assert residuals(wrong_left, wrong_right) == (0, 0, 0, -2)
    assert wrong_left[0] * h + wrong_left[1] == Q(1, 4)
    print("positive: trace=-1/4, jump residual=0")
    print("negative: trace=1/4, jump residual=-2")


if __name__ == "__main__":
    main()
