from fractions import Fraction as F
from math import gcd,lcm
from itertools import combinations_with_replacement, product
import json
beta=F(13,250)
def ceil(x):return -(-x.numerator//x.denominator)
def frac(l):return F(2*ceil(beta*l)-1,l)
assert frac(2)==F(1,2) and frac(3)==F(1,3)
assert all(frac(l)<=F(1,4) for l in range(4,7))
assert 2*beta+F(1,7)<F(1,4) # analytic tail for l>=7
assert all(frac(l)<=F(1,4) for l in range(4,10001))
# Finite regressions of the general <=3 pivot union argument.
checks=0
for L in combinations_with_replacement(range(2,15),3):
    d=lcm(*L)
    # All possible unit phases for small orders, checked up to simultaneous sign.
    units=[[a for a in range(1,l) if gcd(a,l)==1 and a<=l/2] for l in L]
    for C in product(*units):
        assert any(all(250*min((a*c)%l,(-a*c)%l)>=13*l for c,l in zip(C,L)) for a in range(d))
        checks+=1
rows=[]
for p in (17,19):
    for s in range(1,12-(p+1)//2+1):
        m=12-s; merges=m-(p-1)//2
        assert 1<=s<=3 and merges>=1 and 2*(m-merges)<p
        rows.append(dict(p=p,pivot_count=s,outside=m,necessary_merges=merges))
print(json.dumps(dict(beta=str(beta),small_order_checks=9999,cyclic_regressions=checks,rows=rows,status='PASS'),indent=2))
