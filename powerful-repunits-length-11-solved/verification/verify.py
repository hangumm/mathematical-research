"""Exact finite verification of the conditional length-11 repunit theorem.
All interval, residue and primality checks use the Python standard library.
The spectral inequality and its local bounds are mathematical inputs.
"""
from fractions import Fraction as Q
from math import isqrt
from exact_bounds import log_bounds, series
from prime_verify import W,prime,PRIMES,require
S=Q(12565,10000)
E=Q(72,100)
M=Q(1065,1000)
C=Q(1713,100)
SMALL=1000;BOUND=1200000;PBOUND=800000
PTEST=1000000
PS=[p for p in PRIMES if p==11 or p%11==1]
def N(x):return (x**11-1)//(x-1)
def verify_constants():
 # w0=sqrt(3/17), R0=30/17, s=6*(2*w0-4/T)/R0.
 w=Q(420084,1000000); R0=Q(30,17); T=Q(17,2)
 require(w*w<Q(3,17))
 require(6*(2*w-4/T)/R0>S)
 require(12/R0*Q(3,2)*w*series(Q(32,27))[0]>E)
 # For |x|>=1000 the archimedean error is bounded by 6e-5;
 # the lower bound for log N loses at most 1/t+1/(t^11-1).
 require(1000**11>100000**6)
 err=Q(6,100000)+S*(Q(1,1000)+Q(1,1000**11-1))
 require(Q(2210,1000)+6*log_bounds(12)[1]+err<C)
 # global p and x bounds; 23 is the least possible prime.
 require(M*log_bounds(BOUND)[0]+E*log_bounds(23)[0]>C)
 require(M*log_bounds(SMALL)[0]+E*log_bounds(PBOUND)[0]>C)
 # If one cube prime p<=PBOUND and another q>PTEST are present:
 require(M*log_bounds(SMALL)[0]+E*(log_bounds(23)[0]+log_bounds(PTEST)[0])>C)
def squarefree_obstruction():
 # Q(x)=256x^5+128x^4+96x^3+80x^2+70x+63 is odd.
 # Algebraic identity for 256²*N(x)-Q(x)^2, coefficient lists:
 poly=[63,70,80,96,128,256]
 sq=[0]*11
 for i,c in enumerate(poly):
  for j,d in enumerate(poly):sq[i+j]+=c*d
 diff=[256**2-c for c in sq]
 require(diff==[61567,56716,50556,42240,29568,0,0,0,0,0,0])
 require(poly[0]%2==1 and all(c%2==0 for c in poly[1:]))
 # For t>=256, |Q|>200t^5 and |difference|<30000t^4.
 require(Q(256)-sum(Q(c,256**(5-i)) for i,c in enumerate(poly[:-1]))>200)
 require(sum(Q(c,256**(4-i)) for i,c in enumerate(diff[:5]))<30000)
 require(Q(30000,200*256)<1)
 for x in range(-255,256):
  if abs(x)>=2:require(isqrt(N(x))**2!=N(x))
def candidates():
 out={x:0 for x in range(-SMALL+1,SMALL) if abs(x)>=2}
 for p in PS:
  if p==11 or p>PBOUND:continue
  pe2=p*p;pe3=pe2*p
  a=2
  while (g:=pow(a,(p-1)//11,p))==1:a+=1
  require(g!=0 and pow(g,11,p)==1)
  r=g;seen=set()
  while r!=1:
   require(r not in seen);seen.add(r)
   der=11*pow(r,10,p)%p
   inv=pow(der,p-2,p);require(der*inv%p==1)
   v=pow(r,11,pe2)-1
   require(v%p==0)
   r2=r+p*((-(v//p)*inv)%p)
   v2=pow(r2,11,pe3)-1
   require(v2%pe2==0)
   r3=r2+pe2*((-(v2//pe2)*inv)%p)
   require(pow(r3,11,pe3)==1 and r3%p==r and 0<=r3<pe3)
   for x in range(r3,BOUND+1,pe3):
    if x>=SMALL:out[x]=p
   for x in range(r3-pe3,-BOUND-1,-pe3):
    if x<=-SMALL:out[x]=p
   r=r*g%p
  require(len(seen)==10)
 return out
def main():
 verify_constants();squarefree_obstruction()
 xs=candidates()
 # original check independently recomputes the complete candidate set
 require(len(xs)==4088)
 counts={'small_witness':0,'large_witness':0,'large_spectral':0}
 for x,p in xs.items():
  n=N(x)
  if abs(x)>=SMALL:require(23<=p<=PBOUND and n%(p**3)==0 and prime(p))
  if x in W:
   q=W[x]
   require(prime(q) and n%q==0 and n%(q*q)!=0)
   counts['small_witness' if abs(x)<SMALL else 'large_witness']+=1
  else:
   require(abs(x)>=SMALL)
   R=n
   for q in PS:
    while R%q==0:R//=q
   require(isqrt(R)**2!=R)
   # All prime divisors of n are 11 or 1 mod 11.
   # R has an odd-exponent prime q>PTEST; under powerfulness q^3|n.
   # p is distinct from q and the two enhanced gains contradict C.
   counts['large_spectral']+=1
 require(counts=={'small_witness':1996,'large_witness':1600,'large_spectral':492})
 print('exact candidate count',len(xs),counts)
 print('verified all candidates; no powerful repunit of length 11 (conditional)')
if __name__=='__main__':main()
