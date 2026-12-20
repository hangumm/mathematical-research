# Powerful Repunits of Length 11 Solved (Conditional)

Research note · December 21, 2026 · AI-assisted, not independently peer-reviewed.

## Result

Subject to the single-embedding C12 spectral comparison and local estimates in Pham's December 17, 2026 preprint, and the isolated-order-two gain formula in OpenAI's spectral-height work, no integer x with |x| ≥ 2 makes

`N(x) = 1 + x + x^2 + ... + x^10`

a powerful integer (one in which every prime divisor appears to exponent at least two).

The argument improves the local spectral gain at primes with exponent at least three. A nonsquare obstruction and exact lifting of eleventh roots of unity reduce the search to 4,088 signed bases. All are excluded by exact witnesses or by the stated spectral bound.

| Outcome | Bases |
|---|---:|
| Small bases with a certified simple prime factor | 1,996 |
| Large bases with a certified simple prime factor | 1,600 |
| Large bases excluded by the strengthened spectral bound | 492 |
| Total | 4,088 |

- [Manuscript (PDF)](paper.pdf)
- [LaTeX source](main.tex)
- [Complete source and verification archive](powerful_repunits_length_11_github.zip)
- [Recorded verification output](verification/run.log)

## Reproduce

Run from this directory with Python 3; no dependencies or network access are necessary.

```sh
python3 verification/verify.py
(cd verification && sha256sum -c SHA256SUMS)
```

The verifier checks exact primality certificates, simple-prime witnesses, the enumeration, residual nonsquareness, and rational numerical margins after the stated spectral constants.

## Analytic inputs and provenance

- M. K. Pham, [Spectral Height Bounds for Goormaghtigh's Conjecture and Powerful Repunits](https://hexagonmath.org/2612.03209v1), Eq. (5), Lemma 5.1 and Theorem 1.3.
- M. K. Pham, [Rational Kummer Spectral Bounds](https://hexagonmath.org/2612.02660v1), Theorem 2.1.
- OpenAI, [Absolute spectral height inequalities on the projective line and related preprints](https://github.com/openai/math/tree/main/preprints), including the isolated-order-two estimate.

ChatGPT assisted the derivation, manuscript preparation and computational verification. This is a conditional research result, not a claim of an unconditional, formally verified, or independently adjudicated solution. No priority claim is made.
