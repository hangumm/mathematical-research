# Generalized Cullen–Woodall Powerful Numbers Problem Solved (Conditional)

Research note · December 21, 2026 · AI-assisted, not independently peer-reviewed.

## Result

Subject to the single-embedding C12 spectral comparison and local estimates in Pham's December 17, 2026 preprint, the only powerful integers of the form `n*2^(k*n) ± 1`, for positive integers n and k, are 1, 9 and 25. The complete list of triples (n, k, sign) is:

| n | k | sign | value |
|---:|---:|---:|---:|
| 1 | 1 | − | 1 |
| 1 | 3 | + | 9 |
| 2 | 1 | + | 9 |
| 3 | 1 | + | 25 |

The proof derives a uniform cutoff `k*n <= 231` and checks all 2,594 parameter triples within it. The finite arithmetic and primality certification are exact; the spectral inputs themselves are not established independently here.

- [Manuscript (PDF)](paper.pdf)
- [LaTeX source](main.tex)
- [Complete source and verification archive](generalized_cullen_woodall_github.zip)
- [Recorded verification output](verification/run.log)

## Reproduce

Run from this directory with Python 3; no dependencies or network access are necessary.

```sh
python3 verification/verify.py
(cd verification && sha256sum -c SHA256SUMS)
```

The verifier checks the rational numerical margins, exact witness primes, multiplicities, and all candidates within the stated analytic cutoff.

## Analytic inputs and provenance

- M. K. Pham, [Spectral Height Bounds for Goormaghtigh's Conjecture and Powerful Repunits](https://hexagonmath.org/2612.03209v1), Eq. (5), Lemma 5.1.
- M. K. Pham, [Rational Kummer Spectral Bounds](https://hexagonmath.org/2612.02660v1), Theorem 2.1 and local estimates.
- OpenAI, [Absolute spectral height inequalities on the projective line and related preprints](https://github.com/openai/math/tree/main/preprints).

ChatGPT assisted the derivation, manuscript preparation and computational verification. This is a conditional research result, not a claim of an unconditional, formally verified, or independently adjudicated solution. No priority claim is made.
