"""Exact algebra and finite inequalities in the two-radius note.

Python 3.10+, standard library only. The analytic steps are in paper.pdf.
"""
from fractions import Fraction as F
from math import factorial


def check(condition):
    if not condition:
        raise ArithmeticError("Check failed")


def identities():
    # Use x as the variable and lambda = m/x. With x^2 clearing
    # denominators, the identities have degree at most 8 in x and
    # at most 2 in m. A 9 by 3 rational grid proves polynomial equality.
    for m in map(F, [2, 3, 4]):
        for i in range(1, 10):
            x = F(i, 10)
            lam = m/x
            s = 1-x
            w = m*m-lam*lam
            B = lam-m+s*s/2
            DB = -w/(2*lam)+s*s*x*(1+x)/2
            L = (lam+m)/2-F(3, 4)+x/2+5*x*x/4
            R = (1+x)*(3-5*x)/8
            check(2*DB+B**2+2*(m-1)*B+w == -2*s*s*R)
            check(L == m-1+B/2+x*(1+x))
            check(2*L == (1+x)*(lam+(5*x-3)/2))
            check(2*R == (1+x)*(3-5*x)/4)
    print("Equations (5)-(8)   algebraic identities checked")


def constants():
    # Minimum of 2q^2-q and maximum of (1+3q)(9-5q).
    q = F(1, 4)
    check(2*q*q-q == -F(1, 8))
    q = F(11, 15)
    check((1+3*q)*(9-5*q) == F(256, 15))

    # The last two rows represent m = 3, 7/2 and m >= 4.
    # For the monotone bounds, use the least m in each range.
    rows = [
        (F(2),   F(7, 8),  F(3, 7), F(7, 10),  F(1849, 4480)),
        (F(5,2), F(3, 4),  F(3, 8), F(10, 13), F(2809, 8320)),
        (F(3),   F(1, 2),  F(1, 4), F(1),      F(1, 4)),
        (F(4),   F(3, 10), F(1, 6), F(1),      F(4, 25)),
    ]
    for m, C, delta, k, limit in rows:
        check(C > 1/(2*(m+1)))
        check((C*(m-F(29, 32)))**2 > F(4, 15))
        if m > 2:
            check(C*(m-F(3, 2)) >= F(3, 4))
        if m < 3:
            check(k == m/(m+2*delta))
            c = m+1
            T = c*c*delta*(2*m+delta)/((1-delta)*(2*m+1+delta))
            value = (delta**2+T)*((2*m+delta)**2+T)
            bound = 143 if m == 2 else 223
            check(T == (F(837, 152) if m == 2 else F(2107, 340)))
            check(value < bound < (m+F(3, 2))**4)
        else:
            r = delta/(1-delta)
            if m == 3:
                check(r*r+4*r == F(13, 9) < F(10, 9)**4)
            else:
                check(r*r+4*r == F(21, 25) < 1)
        check((k+C-F(1, 2))**2/(4*k) == limit <= delta)
    # Dimension four. Bound e by its series with a geometric tail.
    check(F(7, 8)*(F(1, 2)+F(5, 14)) == F(3, 4))
    check(F(7, 8)*(1+F(20, 28)) == F(3, 2))
    e_hi = sum(F(1, factorial(i)) for i in range(7))+F(8, 7*factorial(7))
    check(e_hi < F(272, 100))
    check(F(244, 100)**2 < 6)
    check(F(272, 100)**2 < F(244, 100)*F(314, 100))
    print("Sections 3-5        transfer, boundary and geometry bounds checked")


def low_dimensions():
    # The cubic on [0, 81/64] is decreasing and positive at the endpoint.
    t = F(81, 64)
    check(-1+t/2 < 0 and 1-t+t*t/4-t**3/36 > 0)
    # Bounds on the differentiated amplitudes in (12).
    check(2**3 < (F(18, 10))**4)
    check((F(33, 10)+F(1, 3))**2 < F(27, 2))
    check((1+F(1, 9))*F(10, 9) == F(100, 81))
    check((F(11, 10)+F(1, 9))/3 == F(109, 270))
    check(F(13, 12)-F(1, 2)-F(109, 270)-F(1, 162)-F(10, 81) == F(1, 20))
    check(F(272, 100)**3 < 25 and 3**2-1 > 4)
    print("Section 6           low-dimensional inequalities checked")


def first_zeros():
    check(F(101, 40)**2 * F(113, 2) / F(25, 2)**2 < F(157, 100)**2)
    sums = []
    for n in range(2, 20):
        a = F(n, 2)
        T = a+F(5, 2)
        term = partial = F(1)
        for k in range(1, 16):
            term *= -T*T/(4*k*(a+k))
            partial += term
        check(T*T < 4*16*(a+16))
        sums.append(partial)
    check(len(sums) == 18 and min(sums) > F(1, 100))
    print("Section 8           all 18 rational lower sums exceed 1/100")


if __name__ == "__main__":
    identities()
    constants()
    low_dimensions()
    first_zeros()
