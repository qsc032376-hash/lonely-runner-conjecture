# K18 audit pass 3: dyadic prefixes and independent tight-lift proof (2026-12-05)

## Completed finite prefix census
Upstream pinned ce90a919f375cc6b2a72b9d4efe2ee3a8791472a. For q=31,37 each nonzero folded class must occur at level one since 19<q<38. For q=31, distribute three additional entries among 15 required classes: C(17,3)=680 multisets, 46 unit orbits. For q=37 there is just one root multiset.

Given a folded multiset mod m=q*2^(d-1), a class v of multiplicity k has exactly k+1 distinct lift count splits between v and m-v mod 2m (up to signs and permutations). The even numerators are already blocked by the parent. Enumerate all splits; prune only if the union of the selected masks and all possible remaining masks misses an odd numerator. Odd numerators through m suffice by reflection. This proves exhaustive enumeration. The all-even leaf contradicts primitivity. The weighted shift leaf condition is valid conditional on HypH(18), as in the independent composite-shift proof with threshold 1/19. A tight leaf uses the theorem below. All three properties are invariant under units, signs and permutations. Two lifts of a fixed parent orbit representative are equivalent precisely under units whose reductions stabilize its multiset: reduction of any equivalence gives that stabilizer, and conversely the stabilizer acts on all lifts. Unit reduction is surjective for these dyadic moduli. Thus selecting the lexicographically least sorted lift string in each local stabilizer orbit counts every surviving orbit exactly once. Distinct parent orbits have disjoint child orbits.

Actual completed runs (blocking lifts count before closure and local orbit reduction):
- q31, modulus62: 46 parents, 3,221,739 nodes, 753,111 blocking lifts, 46 all-even leaves, 122 shift leaves, 740,561 surviving orbits.
- q37, modulus74: 1 parent, 91,535 nodes, 16,156 blocking lifts, 1 all-even leaf, 905 surviving orbits.
- q37, modulus148: 905 parents, 25,943,267 nodes, 1,760,386 blocking lifts, 871,850 surviving orbits.
Total 29,256,541 nodes. All levels COMPLETE under their explicit budgets. No full prime gate is certified. Earlier exploratory runs using global orbit storage were abandoned at the node limit; the final streaming implementation avoids storing final-level orbits. See scripts/audit_k18_dyadic_prefix.mjs and results/audit-k18-dyadic-prefix.json.

## Independent mathematical proof of the prime-count tight theorem

This is a short independent proof of the finite-field lemma and witness construction underlying upstream TightPrime.lean, credited to the Sungkawichai–Trakulthongchai proposition as identified there. It is not an originality claim and no Lean build is claimed.

Lemma. Let p be prime, and u_1,...,u_(p-1) in F_p contain both a zero and a nonzero entry. There exist nonzero s,n in F_p such that s*u_i+n*i is neither 0 nor -1 for every i.

Proof. Let G be the set of nonzero m with u_i+m*i nonzero for every i. Each nonzero u_i forbids exactly one nonzero m, while each zero u_i forbids none. Therefore 1<=|G|<=p-2. Suppose the conclusion fails. For m in G, the list u_i+m*i must contain every nonzero field element: otherwise a missing nonzero y gives s=-1/y and n=s*m. Thus for m in G the product f(m)=product_i(u_i+m*i) equals C=product_i i, which is nonzero. For m outside G, including 0, f(m)=0. The polynomial f has degree p-1 and leading coefficient C. In F_p, sum_{m in F_p} m^j=0 for 0<=j<p-1 (for j=0 this is p=0), and the sum for j=p-1 is -1. Summing f over the field gives -C, but the assumed values give |G|C. Hence |G|=-1 mod p, impossible for 1<=|G|<=p-2. QED.

Theorem. Let p=19, Q>=324, and signed integers x_i=i mod Q for i=1,...,18. If at least one x_i is not divisible by 19, there is t with ||x_i t||>=1/19 for every i. (This includes the original Q>=325, gcd(Q,19)=1 claim.)

Proof. If none are divisible by 19, t=1/19 works. Otherwise apply the lemma to u_i=x_i mod 19, representing s,n by integers 1..18. Let r=ceil(nQ/19), delta=19r-nQ in [0,18], and t=s/19+r/Q. Writing x_i=i+Q*a_i, modulo integers we have x_i*t congruent to c_i/19+delta*i/(19Q), where c_i=(s*x_i+n*i) mod19 belongs to [1,17]. Since delta*i<=324<=Q, this expression belongs to [1/19,18/19]. Thus the claimed distance bound holds. QED. No primality of Q is required for this normalized statement. For a primitive tuple with a tight signed and permuted unit orbit mod Q and gcd(Q,19)=1, choose an integer unit representative b' of the inverse mod Q with b'=1 mod19 by CRT. Multiplying the signed tuple by b' preserves the existence of a witness (rescale time) and preserves at least one nonzero residue mod19. This gives the required original tight leaf soundness.

Actual tests: exhaustive field vectors for p=3,5,7 (118283 vectors, 71364 mixed vectors); 1000 deterministic signed tight-lift inputs for p=19 at Q=324,325,326,592,1000, all exact witnesses verified. This tests the construction; the algebraic proof establishes it generally. See scripts/audit_tight_prime.mjs and results/audit-tight-prime.json.

## Remaining work
The full 102 prime gates (including the five pure-tree primes), original product bound 609.3, HypH(18), H5 and full Lean rebuild are not independently verified. This pass independently proves the tight lemma and confirms finite prefixes only. More brute dyadic lifting is unlikely to be efficient: use upstream adaptive divisor-tree evidence and a complete certificate checker; full archive/evidence access remains unresolved. No declaration of complete 19-runner verification.
