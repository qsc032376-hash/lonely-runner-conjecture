# Independent LRC-19 pass 18 — modular short relations in the rank-one core

Date 2026-12-05. Sicheng theory track. Necessary condition only; no originality claim, no new unconditional rank increase, no full LRC19 proof. Depends on the project's earlier independent rank-ten structure and Fourier transfer, not on external lower-runner conjectures.

## Theorem

Suppose a hypothetical LRC19 counterexample has r(79996)=10 and its residual core is the eleven-frequency one-dimensional configuration of pass11. Write its normalized positive integer frequencies as u_1,...,u_11. Fix i and a positive divisor d of u_i such that d/gcd(d,u_j)>=5000 for every j != i.

On the other ten indices define the graph G with edge jk exactly when there is NO nonzero integer pair (a,c) of infinity norm <=260 satisfying a u_j+c u_k=0 modulo d. Then G is disconnected. Across its components, every pair therefore has a relation with both coefficients nonzero and absolute value <=260. There are at least nine such cross-component pairs. In particular every pair of indices j,k != i has a relation with both coefficient absolute values in [1,67600].

This holds for composite d and nonunit coefficients. A private prime power >=5000 is a special case, where private means its prime divides no other frequency.

## Uniform grid overlap

Keep the pass8/12 parameters beta=10019/190000, b=2 beta=10019/95000, T=1/6000. A core beta-good measure exceeding T contradicts the original counterexample via the previous degree-79996 kernel and seven coloop factors; the script independently rechecks eps0<1/15000 and (1-18/15000)(1-b)^7 T>1/15000.

Let a=409/10000, h=beta-a=281/23750. Use K(x)=|sum_{r=0}^{65} exp(2 pi i r x)/66|^8, degree 260, and Z=int K. Put g=K*1_{||x||<a}/Z. It satisfies 0<=g<=1, mean 2a, and g(x)<=eps whenever ||x||>=beta, with eps given by the normalized tail bound. For h<=u<=1/30 use sin(pi u)>=3.13u; for u>=1/30 use sin(pi u)>=2u. Integrate both power bounds to infinity to overestimate the respective tails. Exact central-coefficient normalization and Fraction arithmetic give eps approximately 0.0003747242397244828.

For any t and uniform l in {0,...,d-1}, the pair of grid phases is x_j=u_j(t+l/d), x_k=u_k(t+l/d) modulo one. If jk is a graph edge, no nonzero Fourier frequency pair in the degree-260 box survives grid averaging. Hence E[g(x_j)g(x_k)]=(2a)^2 for all t. Put B_j={||x_j||<beta}, and similarly B_k. The product of g is at most one on B_j intersect B_k, and at most eps outside this intersection. Consequently
Pr(B_j intersect B_k)>=L=((2a)^2-eps)/(1-eps) approximately 0.006318883599128108.
The order assumption on u_j modulo d makes each individual bad fraction <=ceil(b d/gcd(u_j,d))/(d/gcd(u_j,d))<=b+1/5000.

If G were connected, choose a spanning tree of nine edges. Hunter's forest inequality gives simultaneous goodness of the ten grid coordinates on a fraction at least f=1-10(b+1/5000)+9L>0, uniformly in t. Whenever the pivot u_i t is beta-good it stays good under all d shifts. Integrate the uniform grid bound over t, using translation invariance and the pivot good measure 1-b, to obtain the eleven-frequency good measure >=(1-b)f approximately 0.00021323382853932567 > T. Contradiction.

## Modular elimination without division

For distinct components, absence of a graph edge gives A u_j+B u_k=0 modulo d with 0<|A|,|B|<=260: a zero coefficient would imply a nonzero multiple of the order d/gcd(d,u_j) of magnitude at most 260, impossible. The complete multipartite cross-component graph contains a spanning tree and at least nine edges. For indices in the same component choose w in another component, giving A u_j+B u_w=0 and C u_k+F u_w=0 modulo d. Multiply and subtract to obtain AF u_j-BC u_k=0 modulo d. Both resulting coefficients are nonzero and bounded by 260^2=67600. No inverse or cancellation modulo d is used.

An immediate size corollary is that whenever d>67600(u_j+u_k), the corresponding modular relation is an exact integer relation, and both reduced ratio numerator and denominator are at most 67600. Otherwise the modulus is at most 67600(u_j+u_k) for any pair with reduced ratio exceeding that bound. This is a structural trade-off, not a new absolute core-speed bound.

## Verification

The initial exact search used a weaker overlap bound (2a)^2-2eps and produced degree 285 and coefficient cap 81225 after 46875 parameter evaluations. The stronger pointwise estimate above reduces the degree to 260 and the cap to 67600. The final Python Fraction search evaluated 40529 parameter candidates, and the exact final strict measure inequality and 13 regression tests of modular elimination passed. The regression tests are examples, not a substitute for the symbolic proof. Parameter grid a=j/10000, j=400..520, n=2..600, k=1..8, with degree pruning; no global optimality claim.

Reproduce: python3 scripts/independent_lrc19_pass18.py . Results JSON stores the observed final run. Earlier analytic lemmas are explicit dependencies, not independently formally verified by this script. Rank ten remains the unconditional lower bound; no proof of rank eleven, no closure of the one-dimensional or two-dimensional cores, no full LRC19 or Lean verification. Youyang's sieve track unchanged.
