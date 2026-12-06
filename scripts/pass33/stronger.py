# Integer bitsets and exact rational calculations; do not infer UNSAT from MILP.
from math import gcd,lcm,prod,isqrt,log
from fractions import Fraction as F
from itertools import combinations_with_replacement,product
from pathlib import Path
import json
Q=Path(__file__).parent
# Triple-gcd descent at target 1/19.
b=F(2,19);rows=[]
for m in range(1,10):
 cap=(F(m)/(1-m*b)).__floor__()
 orders=[ell for ell in range(2,cap+1) if m*(b*ell).__ceil__()>=ell]
 rows.append(dict(m=m,cutoff=cap,orders=orders,max_order=max(orders,default=1)))
G=prod(r['max_order'] for r in rows)
assert G==470292480
# Upper bound on multiplicities for p=17 and 19. The grid is taken at
# generic time, avoiding the finite boundary phases, so equality is harmless.
mult={p:[s for s in range(1,12) if (12-s)*(b*p).__ceil__()>=p] for p in (17,19)}
assert mult=={17:[1,2,3],19:[1,2]}
# For p=17, strict target below 1/p gives <=2 closed blockers even at
# boundary. Check cyclic-pivot goodness at <=3 pivots using CLOSED bad arcs.
# For order ell, closed bad count =2 floor(ell/19)+1 (ell/19 <=ell/2).
def bad_fraction(ell):return F(2*(ell//19)+1,ell)
assert bad_fraction(2)==F(1,2) and bad_fraction(3)==F(1,3)
assert all(bad_fraction(ell)<=F(1,4) for ell in (4,5,6))
assert b+F(1,7)<F(1,4)
# order 2+3 union 2/3; all other cases use union bound and shared zero.
checks=0
for L in combinations_with_replacement(range(2,15),3):
 d=lcm(*L);U=[[a for a in range(1,ell) if gcd(a,ell)==1 and a<=ell/2] for ell in L]
 for C in product(*U):
  assert any(all(19*min(a*c%ell,(-a*c)%ell)>ell for c,ell in zip(C,L)) for a in range(d))
  checks+=1
# New mandatory primes and product divisor. Composite obligations do not add new factors.
old=609815626429355551340258999454779507697238738409520
D=old*179*181
assert gcd(old,179*181)==1
print(json.dumps(dict(triple_gcd_bound=G,descent=rows,pivot_multiplicity=mult,cyclic_regressions=checks,product_divisor=str(D),log_lower=log(D),log_upper=1043.4091819845203,status='PASS'),indent=2))
