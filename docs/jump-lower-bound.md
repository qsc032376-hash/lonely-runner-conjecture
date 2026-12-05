# Unbounded iteration count for monotone interval jumps (2026-12-05)

This refutes the proposed speed-independent bound on the number of jumps of the original monotone algorithm, not the Lonely Runner Conjecture.

Let R=({0,...,18} minus {8,9}) union {28}, Q=20(19n+11) for n>=0, and V={1} union {Q+r:r in R}. There are 19 distinct positive integer speeds, and their gcd is 1.

## Explicit witness

Modulo 19 the offsets R represent precisely all residues except 8: 28 replaces the missing 9, while 8 remains absent. Since Q=11 mod 19, the 18 speeds Q+r represent exactly the nonzero residues modulo 19. Speed 1 is nonzero modulo 19 as well. Consequently t=1/19 gives every speed distance >=1/19>1/20. Thus the original monotone algorithm must eventually find a witness.

## Long forbidden time interval

Set t0=1/20. The original algorithm's first jump from 0 is exactly t0, because speed 1 is the smallest. At t0 speed Q is bad since Q is divisible by 20.

For t=t0+s, 0<s<=1/1000, inspect the fractional parts of r*t for r in R, in cyclic order 0,1,...,7,28,10,...,18. In this interval the displayed order is valid: the phase of 28 is 2/5+28s (subtracting 1 from 28t), all other phases are r/20+rs, and the following gap formulas are positive.

The consecutive gaps are 1/20+s except for the gap from 7 to 28, which is 1/20+21s, and the gap from 28 to 10 and wraparound from 18 to 0, both of which are 1/10-18s. Every gap is strictly less than 1/10. Thus every circle point has distance strictly less than 1/20 to some offset phase. In particular the point -Qt modulo 1 is within that distance of some r*t, so ||(Q+r)t||<1/20. This rules out all witnesses on [t0,t0+1/1000].

Throughout that interval speed 1 is good. Every jump starting in the interval therefore uses a bad interval belonging to a speed >=Q, whose entire length is <=1/(10Q). Since the jump sequence is increasing and starts at t0 after its first jump, it must make strictly more than Q/100 additional jumps before it can reach any witness. Therefore J(V)>=floor(Q/100)+2. As n tends to infinity so does this bound. QED.

## Exact experiments

Run node scripts/jump_lower_bound.mjs. This self-contained regression copies the original solver function from scripts/monotone_jump.mjs, tests Q=220,600,4020,38220,380220, checks the explicit 1/19 witness and directly verifies the returned rational witnesses using BigInt. Observed jump counts are 12,30,174,1650,16302. See results/jump-lower-bound.json.

## Implications and limitations

The earlier proposal J(V)<=C_19 for this particular monotone algorithm is false even among primitive tuples with known witnesses. This is not a complexity lower bound for all LRC algorithms: the earlier small-denominator sieve solves this family immediately at t=1/19 or another small denominator. A promising next algorithmic step is to combine the inexpensive constructive sieve with adaptive jump search, and seek bounds on structurally compressed forbidden blocks instead of individual jumps. No uniform finite reduction or full LRC proof is claimed. Novelty relative to published work has not been checked.
