# On powerful homogeneous repunits of length at least ten
### Conditional analytic reduction and finite verification
Anonymous · 21 December 2026 · Research draft

## Abstract

For coprime positive integers $a>b$, define
$$
R_n(a,b)=(a^n-b^n)/(a-b).
$$
A positive integer is powerful if every prime divisor has exponent at least two. We investigate the exclusion of powerful $R_n(a,b)$ for all $n\ge10$. We record four explicit spectral-height inputs from earlier calculations, derive their finite search domains, independently repeat the exact arithmetic exclusions for lengths 10 and 11, and reduce lengths 12 and 14 to published finite results of Pineda Montoya. The remaining finite domains at length 13 and lengths 15 through 119 were reported excluded in earlier calculations, but their original certificates are unavailable in this revision. An exact verifier is supplied for those domains; it has not been executed in this revision. The full conclusion remains conditional on the explicitly stated analytic inputs and remaining arithmetic verification.

## 1. Analytic inputs and scope

Logarithms are natural; finite decimals denote exact rationals. The following are working hypotheses concerning coprime positive integers $a>b$ whenever $R_n(a,b)$ is powerful.

- **H10:** At $n=10$,
  $$
  0.0548\log a<0.37286.
  $$
- **H11:** At $n=11$,
  $$
  0.96597\log a<10.09556.
  $$
  Further, for every prime $p\ne11$ such that $p^3\mid R_{11}(a,b)$,
  $$
  0.96597\log a+0.38820\log p<10.09556.
  $$
- **H12:** At $n=12$, $a<2^{20}$.
- **H13+:** For every $n\ge13$,
  $$
  [1.2565(n-1)-n]\log a
  \le 2.210+6\log12+2(1.257)\mathbf1_{2\mid n}\log2+\log3.
  $$

These numerical inputs were recorded in exploratory research using spectral-height comparisons, including OpenAI's December 14, 2026 preprints and Pham's rational Kummer and repunit methods. The derivations, stability checks, and original source files could not be recovered in the current environment. In particular, we do not claim that any cited preprint directly states H10–H13+. A complete proof relative solely to those preprints must supply those derivations.

**Conditional theorem.** Under H10–H13+, lengths 10, 11, 12 and 14 are excluded. If the finite assertion F in Section 5 also holds, then all $R_n(a,b)$ with $n\ge10$ are non-powerful.

## 2. Length ten

H10 implies $a<1000$. Factor
$$
R_{10}=R_5(a,b)(a^5+b^5).
$$
The first factor is odd. A common prime divides $a^5-b^5$ and $a^5+b^5$, hence divides both $2a^5$ and $2b^5$. Coprimality and oddness show that the factors are coprime; both must be powerful.

For $2\le a<1000,\ 1\le b<a$, both factors are positive and smaller than $1200^5$. Trial-divide by every prime at most 1200 and reject a factor as soon as an exponent of exactly one is found. If the remaining integer $u>1$ has no such small prime divisor and is powerful, it must be a square or cube: its prime exponents sum to less than five, and exponents at least two allow only 2, 3, 4, or 2+2. This is an exhaustive necessary test.

The exact search tested 303,791 coprime pairs. Two passed the test for $R_5$; neither passed for $a^5+b^5$. Thus there is no counterexample in the H10 range.

## 3. Length eleven

### 3.1. Square case

H11 implies $a<35000$. For each prime $q\le331$, a square $R_{11}$ must reduce to a quadratic residue (including zero). If $q\nmid a$, homogeneity of even degree 10 gives the equivalent test
$$
1+t+\cdots+t^{10}\in\{s^2:s\in\mathbb F_q\},\qquad t=b/a\bmod q.
$$
When $q\mid a$, coprimality requires $q\nmid b$, and the value is $b^{10}$, a square. Primes whose polynomial is always a square may be omitted; omitting a necessary test only enlarges the candidate set.

The exact bitset sieve through 65 active primes leaves zero pairs in the triangular domain $2\le a<35000,\ 1\le b<a$. No external nonsquareness theorem is required.

### 3.2. Nonsquare case

If a powerful integer is not a square, some prime has odd exponent at least three. The prime 11 cannot divide a powerful $R_{11}$: if it divides the quotient then $a\equiv b\pmod{11}$ and LTE gives $v_{11}(R_{11})=1$. For every other prime $p\mid R_{11}$, neither $a$ nor $b$ is divisible by $p$; the order of $a/b$ modulo $p$ is exactly 11 (order one would force $p\mid11$). Consequently $p\equiv1\pmod{11}$ and $p\ge23$. H11 gives $a<9810$.

Also $p^3\le R_{11}\le11a^{10}$. Substituting $\log a\ge(3\log p-\log11)/10$ into H11 yields
$$
(0.38820+3(0.96597)/10)\log p
<10.09556+(0.96597/10)\log11.
$$
In particular $p<5,000,000$, for every prime with exponent at least three.

For each prime $p<5,000,000$ congruent to 1 modulo 11, set $M=p^3$. Choose an element of order 11 modulo $p$, and lift it uniquely to a root of $X^{11}-1$ modulo $p^3$ by Hensel's lemma. Its ten nonidentity powers enumerate every possible residue $z=b/a\bmod M$.

