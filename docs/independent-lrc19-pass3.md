# Independent LRC-19 pass 3 — weighted marginal rank reduction
Date 2026-12-05. No lower-runner or Silver production assumptions. We prove a necessary condition on hypothetical counterexamples, not the unrestricted conjecture. No originality claim.

## Theorem
For positive integer speeds v in Z^18 with no witness at threshold 1/19, the rational span W of {a in Z^18: a dot v=0, ||a||_infty<=600000} has dimension at least 9.

## Exact marginal factorization
Let D=600000 and suppose r=dim W<=8. Put V=W^perp, s=18-r. Since v lies in V and every v_j is positive, each coordinate functional restricted to V is nonzero. Choose S of s coordinate functionals forming a basis of V*. For each j outside S, expand the restricted jth coordinate in this basis and choose i in S with nonzero coefficient. Then (S minus {i}) union {j} is also a basis. Any integer relation supported on either basis with all coefficients bounded by D is zero: it belongs to W by definition and therefore gives a linear dependence of the corresponding coordinate functionals. Consequently any product of univariate trigonometric polynomials of degree <=D, one on each coordinate of such a basis, integrates along t -> tv on [0,1] to the product of their constant coefficients. Expand the finite Fourier series; only the zero frequency vector survives.

## Polynomial weight
Let p(x)=sin^2(pi*x) and F(x)=sum_{k=17100}^D binom(D,k) p(x)^k (1-p(x))^(D-k). It is a real trigonometric polynomial of degree <=D, with 0<=F<=1. Write A=int_0^1 F(x) dx and eps=1/10000.
On bad points ||x||<1/19, p(x)<(22/133)^2<11/400. On ||x||>=11/200, p(x)>59/2000: use sin monotonicity on [0,pi/2], pi>157/50, sin y>=y-y^3/6 at y=1727/10000. Threshold theta=57/2000 lies exactly 1/1000 from both comparison probabilities. Binomial tails are monotone in p, by coupling Bernoulli trials with common independent uniforms. The standard Chernoff bound follows by Markov on exp(lambda X), optimizing lambda=log(theta*(1-p)/(p*(1-theta))) (negative for lower tails). It yields exp(-D KL(theta||p)). For p=11/400 or 59/2000, the function h(z)=KL(z||p) has h(p)=h'(p)=0 and h''(z)=1/[z(1-z)]>=1/(59/2000) between p and theta. Therefore D KL >=600/59>10. Since e^10>10000 (Taylor lower bound e>65/24), the bad-point weight is <=eps and the outer good-point weight is >=1-eps. The latter uses the lower-tail bound for X<17100, a subset of X<=17100. Hence A >= (1-2*(11/200))*(1-eps)=889911/1000000.

## Weighted union bound
Set w(t)=prod_{i in S}F(v_i t). By factorization int w=A^s. For any coordinate i in S, the integral of w over its bad set is at most eps*A^(s-1) (drop its factor and integrate remaining factors). For any j outside S, pick the basis replacement i as above. On its bad set 1-F(v_j t)>=1-eps. Pointwise 1_bad(j)*w <= (1-F(v_j t))*prod_{h in S minus {i}}F(v_h t)/(1-eps), since F<=1 and all factors nonnegative. By factorization on the replacement basis, the integral is at most (1-A)*A^(s-1)/(1-eps).

If every t is bad for some coordinate, summing these 18 bounds gives A^s <= A^(s-1)*(s eps + r(1-A)/(1-eps)). A>0. The resulting inequality A<=s eps+r(1-A)/(1-eps) is impossible for 0<=r<=8, as the exact rational script checks at the lower bound for A (the left side increases and the right side decreases in A). Worst case r=8 has strict gap 81101089/9999000000 > 0. Contradiction.

## Interpretation
Every hypothetical counterexample belongs to a finite union of rational subspaces of dimension at most 9, cut out by nine independent relations with coefficients bounded by 600000. The previous short-scale rank>=2 bound at 12 and odd relation at 9 remain relevant; these are distinct scales. This does not enumerate subspaces, bound speed size, close any prime gate, or prove the full conjecture. The rational checks validate only numerical inequalities; the mathematical argument is written above, not formally verified in Lean. Next investigate reducing the coefficient bound and improving rank using joint bad-set information instead of the union bound.
Reproduce: python3 scripts/independent_lrc19_rank9.py.
