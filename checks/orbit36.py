"""Integer orbit reduction. Checks a finite region with arbitrary q splitting."""
from math import isqrt

def trial():
    for d in range(3,10001,2):
        if all(d%p for p in range(3,isqrt(d)+1,2)):yield d
primes=list(trial())

def seeds(M,h):
    # d=1 and d=h. Duplicates when h=1 are harmless.
    K=M*M-h;D=K-4
    for d in sorted({1,h}):
        # The half-step reduction gives y*y < d*M.
        bound=isqrt(d*M)
        for y in range(1,bound+1):
            v=K*y*y-d*D
            if v<0:continue
            x=isqrt(v)
            if x*x!=v:continue
            for xx in {x,-x}:
                if d==1:yield xx,y
                else:
                    a,b=M*xx+K*y,xx+M*y
                    if a%h==b%h==0:yield a//h,b//h
