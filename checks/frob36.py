"""Negative certificates for the squarefree count at a positive odd input."""
def jacobi(a,b):
    assert b%2 and b>0
    a%=b
    sign=1
    while a:
        while not a%2:
            a//=2
            if b%8 in (3,5):
                sign=-sign
        if a%4==3 and b%4==3:
            sign=-sign
        a,b=b%a,a
    return sign if b==1 else 0
def coeff(n,F,D):
    a,b=1,0
    for bit in bin(2*F)[2:]:
        a,b=(a*a+D*b*b)%n,(2*a*b)%n
        if bit=='1':a,b=(a+D*b)%n,(a+b)%n
    return b
def reject(n,F):
    for D in range(2,101):
        if jacobi(D,n)!=-1:continue
        b=coeff(n,F,D)
        try:
            iv=pow(b,-1,n)
        except ValueError:continue
        assert b*iv%n==1
        return D
    return None
def crosscheck():
    from math import isqrt,prod
    count=0
    for n in range(3,1400,2):
        m=n;part=[]
        for p in range(3,isqrt(n)+1,2):
            while not m%p:m//=p;part.append(p)
        if m!=1:part.append(m)
        if len(set(part))!=len(part):continue
        F=prod((p+1)//2 for p in part)
        assert reject(n,F)==None
        for D in range(2,44):
            j=prod(0 if D%p==0 else (1 if pow(D,(p-1)//2,p)==1 else -1) for p in part)
            assert j==jacobi(D,n)
            if j==-1:
                b=coeff(n,F,D)
                assert all(b%p==0 for p in part if pow(D,(p-1)//2,p)==p-1)
            count+=1
    print('Jacobi and squarefree count checks',count)
if __name__=='__main__':
    assert __debug__
    crosscheck()
