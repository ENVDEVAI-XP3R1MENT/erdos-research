"""Check each input file with freshly generated primes, direct marking and CRT."""
import math,sys
from pathlib import Path
def primes(k):
 p=[]
 for n in range(2,200000):
  if all(n%s for s in range(2,math.isqrt(n)+1)):
   p.append(n)
   if len(p)==k:return p
def verify(k,d,res,slow=True):
 ps=primes(k)
 assert len(res)==k and d>0 and d%2==0 and len(ps)==k
 flags=bytearray(d+1); t=0; m=1
 for p,r in zip(ps,res):
  assert 0<r<p and d%p!=r
  for u in range(r,d,p):flags[u]=1
  t+=m*((-r-t)*pow(m,-1,p)%p);m*=p
 assert flags==b'\0'+b'\1'*(d-1)+b'\0' and 1<=t<t+d<m
 assert all((t+r)%p==0 for p,r in zip(ps,res))
 assert math.gcd(t,m)==math.gcd(t+d,m)==1
 if slow:assert all(math.gcd(t+i,m)>1 for i in range(1,d))
 return t
def read(f):
 z=Path(f).read_text().splitlines()
 k,d=map(int,z[0].split()[:2])
 P,R=zip(*(map(int,l.split()) for l in z[1:]))
 assert list(P)==primes(k)
 return k,d,list(R)
if __name__=='__main__':
 if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(200000)
 for f in sys.argv[1:]:
  k,d,res=read(f)
  t=verify(k,d,res,k<=500)
  print('checked',k,d,len(str(t)),f)
