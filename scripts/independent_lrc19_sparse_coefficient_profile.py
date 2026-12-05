#!/usr/bin/env python3
"""Exact constants for the conditional rank-nine sparse coefficient profile."""
from fractions import Fraction as Q
from math import comb, gcd
from itertools import combinations_with_replacement
from functools import reduce
import json

n,k=10000,4
D=k*(n-1); p=2*k; h=Q(1,10000); a=Q(1,19)+h
assert 0<h<Q(1,30)<a<Q(1,2)
assert Q(157,50)-Q(22,7)**3/(6*30**2)>Q(313,100)
Z=Q(sum((-1)**j*comb(p,j)*comb(D-j*n+p-1,p-1)
        for j in range(D//n+1)),n**p)
A=1-2*a; q=1-A

def tail(x,c): return 2*x*(c*n*x)**(-p)/(p-1)
eps=(tail(h,Q(313,100))+tail(Q(1,30),2))/Z
assert 0<eps<1 and 0<q<A
L=q/(A*(1-eps))
H4=q*(1+(q/A)**2)/(1-eps)
rows=[]
for t,hnum in enumerate([11103,11018,10907,10760],1):
    H=Q(hnum,100000)
    assert H4<=H<L
    gap=1-9*eps/A-(t-1)*L-(10-t)*H
    assert gap>0
    bounds={}; patterns={}
    for m in (2,3):
        threshold=(q/A)**(m-2)/(3*A*(H*(1-eps)-q))
        cap=(threshold.numerator-1)//threshold.denominator
        assert Q(cap)<threshold<=cap+1
        bounds[str(m)]=cap
        pp=[xs for xs in combinations_with_replacement(range(1,cap+1),m)
            if xs[-1]*xs[-2]<=cap and reduce(gcd,xs)==1
            and (m!=2 or xs[0]!=xs[1])]
        patterns[str(m)]=pp
    rows.append({'independent_relations_at_least':t,'H':str(H),
                 'strict_gap':str(gap),'gap_approx':float(gap),
                 'largest_two_absolute_coefficients_product_max':bounds,
                 'pattern_counts':{m:len(pp) for m,pp in patterns.items()},
                 'patterns_support_3':patterns['3']})
    if t==1: assert bounds=={'2':67,'3':7}
    if t==4: assert bounds=={'2':174,'3':20}
print(json.dumps({'D':D,'A':str(A),'q':str(q),'epsilon':str(eps),'L':str(L),
                  'H4':str(H4),'rows':rows,'status':'PASS',
                  'scope':'Conditional on counterexample and rank exactly nine; not full LRC or unconditional rank ten.'},indent=2))