For $M\le2\cdot9810^2$, enumerate every $2\le a<9810$ and all $1\le b<a$ congruent to $az\bmod M$. For $M>2\cdot9810^2$, the identity $az=b+hM$ implies
$$
0<\frac zM-\frac ha=\frac b{aM}<\frac1{2a^2}.
$$
Since $\gcd(a,b)=1$, we have $\gcd(a,h)=1$. Legendre's criterion shows that $h/a$ is a convergent of $z/M$. Enumerating convergent denominators $a<9810$ and checking the least positive residue $b<a$ is exhaustive.

For each resulting coprime pair, collect all enumerated primes $p$ with $p^3\mid R_{11}$. Discard the pair if $11\mid a-b$. Remove the entire valuation of each collected prime. If the original quotient were powerful, every prime still present would have exponent two, because every prime of exponent at least three is in the exhaustive list. Thus the residual must be a square. All these tests use integer arithmetic.

### 3.3. Repeated computation

| Quantity | Count |
|---|---:|
| Primes in the cube search | 34,867 |
| Lifted nonidentity roots | 348,670 |
| Pair-prime incidences | 24,560 |
| Distinct coprime pairs | 24,557 |
| Pairs after the 11-adic exclusion | 22,512 |
| Square residuals | 0 |

Together with the square sieve this excludes length eleven under H11. These counts were reproduced in the current session and supersede earlier exploratory candidate counts.

## 4. Lengths twelve and fourteen

Use the finite part of Theorem O(a) in Pineda Montoya, *Simple prime divisors of power sums, binary recurrences and consecutive products*, version 2: both sixth-power signs have a simple prime at least five up to $a=2^{20}$, and neither seventh-power sign is powerful up to $a=700000$. These published finite results are cited, not independently rerun here.

For length twelve, H12 places $a$ inside the sixth-power region. Factor
$$
R_{12}=R_6(a,b)(a^6+b^6).
$$
An odd simple prime in $a^6+b^6$ remains simple in the product: a common odd prime would divide both $a^6-b^6$ and $a^6+b^6$, contrary to coprimality. The stated finite theorem gives a prime at least five.

For length fourteen, H13+ gives $a<5169<700000$. Now
$$
R_{14}=R_7(a,b)(a^7+b^7).
$$
The first factor is odd, and the gcd divides 2, hence equals one. A powerful product would force its second factor to be powerful, contradicting the finite seventh-power result.

## 5. Remaining finite domains and the global exponent range

Define
$$
c_n=0.2565n-1.2565,\quad C_o=2.210+6\log12+\log3,\quad C_e=C_o+2.514\log2.
$$
For $n\ge13$, $c_n>0$, and H13+ gives $c_n\log a\le C_o$ or $C_e$ according to parity. At length 13, $a<6420$. For odd $n\ge15$ and even $n\ge16$, monotonicity in $n$ and comparison at $a=1200$ give $a<1200$. Since $a\ge2$, at $n=120$ even the larger right-hand side is less than $c_{120}\log2$, so $n<120$. The supplementary Sage script certifies the numerical comparisons by interval arithmetic.

The remaining finite assertion is precisely:

**F.** For all coprime pairs in the following domains, $R_n(a,b)$ is not powerful:
1. $n=13,\ 2\le a<6420,\ 1\le b<a$.
2. $15\le n\le119,\ 2\le a<1200,\ 1\le b<a$, with the tighter per-length bound of H13+ permitted.

Earlier exploratory research reported zero counterexamples. Its original computational files could not be recovered. The accompanying verifier performs F using certified factorization with optional per-length selection, but its complete run is outstanding in this revision. F is **not** asserted as a newly verified fact. Once F is independently certified and the analytic inputs H10–H13+ justified, the preceding arguments prove the full exclusion for every $n\ge10$.

## 6. Reproducibility and remaining work

- Run node verification/verify_10_11.js to reproduce the exact new computations; no dependencies.
- Run sage verification/verify_remaining.sage to check the numerical cutoffs and remaining domains. The latter uses certified factorization and may be computationally expensive.
- Restore and check the complete spectral comparison derivations, including stability, exceptional-place, and numerical margins.
- Lengths $6\le n\le9$ are not addressed. The claim concerns positive coprime bases only.

## References

1. OpenAI, *Absolute spectral height inequalities on the projective line*, 14 December 2026, [source](https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026).
2. OpenAI, *The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*, 14 December 2026, [source](https://github.com/openai/math/tree/main/preprints).
3. M. K. Pham, *Rational Kummer Spectral Bounds*, [Hexagon 2612.02660v1](https://hexagonmath.org/2612.02660v1), 16 December 2026.
4. M. K. Pham, *Spectral Height Bounds for Goormaghtigh's Conjecture and Powerful Repunits*, [Hexagon 2612.03209v1](https://hexagonmath.org/2612.03209v1), 17 December 2026.
5. S. Pineda Montoya, *Simple prime divisors of power sums, binary recurrences and consecutive products*, Theorem O(a), [Hexagon 2612.03045v2](https://hexagonmath.org/2612.03045v2).
6. G. H. Hardy and E. M. Wright, *An Introduction to the Theory of Numbers*, continued fractions and Legendre's approximation criterion.

**Provenance.** This exploratory manuscript and code were developed with OpenAI ChatGPT. No independent peer review or priority claim is made. This is not a claim of an unconditional or fully certified solution.
