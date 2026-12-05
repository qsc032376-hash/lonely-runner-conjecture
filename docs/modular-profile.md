# Modular sieve for 20 runners

For a counterexample V of 19 speeds, if q divides none of the speeds, their nonzero sign-residue classes must hit every E_a={r in 1..floor(q/2): 20 min(ar mod q, q-(ar mod q)) < q}, for 1<=a<=floor(q/2). This follows by evaluating t=a/q; replacing residues or numerators by their negatives preserves distance. Thus the computed hitting number is a necessary lower bound on the number of distinct sign-residues. The alternative is that some speed is divisible by q (stronger than merely q dividing the product for composite q).

## Exact formula for 21<=q<=40

Write phi(q) for Euler's totient and omega(q) for the number of distinct prime divisors. The minimum hitting number, excluding residue zero, is phi(q)/2 for prime q and phi(q)/2+omega(q) for composite q.

Proof. If a is a unit, the only bad nonzero residues of ar modulo q are +/-1: q/20 is greater than 1 and at most 2, and the inequality is strict. Hence every unit sign-class must be selected. There are phi(q)/2 of these. If a is not a unit, its reduced denominator h=q/gcd(a,q) is a proper divisor, 2<=h<=20. Its bad residues are precisely the nonzero multiples of h. For composite q the maximal proper divisors are q/p for each distinct prime p|q. All exceed 1. No nonzero residue can be divisible by two such distinct maximal divisors because their lcm is q, and no unit hits any of these edges. Thus omega(q) additional classes are necessary. Conversely choose the sign class of q/p for every prime p|q, and all unit sign classes. Every proper divisor h>1 divides at least one q/p, so all edges are hit. For prime q there are no nonunit numerators in the range, completing the proof.

All 20 computed values in 21..40 were checked against this formula. In particular, if a counterexample has no speed divisible by 37, it must represent all 18 nonzero sign classes mod 37.

## Algorithm and experiments

The search uses exact integer residues (q<=500, so products and comparisons are safe integers), BigInt masks, inclusion-minimal edges, greedy packing lower bounds, and exhaustive branching on an unhit edge. A verified greedy or searched hitting set gives an upper bound. A node limit yields an interval, never a false exact answer.

Reproduce:
- node scripts/modular_profile.mjs 80
- node scripts/modular_profile.mjs --single 73 5000000

The first run found empty edges for q=2..20, exact minima for 59 moduli in 21..80, and bounds [15,16] at q=73. The refined run proved the minimum at 73 is 16, visiting 785531 nodes. Its explicit hitting set is stored in results/modular-profile-73-refined.json. The initial record remains unchanged.

## Structural obstruction

For every prime p>20, the tight speed set {1,...,19} has no speed divisible by p and has lonely times precisely a/20 with gcd(a,20)=1. No such time lies on the grid a/p. Consequently the prime grid alone can never force p to divide a speed: its hitting number is at most 19. The same example blocks grids whose denominators are not multiples of 20. To obtain new forced primes one needs a lifting or structural argument, not just more prime-grid calculations.

No new forced prime above 20, no finite reduction, and no general 20-runner proof are claimed. These modular runs were executed directly in JavaScript; the large-bound C++ records from earlier rounds were not rerun here.
