# Primitive lifting obstruction (2026-12-05)

Theorem. Let p>20 be prime and let H be a nonzero sign-residue hitting set for the p-grid at threshold 1/20, of size at most 18. For every positive integer m coprime to p, there exists a primitive set V of 19 distinct positive integer speeds, none divisible by p, with no lonely time on the entire grid a/(mp).

Proof. Put W={1} union {m*h:h in H}, choosing positive representatives h in 1..(p-1)/2. Its size is at most 19 and it contains 1. Every member is nonzero mod p. For any integer a not divisible by p the hitting property supplies h with ||a*h/p||<1/20, so ||a*(m*h)/(mp)||<1/20. For a divisible by p all m*h have distance zero. Therefore W blocks every grid time. Pad W to size 19 with distinct integers congruent to 1 mod mp, avoiding existing speeds. The resulting V still contains 1, hence gcd(V)=1; no added speed is divisible by p and adding speeds cannot create a grid witness. QED.

Corollary. For any finite family of denominators with lcm Q divisible by p exactly once, write Q=mp. Each grid is a subset of the Q-grid; the same construction defeats all of them simultaneously. Thus these grids plus primitivity alone cannot force p to divide a speed. This does not rule out additional structural conditions on a hypothetical genuine counterexample, or adaptive denominator choices.

Exact experiment: all 14 primes 23..79 have verified base hitting sets of size <=18 from the preceding modular profiles. The construction with m=20 was independently checked by BigInt residue arithmetic for every numerator, after padding to exactly 19 speeds. Run node scripts/primitive_lift_obstruction.mjs. Output: results/primitive-lift-obstruction.json. No solver optimality is needed.

For the explicit p=23 example V=[1,20,40,60,80,100,120,140,160,180,200,220,461,921,1381,1841,2301,2761,3221], the complete endpoint search found the ordinary lonely witness t=61/400. This confirms that grid failure is not a counterexample to LRC. No new forced prime or general proof is claimed. Originality has not been established.
