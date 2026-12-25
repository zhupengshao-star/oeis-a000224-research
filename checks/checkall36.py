"""Independent checks of candidate coverage on half-step families and local witnesses."""
from collections import Counter
from math import gcd,isqrt
from pathlib import Path
import json
from orbit36 import seeds
from frob36 import crosscheck
from all36 import gen_roots

def check_cert(r,h,n,F,kind,arg):
    M=1<<r;K=M*M-h
    assert n%2==1 and n*n-1==K*F*(F-1)
    assert F*(2*h+1)**r>(r*(2*K-1))**r and F*h**r<=(4*r*M*M)**r
    if kind=='small':
        assert 1<arg<n and n%arg==0 and (arg+1)*(2*h+1)<3*M*M
    elif kind=='unit':
        # Independent reciprocity by peeling primes in the small positive D.
        D=arg;sign=1;z=D
        assert gcd(D,n)==1
        for p in range(2,D+1):
            while z%p==0:
                z//=p
                if p==2:
                    if n%8 in (3,5):sign*=-1
                else:
                    if p%4==n%4==3:sign*=-1
                    if n%p not in {a*a%p for a in range(1,p)}:sign*=-1
        assert sign==-1
        # Lucas coefficient recurrence by right-to-left powering.
        a,b=1,0;c,d=1,1;e=2*F
        while e:
            if e&1:a,b=(a*c+D*b*d)%n,(a*d+b*c)%n
            c,d=(c*c+D*d*d)%n,(2*c*d)%n
            e//=2
        assert gcd(n,b)==1
    else:assert kind=='square' and arg*arg==n
def half(r,h):
    M=1<<r;K=M*M-h
    u=2*M*M//h-1;v=2*M//h
    low=(r*(2*K-1))**r//(2*h+1)**r+1
    high=(4*r*M*M)**r//h**r
    seen=set()
    for x,y in set(seeds(M,h)):
        assert x*x-K*y*y==4-K
        while x<0 or y<2*high:
            if x>2 and y>=2*low-1 and x%4==2 and y%2==1:
                seen.add((x//2,(y+1)//2))
            x,y=u*x+K*v*y,v*x+u*y
    return seen
def main():
    assert __debug__
    top=Path(__file__).parent
    cert=json.loads((top/'certs36.json').read_text(encoding='ascii'))
    facts=json.loads((top/'factors36.json').read_text(encoding='ascii'))
    checks=Counter()
    for r,h,n,F,kind,arg in cert:
        check_cert(r,h,n,F,kind,arg)
        checks[kind]+=1
    assert len(set((r,h,n,F) for r,h,n,F,*_ in cert))==len(cert)
    print('independent arithmetic verification',dict(checks))
    maps=cases=points=0
    for r in range(7,32):
        for h in range(1,r+1):
            L=4**r-h-4
            roots=gen_roots(facts[str(L)])
            good=1
            # Independent count for all g^2 | L and roots s^2=4 (mod L/g^2).
            for p,e in Counter(facts[str(L)]).items():
                if p!=2:good*=e+1;continue
                good*=sum(1 if f<=1 else 2 if f<=3 else 4 if f==4 else 8
                          for f in range(e,-1,-2))
            assert len(roots)==len(set(roots))==good
            assert all(g*g*d==L and 0<=s<d and (s*s-4)%d==0 for g,d,s in roots)
            maps+=good
            if h&(h-1):continue
            wanted={(n,F) for rr,hh,n,F,*_ in cert if r==rr and h==hh}
            actual=half(r,h)
            assert wanted==actual,(r,h,len(wanted),len(actual))
            points+=len(actual);cases+=1
    print('root classes',maps,'independent unit orbit comparisons',cases,'points',points)
    crosscheck()
if __name__=='__main__':main()
