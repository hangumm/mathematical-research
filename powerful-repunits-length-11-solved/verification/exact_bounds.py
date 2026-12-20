from fractions import Fraction as Q
from functools import lru_cache
# Rigorous log bounds by log(x)=2*atanh((x-1)/(x+1)).
def series(x,terms=20):
 t=(x-1)/(x+1)
 lo=sum((2*t**(2*j+1)/Q(2*j+1) for j in range(terms)),Q(0))
 hi=lo+2*t**(2*terms+1)/(Q(2*terms+1)*(1-t*t))
 return lo,hi
LOG2=series(Q(2))
@lru_cache(None)
def log_bounds(x):
 k=x.bit_length()-1
 a,b=series(Q(x,2**k))
 return a+k*LOG2[0],b+k*LOG2[1]
@lru_cache(None)
def fac(n):
 out={};d=2
 while d*d<=n:
  while n%d==0:
   out[d]=out.get(d,0)+1;n//=d
  d+=1
 if n>1:out[n]=out.get(n,0)+1
 return out
def exclusion(n,k,s):
 m=n*k
 if m<24:return False
 A=n*2**m;N=A+s
 # v_3(B)=1 itself is a simple divisor.
 if N%3==0 and N%9!=0:return True
 # lower bound for (s_C12-1) log A
 lhs=Q(256,1000)*(log_bounds(n)[0]+m*LOG2[0])
 # upper bound, including the near-diagonal correction
 rhs=Q(222,100)+Q(6,2**(m//6))+Q(1256,1000*(A-1))
 f=fac(n)
 rhs+=sum((6*max(0,1-Q(e,12))*log_bounds(p)[1] for p,e in f.items() if p>3),Q(0))
 L3=6*max(0,Q(3,2)-Q(f[3],12)) if 3 in f else (Q(126,100) if N%9==0 else 6)
 rhs+=L3*log_bounds(3)[1]
 return lhs>rhs
def verify_cutoff():
 # for m>=24, rhs <= 2.22 + .375 + 9 log3 + 0.000001 + 5.5 log n.
 assert Q(1256,1000*(2**24-1)) < Q(1,10**6)
 C=Q(222,100)+Q(3,8)+9*log_bounds(3)[1]+Q(1,10**6)
 m=232
 lhs=Q(256,1000)*m*LOG2[0]-Q(5244,1000)*log_bounds(m)[1]
 assert lhs>C
 # derivative positive for all m>=232
 assert Q(256,1000)*LOG2[0]>Q(5244,1000*m)
 return float(lhs-C)
if __name__=='__main__':print('cutoff margin at 232:',verify_cutoff())
