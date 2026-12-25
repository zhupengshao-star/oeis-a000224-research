"""Create or verify a short interval certificate for the three multipliers."""
from pathlib import Path
from math import isqrt
import json, sys

def neighbors(a, b, cap):
    # Bracket a/b by consecutive fractions of order cap.
    u, v, w, z = 0, 1, 1, 0
    while b:
        k, rem = divmod(a, b)
        if v + k*z > cap:
            j = (cap-v)//z
            return sorted([(u+j*w, v+j*z), (w,z)], key=lambda x: x[0]*cap**2//x[1])
        u, v, w, z = w, z, u+k*w, v+k*z
        a, b = b, rem
    raise AssertionError("target itself has small denominator")

def build(K, d, cap):
    H = 256*cap**2
    A = (isqrt(K * H**2)-2*H)//d
    return [hex(num) for pair in neighbors(A,H,cap) for num in pair]

def main():
    assert __debug__
    r, P = 3134, 1634923
    R, M, d = 4**r, 2**r, 3**3948
    path=Path(__file__).with_name('farey.json')
    make=sys.argv[1:]==['--make']
    table={} if make else json.loads(path.read_text(encoding='ascii'))
    # Require 2*r*R-r-P < 2*(P+r)*h and (P+1)*h < 2*r*R.
    possible=lambda h: 2*r*R-r-P < 2*(P+r)*h and (P+1)*h < 2*r*R
    assert (R-4-1512*d)*(P+1) >= 2*r*R
    assert 2*(P+r)*(R-4-1516*d) <= 2*r*R-r-P
    for t in [1513,1514,1515]:
        K=4+t*d
        h=R-K
        assert possible(h) and 100 <= h and 100*h <= R
        low=2*((r*(2*K-1))**r//(2*h+1)**r)+1
        cap=2*((9*r*R)**r//(8*h)**r)-1
        if make:table[str(t)]=build(K,d,cap)
        u,v,w,z=(int(word,16) for word in table[str(t)])
        assert 0<v<=cap and 0<z<=cap and u>=0 and w>=0
        assert w*v-u*z==1 and v+z>cap
        # u/v + M/(d*low^2) < (sqrt(K)-2)/d < w/z.
        assert ((d*u+2*v)*low**2 + M*v)**2 < K*(v*low**2)**2
        assert K*z*z < (d*w+2*z)**2
        print(t,'no rational in required interval',flush=True)
    if make:path.write_text(json.dumps(table,indent=2)+'\n',encoding='ascii')
if __name__=='__main__':
    main()
