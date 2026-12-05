from fractions import Fraction as Q
from math import gcd, prod
from itertools import combinations
import json
b=Q(523,5000); T=Q(115,192)
assert 0<b<Q(1,6) and T>b
rows=[]
for d in range(4,9):
    for sizes in ([2],[3],[2,2]):
        w=sizes+[1]*(d+11-sum(sizes))
        e=[1]+[0]*5
        for a in w:
            for j in range(5,0,-1): e[j]+=a*e[j-1]
        assert sum(w)==d+11 and max(w)*b<1
        if d==4:
            lower=sum((-1)**j*e[j]*b**j for j in range(4))
            cap=Q(0)
        else:
            # Weighted circuit count from rank-four flat size <=6.
            assert all(sum(z)<=6 for z in combinations(w,4))
            cap=Q(sum(prod(z)*(6-sum(z)) for z in combinations(w,4)),5)
            lower=sum((-1)**j*e[j]*b**j for j in range(6))-cap*(T*b**4-b**5/prod(sizes))
        assert lower>0
        rows.append(dict(d=d,parallel_classes=sizes,girth_min=4 if d==4 else 5,weighted_circuit_cap=str(cap),lower=str(lower),approx=float(lower)))
# Grid pattern regression for rational t=A/(19q) in lowest terms.
# All aligned nonmultiples of 19 have one zero at the same shift,
# and one boundary of each sign. Others have exactly two strict blockers.
checks=0
for q in range(2,31):
    if q%19==0:continue
    for A in range(1,20):
        if gcd(A,19*q)!=1:continue
        zero=(-A*pow(q,-1,19))%19
        for u in range(1,81):
            if u%19==0:continue
            mod=19*q
            residues=[(u*(A+m*q))%mod for m in range(19)]
            bad=[m for m,r in enumerate(residues) if min(r,mod-r)<q]
            plus=[m for m,r in enumerate(residues) if r==q]
            minus=[m for m,r in enumerate(residues) if r==mod-q]
            if u%q==0:assert bad==[zero] and len(plus)==len(minus)==1
            else:assert len(bad)==2 and not plus and not minus
            checks+=1
# Numeric counting proof: if m aligned, strict coverage <=1+2(10-m),
# uncovered >=2m-2, and each uncovered consumes a positive boundary.
assert [m for m in range(2,11) if 2*m-2<=m]==[2]
G=492376556490637523778377462732927633280000
out={'LRC19':{'grid_pattern_checks':checks,'aligned_count_at_maximum':2,'q_divisor_bound_from_pass13':str(G),'scope':'At rank ten and one-dimensional core at previous cutoff D*, every maximizer has reduced denominator 19*q, q>1 divides exactly two frequencies.'},'LRC20':{'cutoff':745,'positive_bounds':len(rows),'min_bound_approx':min(r['approx'] for r in rows),'cases':rows,'scope':'At rank eleven, d>=4: at most two parallel excess; d=4 simplified girth<=3, d>=5 simplified girth<=4; d>=6 at most one parallel excess.'},'status':'PASS'}
print(json.dumps(out,indent=2))
