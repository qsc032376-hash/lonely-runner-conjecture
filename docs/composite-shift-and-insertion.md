# Composite shift criterion and separated-speed insertion (2026-12-05)

## Composite shift lemma

Let V be a set of 19 positive integer speeds and d>=2 an integer. Write W={v:d|v}, E=V\W. Suppose t0 is a witness for W at threshold 1/20. Put g_v=gcd(v,d). If

sum_{v in E} g_v ceil(d/(10 g_v)) < d,

then V admits a witness among t0+j/d, j=0,...,d-1.

Proof: W is unchanged under the shift. For v in E the positions form d/g_v equally spaced points, each repeated g_v times. The open forbidden arc of length 1/10 contains at most ceil(d/(10g_v)) such points. Sum the forbidden counts; strictly fewer than d implies a surviving shift. The strict bad inequality preserves boundary witnesses. QED.

The result is sufficient, not necessary. For prime d it reduces to the existing prime shift lemma. If a smaller-runner theorem supplies the base witness, the conclusion is conditional on that theorem; no unverified smaller-runner theorem is assumed here.

Experiment: node scripts/composite_shift.mjs. The deterministic generator produced 200 instances for each d=2..100. Divisible speeds are distinct multiples d*r with 1<=r<=19, hence t0=1/(20d) is valid for W. Exceptions are distinct positive nonmultiples of d. 15,488 instances satisfied the sufficient criterion and all yielded an exact BigInt-verified witness; 4,312 did not meet the criterion and were skipped, not classified as counterexamples. The exact records are in results/composite-shift.json. These generated instances are not representative of all tuples or a proof of the general conjecture.

## Separated-speed insertion lemma

Let U be a nonempty finite positive integer speed set, M=max U, and assume a time t0 satisfies ||u*t0|| >= alpha > delta=1/20 for every u in U. If an extra speed b satisfies b >= delta*M/(alpha-delta), then U union {b} has a witness at threshold delta.

Proof: the distance-to-nearest-integer function is 1-Lipschitz. On the closed real interval I=[t0-(alpha-delta)/M,t0+(alpha-delta)/M], every old constraint remains >=delta. Its length is 2(alpha-delta)/M >= 2delta/b. Each connected forbidden interval for b has length 2delta/b and is open. Thus I cannot lie wholly inside the forbidden set; some t in I satisfies the new constraint, including boundary cases. Reduce t modulo 1 if desired. QED.

In particular, assuming LRC for 18 nonzero speeds, alpha=1/19 gives a sufficient condition b>=19M for a 19-speed tuple with largest speed b and second largest M. More generally if an m-speed subset has a witness at alpha=1/(m+1), the insertion ratio is b/M >= (m+1)/(19-m), for 1<=m<=18. This is only a one-speed insertion statement at target threshold; it cannot automatically be iterated at the same threshold without additional margin.

The 18-speed premise has not been independently established in this project. The two lemmas are elementary sufficient conditions; novelty has not been checked. No new forced prime, general finite bound, or full 20-runner proof is asserted.
