"""Verify supplied integer factorizations, including the smaller primes used in the checks."""
from pathlib import Path
def verify(data):
    # Lucas primality certificates with full multiplicity.
    from math import isqrt,gcd,prod
    done=set()
    for n,fs in sorted(data.items()):
        assert all(x>=2 for x in fs) and prod(fs)==n
        for p in fs:
            if p in done:continue
            if p<=10000:assert all(p%i for i in range(2,isqrt(p)+1))
            else:
                assert set(data[p-1])<=done
                assert any(pow(a,p-1,p)==1 and all(gcd(pow(a,(p-1)//q,p)-1,p)==1
                         for q in set(data[p-1])) for a in range(2,500))
            done.add(p)
    print('certified products',len(data),'different primes',len(done))
root=Path(__file__).resolve().parent
