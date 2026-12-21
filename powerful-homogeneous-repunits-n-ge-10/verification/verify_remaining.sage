# SageMath: interval-certified numerical margins and exact, potentially expensive,
# finite verification of assertion F. Not run in the 2026-12-21 revision.
# Usage: sage verify_remaining.sage [length]
import sys
I = RealIntervalField(128)
def Q(s): return QQ(s)
def L(n): return I(n).log()
def positive(x): assert x.lower() > 0, x
c = lambda n: Q("0.2565")*n-Q("1.2565")
Co = I(Q("2.210"))+6*L(12)+L(3)
Ce = Co+I(Q("2.514"))*L(2)
positive(I(Q("0.0548"))*L(1000)-I(Q("0.37286")))
positive(I(Q("0.96597"))*L(35000)-I(Q("10.09556")))
positive(I(Q("0.96597"))*L(9810)+I(Q("0.38820"))*L(23)-I(Q("10.09556")))
positive(I(Q("0.38820")+3*Q("0.96597")/10)*L(5000000)-I(Q("10.09556"))-I(Q("0.96597")/10)*L(11))
positive(I(c(13))*L(6420)-Co)
positive(I(c(14))*L(5169)-Ce)
positive(I(c(15))*L(1200)-Co)
positive(I(c(16))*L(1200)-Ce)
positive(I(c(120))*L(2)-Ce)
print("Numerical cutoffs certified", flush=True)

# Every factorization is exact, with primality proofs requested.
# The small-prime trial division is a speed optimization only.
small = list(prime_range(1000))
def powerful(N):
    for p in small:
        if N % p == 0:
            N //= p
            if N % p != 0: return False
            while N % p == 0: N //= p
        if N == 1: return True
        if p*p > N: return False
    if N == 1: return True
    if N.is_square(): return True
    # Sage's factor(..., proof=True) requires certified prime factors.
    f = N.factor(proof=True)
    assert prod(p**e for p,e in f) == N
    return all(e >= 2 for p,e in f)

lengths = [13] + list(range(15,120))
if len(sys.argv)>1:
    lengths = [int(sys.argv[1])]
    assert lengths[0] == 13 or 15 <= lengths[0] < 120
for n in lengths:
    rhs = Co if n%2 else Ce
    A = 6420 if n==13 else 1200
    pairs = 0
    for a in range(2,A):
        if (I(c(n))*L(a)-rhs).lower() > 0: break
        an=ZZ(a)**n
        for b in range(1,a):
            if gcd(a,b) != 1: continue
            pairs += 1
            N=(an-ZZ(b)**n)//(a-b)
            if powerful(N):
                raise RuntimeError("Counterexample: %s" % ((n,a,b),))
    print("n=%d: %d coprime pairs; 0 powerful" % (n,pairs), flush=True)
print("Selected finite domains verified", flush=True)
