# Powerful Homogeneous Repunits of Length ≥10 (Conditional Research Note)

Research draft · December 21, 2026 · Anonymous · AI-assisted.

The target is to prove that no coprime positive integers a>b make R_n(a,b)=(a^n-b^n)/(a-b) powerful when n≥10.

- [Research manuscript](paper.md)
- [LaTeX source (not yet compiled in this revision)](main.tex)
- [Verification code for n=10 and n=11](verification/verify_10_11.js)
- [Repeated verification results](verification/results.json)
- [Exact verifier for the remaining finite domains](verification/verify_remaining.sage)

**Status.** The conditional exclusions at n=10 and n=11 have been recalculated. The n=12 and n=14 reductions use Pineda Montoya's published finite theorem. The analytic inequalities H10–H13+ are explicitly stated working hypotheses because their original derivations could not be recovered; prior finite exclusions at n=13 and n≥15 have not been reproduced in this revision. The full n≥10 conclusion therefore remains conditional on these inputs and certification of the remaining finite domains. No claim of an unconditional or fully verified solution is made.

Lengths 6 through 9 are outside the scope of this note.

## Reproduce

From this directory:

```sh
node verification/verify_10_11.js
sage verification/verify_remaining.sage
```

The second command may be computationally expensive. Pass one length as a command-line argument for a separate run. See the manuscript for the exact hypotheses and source citations.
