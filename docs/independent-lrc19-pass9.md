# Independent LRC-19 pass 9 — unconditional rank-ten upgrade
Date 2026-12-05. Sicheng theory track only. No lower-LRC or Silver production assumptions. No originality claim. Mathematical proof depends on the previous pass8 structural dichotomy, not on the unresolved original production proof. The new result closes the entire rank-nine branch.

## Theorem
For every counterexample consisting of 18 distinct positive integer speeds at threshold delta=1/19, the rational span W of relations a dot v=0 with integer coefficients of infinity norm at most D=79996 has dimension at least ten.

## Triple overlap lemma
Let T be a connected two-dimensional torus and let c0,c1,c2 be pairwise rationally independent nonzero integer characters. Their joint image in (R/Z)^3 is the connected two-dimensional subtorus cut out by the primitive integer relation a0*c0+a1*c1+a2*c2=0. Indeed the image is contained in the kernel of this primitive character, which is connected of dimension two (extend the primitive integer vector to an integral unimodular basis); the image is connected and of dimension two, hence equals that kernel. Haar measure pushes forward to normalized Haar measure on the image. Any two characters have joint Haar-uniform values on the two-torus because their combined homomorphism is surjective.

For 0<b<1/6 let B_j be the bad arc ||c_j(x)||<b/2. Each has probability b and each pair intersection probability b^2. If m=max |a_j|>=2, fix the other two character values. The fibre of the relation in the remaining coordinate consists of m equally spaced solutions, and conditional Haar measure is uniform over those solutions (disintegration of Haar under the surjective projection). The bad open arc of length b contains at most ceil(m*b) of them. Thus the triple intersection has measure <=b^2*ceil(m*b)/m<=b^2/2. For m=2 this follows from 0<2b<1; for m>=3, ceil(m*b)<=m*b+1<m/6+1<=m/2. The bound holds for arbitrary integral coefficients and all nonparallel triples, except primitive relations with all three absolute coefficients equal to 1. No finite coefficient enumeration is needed.

## Connected nonexceptional graph
Suppose a simple rank-two core has eleven coordinate characters c_0,...,c_10, pairwise rationally independent. Fix any pivot c_0. Join j,k in {1,...,10} iff the primitive relation among c_0,c_j,c_k has maximum absolute coefficient >=2. A missing edge implies c_k=+/-c_j +/-c_0. For fixed j, the four signed possibilities give at most two classes modulo sign, and each class contains at most one of the other characters by pairwise independence. Thus at most two missing neighbors per vertex. Minimum graph degree is >=7. A disconnected graph on ten vertices would have a component of size <=5 with degree <=4, contradiction. Choose a spanning tree E of nine edges.

## Union bound on the pivot-good region
Write C=T minus B_0. For each remaining bad event mu(C intersect B_j)=b-b^2. On each tree edge jk, mu(C intersect B_j intersect B_k)=b^2-mu(B_0 intersect B_j intersect B_k)>=b^2/2. The indicator forest union inequality from pass7 applies on C (or use the elementary ordering with every parent before its children). Hence
mu(T minus union_{j=0}^{10} B_j)
>= mu(C) - sum_{j=1}^{10} mu(C intersect B_j) + sum_{jk in E} mu(C intersect B_j intersect B_k)
>= (1-b)-10*b*(1-b)+9*b^2/2
= 1-11*b+(29/2)*b^2.
This is an unconditional measure estimate on any such torus. At b=2/19 the lower bound equals 1/361; at the slightly enlarged b=10019/95000 it is 21320469/18050000000>0.

## Eliminate rank nine
Use the exact pass8 kernel with n=20000,k=4,h=1/20000, delta=1/19, a=delta+h, beta=delta+2h, b=2*beta and D=79996. Its bad-arc bound eps is about 0.00006470098036753436, and F>=1-eps at distance >=beta. The previous pass8 dichotomy states that a counterexample either has rank>=10 or has rank exactly nine and coordinate matroid U_(2,11) direct sum seven coloops. The latter torus is a product of the eleven-character rank-two core and seven independent circles because the relation space splits on those coordinate blocks. The simultaneous beta-good set has Haar measure at least (1-b)^7*(1-11*b+(29/2)*b^2). Consequently the product-kernel integral on that torus is at least
(1-eps)^18*(1-b)^7*(1-11*b+(29/2)*b^2).
The local Python Fraction run verifies that this lower bound is strictly greater than eps (approx .0005407560265120031 vs .00006470098036753436, gap .00047605504614446875). By the exact Fourier-transfer identity of pass8, the same integral equals the integral along the speed orbit, where the counterexample hypothesis gives an upper bound eps. Contradiction. Therefore rank>=10. The former coefficient cap 324 on the residual core is no longer needed.

## Verification and limits
Ran python3 scripts/independent_lrc19_rank10.py (identical local source); all exact rational assertions passed, including rechecks of pass8 low-rank, peeling, parallel and uniform-core numerical inequalities. JSON records exact elementary constants and observed decimal output; the script reproduces all long rational values. This is not a Lean proof or full independent proof of unrestricted LRC19. The analytic dependency on pass8 and prior Fourier/forest lemmas is explicit. Rank ten leaves dimension at most eight in a finite union of rational subspaces; it does NOT bound the primitive speeds. The bound D is not claimed optimal. Next: extend peeling to rank-ten configurations and study the nonpeelable nullity-ten core classes. Youyang's prime-sieve work is untouched.
