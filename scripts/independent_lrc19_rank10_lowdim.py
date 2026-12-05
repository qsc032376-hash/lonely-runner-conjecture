#!/usr/bin/env python3
"""Exact rational checks for exclusion of d=3,4 nullity-ten cores."""
from fractions import Fraction as Q
from math import comb
import json

n,k=20000,4
D=k*(n-1); h=Q(1,n); delta=Q(1,19); b=2*(delta+2*h)
assert 0<b<Q(1,6)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(2*k,j)*comb(D-j*n+2*k-1,2*k-1)
        for j in range(D//n+1)),n**(2*k))
def tail(x,c): return 2*x*(c*n*x)**(-2*k)/(2*k-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<1
weight=(1-eps)**18

def B3(N): return sum((-1)**j*comb(N,j)*b**j for j in range(4))
# Any primitive nonparallel triple has bad probability <= 3b^2/4.
# Unit-coefficient triples: area of |x+y|<b/2 inside [-b/2,b/2]^2.
# Others: pass9's equally-spaced-fibre bound <= b^2/2.
T=Q(3,4)*b*b
assert T>b**3
# d=4: distinct 3-circuits must be disjoint.
core4=B3(14)-(14//3)*(T-b**3)
# d=3, parallel: exactly one parallel pair; triangles avoid both endpoints.
# Group the pair and its eleven independent third-coordinate extensions.
coef=1-11*b
assert coef<0
core3parallel=B3(13)+coef*(b-b*b)-(comb(11,2)//3)*(T-b**3)
# d=3, simple: B3 + (4/N) S4 is still a lower bound on good measure.
N=13
c=1-Q(4,N)*(N-3)*b
assert 0<c<1 and c*T>b**3
core3simple=B3(N)-(comb(N,2)//3)*(c*T-b**3)
# Check the corrected pointwise Bonferroni inequality for every possible
# number of bad coordinates.  C(k,j)=0 for k<j.
for l in range(N+1):
    lower=sum((-1)**j*comb(l,j) for j in range(4))+Q(4,N)*comb(l,4)
    assert lower<=int(l==0)
rows=[]
for name,d,core in [('rank4_girth3',4,core4),('rank3_parallel',3,core3parallel),('rank3_simple',3,core3simple)]:
    P=core*(1-b)**(8-d)
    gap=weight*P-eps
    assert gap>0
    rows.append(dict(case=name,dimension=d,core_good_lower=str(core),core_good_lower_approx=float(core),torus_good_lower_approx=float(P),kernel_gap_approx=float(gap)))
print(json.dumps(dict(D=D,b=str(b),epsilon_approx=float(eps),triple_upper=str(T),parallel_correction=str(coef),simple_correction=str(c),pointwise_checks=N+1,cases=rows,remaining=[1,2],status='PASS',scope='Excludes remaining dimensions 3 and 4 conditional on pass10 structural theorem. Does not prove rank eleven.'),indent=2))
