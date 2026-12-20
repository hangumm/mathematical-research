"""Exact finite verification for powerful Cullen/Woodall numbers.

The analytic cutoff n <= 315 is an external input:
M. K. Pham, Rational Kummer Spectral Bounds (2026-12-16),
Corollary 8.1(i), https://hexagonmath.org/2612.02660v1.
This file proves the bounded classification, with Python standard library only.
Candidate large factors were obtained from Hisanori Mishima's factor tables,
https://www.asahi-net.or.jp/~KC2H-MSM/mathland/matha1/index.htm .
The tables are not trusted for primality or divisibility: both are checked.
Run: python3 cullen_woodall_verify.py
"""
from math import gcd, isqrt
from functools import lru_cache

FACTORS = {(-1, 58): 1857484646311031239,
 (-1, 72): 434445574513,
 (-1, 86): 135794443084875897501689647,
 (-1, 152): 1369393,
 (-1, 159): 373495427413,
 (-1, 168): 793268863868329,
 (-1, 202): 6349086310647768409304262792689,
 (-1, 211): 1523978951215517,
 (-1, 245): 8857361882781395220427,
 (-1, 253): 154319382407,
 (-1, 263): 2026647209,
 (-1, 272): 2416149541696444378932580061,
 (-1, 278): 9988463834053,
 (1, 28): 8937209,
 (1, 49): 340549971822769,
 (1, 74): 130860199,
 (1, 92): 94957781,
 (1, 193): 3578059,
 (1, 208): 4660549,
 (1, 229): 301622720557,
 (1, 245): 25935383,
 (1, 251): 307653395464509967970123309,
 (1, 252): 18424659817,
 (1, 285): 30904835831,
 (1, 293): 12010369901,
 (1, 303): 72309071,
 (1, 308): 12334837}

POCKLINGTON = {9988463834053: [(1065777191, 1, 2)],
 32458246467109: [(85887463, 1, 2)],
 41617968926407: [(95590427, 1, 2)],
 340549971822769: [(266083, 1, 2), (1787, 1, 2)],
 793268863868329: [(3743717, 1, 2), (757, 1, 2)],
 1523978951215517: [(16173313147, 1, 2)],
 5991526134122497: [(44260123, 1, 2), (2003, 1, 2)],
 13650693807861497: [(41617968926407, 1, 2)],
 31306960596616277: [(73855279, 1, 2), (741077, 1, 2)],
 1857484646311031239: [(10745356289, 1, 2)],
 8857361882781395220427: [(13650693807861497, 1, 2)],
 31131234086399793099883: [(837398006531, 1, 2)],
 135794443084875897501689647: [(31131234086399793099883, 1, 2)],
 195845982777569926302400511: [(5087714473, 1, 2), (241979, 1, 2)],
 307653395464509967970123309: [(31306960596616277, 1, 2)],
 2416149541696444378932580061: [(32458246467109, 1, 2), (10317757, 1, 2)],
 6349086310647768409304262792689: [(5991526134122497, 1, 2)],
 393050634124102232869567034555427371542904833: [(47, 1, 2), (3, 1, 3), (2, 141, 5)]}

# (P,Q) in U(k+2) = P U(k+1) - Q U(k); U(0)=0,U(1)=1.
LUCAS = {30:(1,7),75:(1,7),115:(1,6),123:(1,5),249:(1,10)}
LIMIT = 1_000_000

def require(value):
    if not value:
        raise ArithmeticError("certificate check failed")

def sieve():
    a = bytearray(b"\x01")*(LIMIT+1)
    a[:2] = b"\x00\x00"
    for p in range(2,isqrt(LIMIT)+1):
        if a[p]:
            a[p*p::p] = b"\x00"*((LIMIT-p*p)//p+1)
    return [p for p in range(2,LIMIT+1) if a[p]]

PRIMES = sieve()

@lru_cache(None)
def prime(p):
    require(p >= 2)
    if p <= LIMIT**2:
        for q in PRIMES:
            if q*q > p:
                break
            require(p%q != 0)
        return True
    rows = POCKLINGTON[p]
    F = 1
    seen = set()
    for q,e,a in rows:
        require(2 <= q < p and e >= 1 and q not in seen and prime(q))
        seen.add(q)
        F *= q**e
        require((p-1)%q == 0)
        require(pow(a,p-1,p) == 1)
        require(gcd(pow(a,(p-1)//q,p)-1,p) == 1)
    require((p-1)%F == 0 and F*F > p)
    return True

def mul(A,B,P,Q,N):
    a,b = A
    c,d = B
    return ((a*c-b*d*Q)%N,(a*d+b*c+P*b*d)%N)

def U(k,P,Q,N):
    a,b = (1,0),(0,1)
    while k:
        if k&1: a = mul(a,b,P,Q,N)
        b = mul(b,b,P,Q,N)
        k //= 2
    return a[1]

def lucas_prime(N,P,Q):
    # For every prime r dividing N, the order of alpha/beta divides r-1 or r+1,
    # where alpha,beta are distinct nonzero roots of X^2-PX+Q over F_(r^2).
    # The two Lucas checks force the full 2-part of N+1 to divide that order.
    t = (N+1)&-(N+1)
    require((t-1)**2 > N and gcd(2*Q*(P*P-4*Q),N) == 1)
    require(U(N+1,P,Q,N) == 0)
    require(gcd(U((N+1)//2,P,Q,N),N) == 1)
    return True

def main():
    counts = dict(small=0, large=0, whole_prime=0, exceptions=0)
    cases = {(1,2):9,(1,3):25,(-1,1):1}
    for s in (1,-1):
        for n in range(1,316):
            N = n*2**n+s
            if (s,n) in cases:
                require(N == cases[s,n])
                counts["exceptions"] += 1
                continue
            p = next((p for p in PRIMES if N%p == 0 and N%(p*p) != 0),None)
            if p is not None:
                counts["small"] += 1
                continue
            if (s,n) in FACTORS:
                p = FACTORS[s,n]
                require(prime(p) and N%p == 0 and N%(p*p) != 0)
                counts["large"] += 1
                continue
            if s == -1 and n in LUCAS:
                require(lucas_prime(N,*LUCAS[n]))
            else:
                require((s,n) in {(1,141),(-1,81)} and prime(N))
            counts["whole_prime"] += 1
    require(counts == dict(small=593,large=27,whole_prime=7,exceptions=3))
    print(counts)
    print("630 cases checked. Powerful: C_2=9, C_3=25, W_1=1.")

if __name__ == "__main__":
    main()
