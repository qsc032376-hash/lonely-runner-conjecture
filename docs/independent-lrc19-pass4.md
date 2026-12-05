# Independent LRC-19 pass 4 — concentrated kernel and multiscale rank profile
Date 2026-12-05. Independent of Silver's production data and lower-runner assumptions. No originality claim. All seven new parameter sets were actually checked with Python Fraction; the exploratory parameter search used floating point, but final inequalities are exact.

## Theorem
For a hypothetical 18-positive-integer-speed counterexample at threshold 1/19, define r(M) as the rational dimension of the span of integer relations of infinity norm <=M. Then r(32)>=3, r(54)>=4, r(87)>=5, r(104)>=6, r(147)>=7, r(288)>=8, r(1136)>=9. Combined with pass 2, r(9)>=1 and r(12)>=2. These are necessary conditions, not a proof of unrestricted LRC19.

## Kernel construction
For integers n>=2,k>=1 let
K(x)=|(1+exp(2*pi*i*x)+...+exp(2*pi*i*(n-1)*x))/n|^(2k).
It is nonnegative, degree D=k(n-1), and equals [sin(pi*n*x)/(n*sin(pi*x))]^(2k) away from integers, with continuous extension. Its constant Fourier coefficient C=int K is positive. The coefficient of z^D in (1+z+...+z^(n-1))^(2k), divided by n^(2k), equals C. By expanding (1-z^n)^(2k)/(1-z)^(2k),
C=n^(-2k) sum_{j=0}^{floor(D/n)} (-1)^j binom(2k,j) binom(D-jn+2k-1,2k-1).
Choose a in (delta,1/2), h=a-delta, delta=1/19. Let F(x)=1-C^(-1) int_{-a}^a K(x-y)dy, with periodic interpretation. Then F is a real trig polynomial of degree <=D, 0<=F<=1, and its mean is A=1-2a. For ||x||<delta the arc ||z||<=h is contained in the translated arc ||x-z||<=a by the circle triangle inequality. Thus F(x)<=C^(-1) int_{||z||>=h} K(z)dz.

For 0<x<=1/2, sin(pi*x)>=2x by concavity. For 0<x<=1/30, sin(pi*x)>= (313/100)x using sin y>=y-y^3/6, 157/50<pi<22/7, and the exact rational inequality checked by the script. With T(x,c)=2x(c*n*x)^(-2k)/(2k-1), the tail integral is bounded by T(h,2), integrating the power bound to infinity. If h<1/30, splitting at 1/30 gives the alternative upper bound T(h,313/100)+T(1/30,2). Both bounds are rational. Divide the smaller available bound by C to obtain eps, so F<=eps on the bad arc.

## Rank deduction
Use the weighted marginal lemma proved in pass 3: if r(D)=j, a basis of 18-j coordinate functionals and its single-coordinate replacements give exact factorization for products of degree-D univariate trig polynomials. Weight by the product of F on the basis coordinates. For a counterexample, the weighted union bound implies
A <= (18-j)eps + j(1-A)/(1-eps).
For each of the seven chosen kernels, the script verifies 0<eps<1 and strictly positive gap for every j from 0 through the target excluded rank. This proves the seven stated inequalities. The rank-nine degree is 1136 instead of 600000 (factor >528). The script prints all exact rational gaps.

Nested relation spaces permit choosing nine independent relations a_i with infinity bounds 9,12,32,54,87,104,147,288,1136 respectively: at step i, the span of the previous i-1 vectors cannot contain the whole rank>=i set. Product of bounds = 81209762321006592. Hadamard gives covolume <=18^(9/2)*that product for their rank-nine lattice, and also for its saturation (whose index divides the original covolume by a positive integer). This is a relation-lattice bound, NOT a bound on the primitive speed vector, because the orthogonal complement can still have dimension nine.

## Proven limitation of this method
For any F with 0<=F<=1 and F<=eps on the bad arc of measure 2/19, A<=17/19+(2/19)eps. At j=9 the right side of the weighted union inequality is >=9eps+18/19. Consequently the gap A-RHS <= -1/19-(169/19)eps<0 for every 0<=eps<1. Thus this single-coordinate weighted union-bound argument cannot rule out rank nine, even with arbitrarily high degree or perfect indicator weights. New joint-event information or a different structural argument is needed to force rank ten. This is a limitation of the method, not a counterexample to LRC19.

## Status
No full proof or new complete prime gate. Original author's full-fleet evidence remains unavailable; 0/102 full independent gate replays. Independent project has B<=72 finite certificate and multiscale rank>=9. If the full-rank relation strategy succeeds, eight more independent short relations are needed to reach rank 17, and even then an effective primitive-speed bound and feasible certified exhaustive exclusion are separate obligations. No defensible percentage or completion date. No Lean formalization.
Reproduce: python3 scripts/independent_lrc19_rank_profile.py
