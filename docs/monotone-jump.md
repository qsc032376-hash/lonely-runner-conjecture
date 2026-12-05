# Adversarial fixed-grid family and monotone interval jumps (2026-12-05)

## Explicit unbounded family

Let Q be any positive multiple of 20, and let 1<=c<=Q with c congruent to 1 modulo 20. Set V={1,Q} union {jQ+c: 1<=j<=17}. Assume Q>=20. These are 19 distinct positive speeds with gcd 1. If Q is divisible by lcm(1,...,D), no grid time a/q for 1<=q<=D is a witness, since Q*a/q is integral.

Nevertheless t*=(Q+1)/(20Q) is an exact witness. For speed 1 its fractional part is between 1/20 and 1/10; for speed Q it is 1/20; for speed jQ+c its fractional part is (j+1)/20+c/(20Q), between 2/20 and 19/20. Thus all constraints hold, including equality boundaries. Scaling Q by arbitrary positive integers preserves the fixed-grid obstruction. This family is not a counterexample to LRC. In fact it illustrates that primitive tuples alone cannot give a bounded speed ratio or a finite universal rational grid.

## Monotone jump search

For N>=2 and positive integer v, the bad time set is the union of open intervals ((k-1/N)/v,(k+1/N)/v), k integral. Start at t=0. If every constraint is satisfied, return PASS with t. Otherwise, for every bad speed, compute the right endpoint of its bad interval containing t; take the maximum R of those endpoints. The entire half-open interval [t,R) is bad for at least the speed attaining R. Hence no witness is skipped. Every jump strictly increases t and lands on an allowed left endpoint of some speed. On [0,1/2] there are finitely many such endpoints. By symmetry t -> 1-t, a witness in a full period exists iff there is one in [0,1/2]. Therefore crossing 1/2 proves EMPTY_EXACT; a finite budget exhausted before deciding returns UNKNOWN. The search is complete without a budget, but there is no uniform bound on the number of jumps established here.

For V above the first jump from 0 reaches 1/20 because speed 1 is present; there only Q is bad. The next jump reaches t*, proving the family is solved in exactly two jumps regardless of Q. Both steps use exact fractions.

## Reproduction and comparison

Run node scripts/monotone_jump.mjs --demo. The new search and previous unified sieve (at commit 8f148cf84d014f83138cde2232b77a6a3ba7101f) were executed on twelve inputs, using Q=lcm(1,...,100) times one of 1,10,10^12,10^50 and c in {1,101,181}. The old default sieve returned UNKNOWN after 100000 endpoint checks in every case; the new jump search returned PASS after exactly two jumps in every case. All witnesses were checked directly using BigInt. The tight set, an artificial negative control N=3, and zero-budget behavior also passed. See results/monotone-jump.json. The comparison uses operation counts, not benchmark timings. The new solver is a separate script; existing unified_sieve.mjs is unchanged. The demo reproduces new runs; to repeat baseline use the older unified sieve on the explicit inputs defined here.

No general 20-runner proof, uniform finite reduction or novelty claim. These are purpose-built fixtures, not evidence of universal two-jump performance.
