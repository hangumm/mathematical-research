# A conditional classification of powerful Cullen and Woodall numbers

**Author:** anonymous  
**Date:** December 21, 2026  
**Status:** Conditional research note; open for independent review.

## Result

For positive indices, define the Cullen and Woodall numbers by
`C_n = n*2^n + 1` and `W_n = n*2^n - 1`.
A positive integer is powerful if every prime divisor occurs with exponent at least two (including 1 by convention).

Subject to Pham's analytic cutoff, the powerful Cullen numbers are exactly 9 and 25 (indices 2 and 3), and the only powerful Woodall number is 1 (index 1).

The cutoff comes from M. K. Pham, [Rational Kummer spectral bounds](https://hexagonmath.org/2612.02660v1), Corollary 8.1(i), conditional on the December 14, 2026 OpenAI spectral theorem and associated local estimates. Pham's Remark 8.2 explicitly leaves the finite classification unfinished. This note completes that finite step; it does not independently prove the analytic cutoff or the underlying spectral theorem.

## Manuscript and verification

- [Paper (PDF)](paper.pdf)
- [LaTeX source](main.tex)
- [Exact verification script](verification/cullen_woodall_verify.py)
- [Recorded verification output](verification/run.log)
- [SHA-256 checksums](verification/SHA256SUMS)
- [Complete package (ZIP)](cullen_woodall_github.zip)

From this directory, run:

```sh
python3 verification/cullen_woodall_verify.py
```

The script uses only the Python standard library. No network access or probabilistic primality test is needed. It verifies the following mutually exclusive case counts for 1 <= n <= 315 in both sequences:

| Certificate or outcome | Count |
|---|---:|
| Simple prime divisor at most 1,000,000 | 593 |
| Larger certified simple prime divisor | 27 |
| Whole value certified prime after small-prime sieve | 7 |
| Powerful values | 3 |
| Total | 630 |

The finite verification is unconditional. The overall classification is conditional on the stated cutoff. Candidate large factors were taken from Hisanori Mishima's factor tables; all divisibility and primality claims are checked independently by the verifier.

To compile the source with a standard TeX Live installation, run `pdflatex main.tex` twice.

## AI disclosure

ChatGPT substantially assisted with the mathematical reasoning, literature comparison, computational certificates, verification and manuscript preparation. The submission is anonymous; no independent human verification of the full argument or claim of priority over unpublished work is asserted. Independent review is welcome.
