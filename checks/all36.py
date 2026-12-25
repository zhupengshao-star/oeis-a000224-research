"""Complete integer-point sieve in a stated finite family, no restrictions on splitting q_i."""
from collections import Counter
from math import isqrt,gcd,prod
import json
from facts36 import root, verify
from frob36 import reject
from orbit36 import primes

def gen_roots(fac):
    # g^2 | K-4. d=(K-4)/g^2. Every (g,s) has s^2=4 mod d.
    work=[(1,1,0)]
    for p,e in sorted(Counter(fac).items()):
        expanded=[]
        for j in range(1+e//2):
            power=p**(e-2*j)
            residues={2%power,(-2)%power}
            if p==2:
                residues={0};a=1
                for _ in range(e-2*j):
                    residues={b for x in residues for b in [x,x+a] if (b*b-4)%(2*a)==0}
                    a*=2
            for g,d,s in work:
                for t in sorted(residues):
                    r=s+d*((t-s)*pow(d,-1,power)%power)
                    expanded.append((g*p**j,d*power,r))
        work=expanded
    return work

def rational_points(K,fac,Ymax,stats=None,full=False):
    R=isqrt(K)
    assert R*R<K and prod(fac)==K-4
    roots=gen_roots(fac)
    if stats is not None:stats['classes']+=len(roots)
    result=set()
    for g,d,s in roots:
        assert g*g*d==K-4 and 0<=s<d and (s*s-K)%d==0
        a,b=-s,d
        pp,p=0,1;qq,q=1,0
        sign=-1
        while True:
            k=(R+a+(b<0))//b
            pp,p=p,k*p+pp;qq,q=q,k*q+qq
            assert q>0
            if g*q>Ymax:break
            a=k*b-a
            b=(K-a*a)//b
            if full:
                assert (d*p+s*q)**2-K*q*q==sign*d*b
            if sign==-1 and b==1:
                x=d*p+s*q
                assert K*q*q-x*x==d
                if x>0:
                    assert gcd(q,x)==1
                    result.add((g*x,g*q))
            sign=-sign
    return sorted(result)

def examine(r,h,fac,stats,full=False):
    M=2**r;K=M*M-h
    # No assumption of bounded Q/P. Upper bound is on F itself.
    Fmax=(4*r*M*M)**r//(h**r)
    Fmin=(r*(2*K-1))**r//(2*h+1)**r+1
    roots=rational_points(K,fac,2*Fmax-1,stats,full)
    kept=[];cert=[]
    for x,y in roots:
        if x%4!=2 or y%2==0 or y<2*Fmin-1:continue
        n=x//2;F=(y+1)//2
        assert K*F*(F-1)+1==n*n and Fmin<=F<=Fmax
        stats['points']+=1
        # P > (3/4)*M^2/(h+1/2). Therefore 2P-1 > 3M^2/(2h+1)-1.
        small=next((p for p in primes if (p+1)*(2*h+1)<3*M*M and n%p==0),None)
        if small:
            stats['small']+=1
            cert.append([r,h,n,F,'small',small]);continue
        D=reject(n,F)
        if D is not None:
            stats['Frobenius']+=1
            cert.append([r,h,n,F,'unit',D]);continue
        if isqrt(n)**2==n:
            stats['square']+=1
            cert.append([r,h,n,F,'square',isqrt(n)]);continue
        kept.append((r,h,n,F))
    return kept,cert

def compare():
    for K in range(5,405):
        if isqrt(K)**2==K:continue
        d=K-4;fac=[]
        for p in range(2,K):
            while d%p==0:fac.append(p);d//=p
        actual=set(rational_points(K,fac,500,full=True))
        expected=set()
        for y in range(1,501):
            a=K*y*y+4-K;x=isqrt(a)
            if x*x==a:expected.add((x,y))
        assert expected==actual,(K,expected-actual,actual-expected)
    print('382 small non-square K compared with direct enumeration')
def main():
    assert __debug__
    data={int(k):v for k,v in json.loads((root/'factors36.json').read_text()).items()}
    verify(data)
    compare()
    stats=Counter();left=[];cert=[];N=0
    for r in range(7,32):
        for h in range(1,r+1):
            N+=1
            res,items=examine(r,h,data[4**r-h-4],stats)
            left+=res;cert+=items
        print('through',r,N,dict(stats),len(left),flush=True)
    assert N==475
    print('unresolved',[(r,h,n.bit_length(),n%24,F%24) for r,h,n,F in left][:20])
    assert not left
    dest=root/'certs36.json'
    payload=json.dumps(cert,separators=(',',':'))
    if dest.exists():assert json.loads(dest.read_text())==cert
    else:dest.write_text(payload)
if __name__=='__main__':main()
