#!/usr/bin/env python3
"""Check reduced constant-advection algebra only, NOT the PDE theorem.
Standard library only; no network, installs, external files, or persistent writes.
"""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext


def forward(am, ap, ell, r):
    if not am > 0 or not ap < 0:
        raise ValueError('requires a_minus > 0 > a_plus')
    return (am * ell - ap * r) / (am - ap)


def inverse(am, ap, ell, g, B, E):
    # E = exp((1-x0)/a_plus), strictly positive.
    if not am > 0 or not ap < 0 or not E > 0:
        raise ValueError('invalid coefficients or exponential factor')
    if not g > ell:
        raise ValueError('target must exceed left outer trace')
    return ((am * ell - (am - ap) * g) / ap - B) / E + B


def main():
    checked = 0
    for am in map(F, [1, 4, 7]):
        for ap in map(F, [-1, -3, -50]):
            for E in [F(1, 3), F(2, 3), F(1)]:
                ell, B, g = F(1, 5), F(4), F(3)
                h = inverse(am, ap, ell, g, B, E)
                r = (h - B) * E + B
                assert forward(am, ap, ell, r) == g
                assert ap * (g - r) - am * (g - ell) == 0
                assert r - g == am / (-ap) * (g - ell) > 0
                # Independent linear coefficient form of p0(h).
                slope = -ap * E / (am - ap)
                intercept = (am * ell - ap * B * (1 - E)) / (am - ap)
                assert h == (g - intercept) / slope
                checked += 1
    for bad in [(F(-1), F(-2), F(1), F(2), F(4), F(1)),
                (F(1), F(2), F(1), F(2), F(4), F(1)),
                (F(1), F(-2), F(1), F(1), F(4), F(1)),
                (F(1), F(-2), F(1), F(2), F(4), F(0))]:
        try:
            inverse(*bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid input accepted')
    with localcontext() as ctx:
        ctx.prec = 60
        am, ap, B, l, g = D(1), D(-50), D(4), D('0.5'), D(3)
        ell, E = l * D(-1).exp(), (D(-1) / D(50)).exp()
        h = inverse(am, ap, ell, g, B, E)
        recovered = forward(am, ap, ell, (h - B) * E + B)
        error = abs(recovered - g)
        assert error < D('1e-50')
        assert abs(h - (((D(51) * g - ell) / D(50) - D(4))
                        * (D(1) / D(50)).exp() + D(4))) < D('1e-50')
        print('decimal_roundtrip_error=', error)
    print(f'PASS: {checked} exact rational cases; 4 invalid-input guards; decimal exponential case')
    print('NOT CHECKED: PDE existence, asymptotic remainder, stability, inverse-family uniformity')


if __name__ == '__main__':
    main()
