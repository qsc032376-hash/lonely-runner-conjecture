# Unified witness sieve (2026-12-05)

The input is exactly 19 distinct positive integers. The program normalizes by the gcd and maps each witness back to the original speeds, checking every constraint using BigInt. It never treats a failed sufficient test as a counterexample.

Stages: small denominator 2..20, speed ratio <=19, rational grids with denominators <=80, composite shift with an explicitly certified base, separated block with an explicitly certified base margin, and complete rational endpoint enumeration within a configurable internal budget. The last stage returns UNKNOWN if exhausted early and EMPTY_EXACT only if every endpoint is examined unsuccessfully. The mathematical completeness of endpoint enumeration is in docs/research.md. The composite and separated-block conditions are documented in their respective notes. No smaller-runner theorem is assumed by this implementation.

Reproduce:
- node scripts/unified_sieve.mjs --demo
- node scripts/unified_sieve.mjs 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19
- node scripts/interval_oracle_demo.mjs

Actual runs: 316 deterministic instances (100 random bounded, 100 containing lcm(1..20), 100 divisible clusters, 14 previous grid obstructions, a tight tuple and its large common multiple) all yielded exact witnesses. The default first-success stages were small denominator 128, grid 187, ratio 1. To exercise otherwise unreached branches the demo disables earlier searches in targeted fixtures: composite shift returned 601/1200 and separated block returned 27151569/517316800. The endpoint fallback, zero-budget UNKNOWN, and artificial N=3 negative case also passed. The separate interval oracle checks 100 additional deterministic bounded cases, exactly eight isolated tight witnesses, and an artificial negative case. It is not a proof-tree verifier for earlier large C++ searches.

The test distribution is deliberately structured, not a random sample of all integer speed sets. A 100% pass rate has no bearing on the truth of the unbounded conjecture. The sieve is a constructive sufficient-condition tool, not a complete structural classification at a finite budget. No general finite reduction, new forced prime, or complete 20-runner proof has been obtained.
