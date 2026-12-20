from pathlib import Path
from math import gcd,isqrt
from functools import lru_cache
import json
BASE=Path(__file__).resolve().parent
W={int(N):p for N,p in json.load(open(BASE/'witness_final.json')).items()}
CERT=json.load(open(BASE/'prime_certs.json'))
LIMIT=10**6
def require(x):
 if not x:raise ArithmeticError('verification failed')
bits=bytearray(b'\1')*(LIMIT+1);bits[:2]=b'\0\0'
for p in range(2,isqrt(LIMIT)+1):
 if bits[p]:bits[p*p::p]=b'\0'*((LIMIT-p*p)//p+1)
PRIMES=[p for p in range(2,LIMIT+1) if bits[p]]
def mul(A,B,P,Q,N):
 a,b=A;c,d=B
 return ((a*c-b*d*Q)%N,(a*d+b*c+P*b*d)%N)
def U(k,P,Q,N):
 a,b=(1,0),(0,1)
 while k:
  if k&1:a=mul(a,b,P,Q,N)
  b=mul(b,b,P,Q,N);k//=2
 return a[1]
@lru_cache(None)
def prime(N):
 require(N>=2)
 if N<=LIMIT**2:
  for p in PRIMES:
   if p*p>N:break
   require(N%p!=0)
  return True
 typ,*data=CERT[str(N)]
 F=1;seen=set()
 if typ=='pock':
  rows,=data
  for p,e,a in rows:
   require(2<=p<N and p not in seen and e>=1 and prime(p))
   seen.add(p);F*=p**e
   require((N-1)%p==0 and pow(a,N-1,N)==1 and gcd(pow(a,(N-1)//p,N)-1,N)==1)
  require((N-1)%F==0 and F*F>N)
 elif typ=='lucas':
  P,Q,rows=data
  require(gcd(2*Q*(P*P-4*Q),N)==1 and U(N+1,P,Q,N)==0)
  for p,e in rows:
   require(2<=p<N and p not in seen and e>=1 and prime(p))
   seen.add(p);F*=p**e
   require((N+1)%p==0 and gcd(U((N+1)//p,P,Q,N),N)==1)
  require((N+1)%F==0 and (F-1)**2>N)
 else:raise ArithmeticError('unknown certificate')
 return True
