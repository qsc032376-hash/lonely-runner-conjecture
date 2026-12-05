#!/usr/bin/env python3
"""Pass 14: exact bounds for residual cores and conditional rank acceleration."""
from fractions import Fraction as Q
from math import prod
import json

profile=[9,12,32,54,87,104,147,288,852,79996]
R=prod(profile)
B=10**5*R
assert B>0
# Coalescence and packing lemma proved in pass14.md.
# This parameter search assumes LRC(k) for k<=12, separately from the
# unconditional (relative to our earlier independent lemmas) minor bound.
delta=Q(1,19); alpha=Q(1,13)
rows=[]
for beta in [Q(1,16),Q(1,15),Q(1,14),Q(7,100),Q(3,40),Q(19,250)]:
    h=(beta-delta)/2
    L=1//(alpha-beta)+1
    assert Q(1,L)<alpha-beta
    for n in range(100,801):
        if 2*(n*h)**2<=1: continue
        for k in range(15,90):
            ep=8*n*h/(2*k-1)*(2*(n*h)**2)**(-k)
            if ep*(L**18+18)<1:
                rows.append((k*(n-1),n,k,beta,L,ep));break
D,n,k,beta,L,ep=min(rows)
assert ep*(L**18+18)<1
h=(beta-delta)/2
assert Q(1,L)+beta<alpha
P=Q(1,L**18)
print(json.dumps({'profile':profile,'product_row_bounds':str(R),'minor_bound':str(B),
    'core_product_bound':str(B**11),'core_product_bound_digits':len(str(B**11)),
    'conditional_rank_lower_bound':12,'D':D,'n':n,'k':k,'beta':str(beta),
    'h':str(h),'L':L,'epsilon_bound':str(ep),'epsilon_approx':float(ep),
    'packing_measure':str(P),'packing_measure_approx':float(P),
    'ratio_good_lower_over_epsilon':float((1-18*ep)*P/ep),
    'parameter_candidates':len(rows)},indent=2))
