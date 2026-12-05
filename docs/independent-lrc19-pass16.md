# Independent LRC-19 pass 16 — centered positive Fourier kernels and conditional full rank

Date 2026-12-05. Sicheng theory track. No originality claim. Part A is a new elementary transfer lemma. Part B improves the independent rank-ten coefficient ceiling using the previous nullity-nine torus lemma. Part C is explicitly conditional on lower-runner conjectures, not a verification of those conjectures.

## A. Centered Fourier transfer / quantitative orbit approximation

Let v in Z^N, W_D the rational span of all integer relations a dot v=0 with ||a||_infty<=D, V_R its real orthogonal complement, and H=V_R/(V_R intersect Z^N) in the N-torus. Let x in H, 0<h<=1/2. Suppose a real nonnegative trigonometric polynomial K has degree <=D, nonnegative real Fourier coefficients, positive constant coefficient Z, and K(y)<=E whenever ||y||>=h. If N E<Z, then there is a real t with ||v_i t-x_i||<h for all i.

Proof: put K_i(t)=K(v_i t-x_i), I=int product_i K_i over [0,1], and I_i=int product_{j!=i} K_j. Fourier expansion shows that every surviving frequency in any of these integrals belongs to W_D, so its phase exp(-2pi i a dot x) equals 1. All surviving terms are nonnegative. In particular I>=Z^N>0, and the terms with a_i=0 alone give I>=Z I_i. If no t has every centered distance <h, then at every t some K_i<=E. By nonnegativity, product K_i <= E sum_i product_{j!=i} K_j. Integration gives I<=E sum_i I_i<=N E I/Z<I, contradiction. This proof does not require a measure lower bound for a neighborhood of x, or any bound on the winding of H.

Consequently if x has all distances from zero >=alpha>delta=1/19, using h=alpha-delta produces an orbit point with all distances >delta by the circle triangle inequality.

Use K(y)=|n^(-1) sum_{j=0}^{n-1} exp(2pi i j y)|^(2k), with degree D=k(n-1). All Fourier coefficients are nonnegative: |sum|^2 has the difference-count coefficients, and raising to k convolves them. Its mean Z is the central coefficient of (1+z+...+z^(n-1))^(2k)/n^(2k), computed exactly by inclusion-exclusion. For ||y||>=h, sin(pi ||y||)>=sin(pi h) by monotonicity on [0,1/2]. The elementary bounds 157/50<pi<22/7 and sin z>=z-z^3/6 give sin(pi h)>=c h, c=157/50-(22/7)^3*h^2/6>0 for the chosen margins. Hence K(y)<=(n c h)^(-2k)=E. Verify 18E<Z using rational arithmetic.

## B. Independent rank ten compression

Use the uniform nullity-nine torus good-measure lemma from pass10 (and the same list of bounds used in pass15), with beta=527863/10000000, b=2 beta, original q0=2/19. Its minimum lower bound C9=min((1-9b)^2, (1-b)^8 min{1-10b+9q0/17, 1-11b+29b^2/2, B3(d+9) for d=3,4, B5(d+9) for 5<=d<=9}) is strictly positive by exact calculation (about 6.36593e-7). Here Bt(m)=sum_{j=0}^t(-1)^j binom(m,j)b^j. Thus if relation rank <=9, H contains a point with all distances >=beta. Choose h=beta-delta=29397/190000000, n=4996, k=7, D=34965. The exact certificate verifies Z/(18E)>1 (about 1.00059793). Part A yields a contradiction. Therefore r(34965)>=10, independently of any external lower-LRC premise, but relying on the existing analytic nullity-nine lemma. This improves 38697; not a rank-eleven theorem.

## C. Conditional rank staircase and primitive full-rank bound

Define H_r: the lonely runner conjecture for every number of nonzero integer speeds at most r (total runners at most r+1). If H_r holds and r(D)<=r-1, pass14's coalescence lemma produces a rational line in V with all coordinates nonzero and at most r distinct absolute values. Clearing denominators and applying H_r gives x in H with all distances >=1/(r+1). The margin h=1/(r+1)-1/19 is positive for r<=17. Part A thus implies r(D)>=r at the following exact certified choices:
r,n,k,D:
10,19,4,72
11,25,4,96
12,32,4,124
13,43,4,168
14,60,4,236
15,89,4,352
16,121,5,600
17,278,5,1385

These are separate conditional implications; none verifies its H_r premise. Under H17 the relation rank is exactly 17 at D=1385 (never >17 for a nonzero v). Select independent integer rows in nested short-relation spaces, using the earlier independent profile for the first four ranks and the conditional bounds for the others. A valid row infinity-bound profile is M=(9,12,32,54,72,72,72,72,72,72,96,124,168,236,352,600,1385). Let R=product M_i. For primitive positive v (gcd=1), its coordinates are the signed 17-column maximal minors of the 17 by 18 row matrix divided by their common gcd, up to a common sign. Hadamard gives v_i^2<=17^17 R^2. Thus v_i<=103237194532361400609704065413170558766458460. Cauchy-Binet and Hadamard give sum v_i^2<=det(A A^T)<=18^17 R^2. AM-GM gives P=product v_i<=(sum v_i^2/18)^9<=18^144 R^18, a 785-digit integer, ln(P_upper) approximately 1806.9527474. This is an explicit finite reduction conditional on H17, via this particular Fourier rank route. It is weaker than the previously audited conditional Allikvere-based log product bound (<799) and is not sufficient to close the existing prime-sieve ledger. Do not use it as an improvement to that bound.

## Reproduction / limitations
Actual local Python Fraction search ran for each margin with k in [1,40], n limited by a degree budget (12000 conditional, 160000 independent) and current best. It tested 342276 rational parameter pairs in total. A first passing n for each k suffices to minimize that k's degree; pruning cannot remove a smaller-degree candidate. The outputs for the chosen parameters are exact; decimal displays only for interpretation. Reproduce: python3 scripts/independent_lrc19_pass16.py. The committed source removes redundant pass statements and comments from the local executed version; its computations are unchanged. No independent rank eleven, no independent H17 verification, no feasible exhaustive search of the full bounded speed domain, no Lean verification, no changes to Youyang's prime-sieve work. Next investigate using the centered transfer with sharper positive kernels or improved good-point lemmas and compare against the stronger existing product bound.
