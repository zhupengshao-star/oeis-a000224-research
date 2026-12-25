"""Small exact checks for the witness note, independent of the finite window."""
from math import gcd, lcm, prod, isqrt
from frob36 import jacobi, coeff

def odd_support(n):
    out=[]
    for p in range(3,isqrt(n)+1,2):
        parity=0
        while n%p==0:
            n//=p
            parity^=1
        if parity:
            out.append(p)
    if n>1:out.append(n)
    return out

def main():
    assert __debug__
    pairs=0
    for n in range(3,302,2):
        L=lcm(*[(p+1)//2 for p in odd_support(n)])
        for f in range(1,83):
            got=any(jacobi(d,n)==-1 and gcd(n,coeff(n,f,d))==1 for d in range(n))
            assert got == (f%L!=0), (n,f,L)
            pairs+=1
    print('all residue test pairs',pairs)
    n=19*59
    F=120
    assert n*n-1==88*F*(F-1) and F%lcm(10,30)==0
    assert len({i*i%n for i in range(n)})==prod([10,30])==300
    assert all(jacobi(d,n)!=-1 or gcd(n,coeff(n,F,d))>1 for d in range(n))
    print('relaxed point',n,F,88,300,'outside K < 4^r')
if __name__=='__main__':main()
