# Circular-gap forbidden block compression (2026-12-05)

## Lemma
Let W be any subset of the positive integer speed set, b0=min W, and let r_i=w_i-b0. At a rational time t0, sort the phases r_i*t0 mod 1 cyclically, breaking ties by increasing r_i. Let g_i be consecutive gaps (including wraparound) and s_i the corresponding differences of offsets, so their sum is 1 and the sum of slopes is 0. For a duration h>0 suppose every affine gap satisfies 0<=g_i+s_i*u<2/N for all 0<u<h. Then no t in (t0,t0+h) can be a witness at threshold 1/N for W or any superset V.

Proof: use the unwrapped lifts at t0 and advance them with slopes r_i. Nonnegative gaps preserve cyclic order modulo 1; their sum stays 1, even if the lifts cross an integer. Every point of the circle lies at distance at most half the largest cyclic gap from some phase. The point -b0*t mod 1 therefore has distance strictly less than 1/N from some r_i*t mod 1, implying ||w_i*t||<1/N. This gives an exact forbidden block independently of the magnitude of the common speed. QED.

At an already known bad time t0, one can safely jump to t0+h: the left endpoint is bad by direct residue checking, the open interior by the lemma, and the right endpoint is not discarded. To compute h, reject gaps initially greater than 2/N, gaps equal to 2/N with nonnegative slope, or zero gaps with negative slope. For positive slope the next limit is (2/N-g_i)/s_i; for negative slope it is g_i/(-s_i). Take the minimum positive limit and cap at 1. All comparisons are rational integer cross-products. The code examines sorted suffixes of V of size >N/2; this is a heuristic selection of subsets but every accepted block has the exact guarantee.

## Search completeness
At a bad time choose the farthest endpoint among ordinary forbidden-interval jumps and certified blocks. Each jump skips only bad times and strictly increases t. The next endpoint in [0,1/2] is either an ordinary endpoint (Nk+1)/(Nv), or a time at which a difference of two distinct speeds times t is an integer or congruent to +/-2/N modulo 1. There are finitely many such rational events in [0,1/2] for a fixed V. A duration cap of 1 exits the half period. Thus the unlimited search terminates, is complete by reflection symmetry t->1-t, and finds the earliest witness if one exists. A finite budget returns UNKNOWN rather than asserting an empty intersection.

## Reproduce
node scripts/block_jump.mjs --demo

The prior unbounded-jump family was checked for Q=220,600,4020,38220,380220 and 38000000000000000000220. Baseline vs compressed jumps: 12/3,30/4,174/3,1650/13,16302/7,UNKNOWN after 250000/13. All compressed witnesses were checked with exact residues; where baseline finished, earliest rational witnesses matched. The blocks field counts successful updates of the candidate endpoint (not necessarily separate executed jumps).

Differential checks covered every nonempty subset of 1..8 for N=3..7 (1275 cases including 241 empty cases), comparing exact status and earliest witness with the noncompressed algorithm. These are small-case cross-checks, not a formal proof checker for the large bounded search. The solver remains a separate script.

## Open proof obligations
This eliminates a particular bottleneck of the original algorithm on an explicit family. It does not show a speed-independent bound on compressed iterations, rule out genuine counterexamples, or close the general 20-runner conjecture. Existing published finite-reduction theory is not absent; the missing piece here is an audited applicable reduction with feasible, fully verified computations, including smaller-runner hypotheses. No originality claim or external 19-runner proof verification is made in this note.
