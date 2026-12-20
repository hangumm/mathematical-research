"""Conditional classification; finite checks use Python standard library only.
Analytic input: Pham's C12 single-embedding comparison (Eq. 5),
as specialized in the accompanying argument; exact_bounds.py checks all
subsequent numerical log inequalities by rational arithmetic.
"""
from pathlib import Path
from math import gcd,isqrt
from functools import lru_cache
import json
from exact_bounds import verify_cutoff,exclusion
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
def main():
 print('global cutoff margin >',verify_cutoff())
 expected={(1,1,-1):1,(1,3,1):9,(2,1,1):9,(3,1,1):25}
 seen={};hits={};count={'analytic':0,'witness':0,'duplicate':0,'exception_value':0}
 for n in range(1,232):
  for k in range(1,231//n+1):
   for s in [-1,1]:
    N=n*2**(n*k)+s
    if N in [1,9,25]:hits[n,k,s]=N
    if N in seen:
     count['duplicate']+=1;continue
    seen[N]=True
    if N in [1,9,25]:
     count['exception_value']+=1;continue
    if exclusion(n,k,s):
     count['analytic']+=1;continue
    p=W[N]
    require(prime(p) and N%p==0 and N%(p*p)!=0)
    count['witness']+=1
 require(hits==expected)
 require(count=={'analytic':1514,'witness':604,'duplicate':473,'exception_value':3})
 print(count,'total=',sum(count.values()))
 print('exceptions',sorted(hits.items()))
 print('certified all required prime factors')
if __name__=='__main__':main()
