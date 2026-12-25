"""One bounded rational approximation per sign, using only Python integers."""
from fractions import Fraction
from math import isqrt

def recover(r, K, d, s):
    R = 4**r
    h = R-K
    assert r >= 7 and 100 <= h and 100*h <= R
    assert d > 0 and (K-4) % d == 0 and (K-s*s) % d == 0
    assert d*10**r > 8*23**r
    lo = (r*(2*K-1))**r // (2*h+1)**r + 1
    hi = (9*r*R)**r // (8*h)**r
    Y = 2*hi-1
    assert Y * 20**r < 2*23**r * (2*lo-1)
    H = 8*Y*Y
    N = (isqrt(K*H*H) - s*H) // d
    best = Fraction(N, H).limit_denominator(Y)
    b = best.denominator
    a = d * best.numerator + s*b
    W = K*b*b - a*a
    if a <= 0 or W <= 0 or (K-4) % W:
        return 'norm', None
    g = isqrt((K-4)//W)
    if g*g*W != K-4:
        return 'scale', None
    x, y = g*a, g*b
    if not 2*lo-1 <= y <= Y:
        return 'height', None
    if x % 4 != 2 or y % 2 != 1:
        return 'parity', None
    n, F = x//2, (y+1)//2
    assert n*n-1 == K*F*(F-1) and (x-s*y)%d == 0
    return 'candidate', (n,F)

def example():
    assert __debug__
    r, P = 3134, 1634923
    flags = bytearray([1]) * (2*P+1)
    flags[0:2] = b'\0\0'
    for i in range(2,isqrt(2*P)+1):
        if flags[i]:
            flags[i*i::i] = bytes(len(flags[i*i::i]))
    count = sum(flags[i]*flags[(i+1)//2] for i in range(P, 2*P+1, 2))
    assert count == 5228
    R = 4**r
    d = 3**3948
    hmin = (2*r*R-r-P)//(2*(P+r))+1
    hmax = (2*r*R-1)//(P+1)
    assert 100 <= hmin <= hmax and 100*hmax <= R
    first, last = (R-4-hmax+d-1)//d, (R-4-hmin)//d
    assert (first,last) == (1513,1515)
    print('r',r,'available prime pairs',count,'multipliers',first,last,flush=True)
    for t in range(first,last+1):
        reason, item = recover(r, 4+t*d, d, 2)
        print(t,reason,flush=True)
        assert item is None
    print('no candidate in this restricted family')
if __name__ == '__main__':
    example()
